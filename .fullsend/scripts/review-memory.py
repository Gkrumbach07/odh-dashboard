#!/usr/bin/env python3
"""review-memory.py — experiment (rr-exp arm M): give a re-review its memory.

Runs on the host from pre-review.sh, after the adapters wrote their envelopes
and before they are aggregated. It reads the previous Fullsend review of this
PR and works out which files have the same patch now as they had then.

  1. .run/prior-findings.json: every finding the previous review posted, with
     its text, plus the list of files whose patch is unchanged since that
     review. The harness stages it for the challenger.
  2. .run/coderabbit.json: CodeRabbit reviews the whole branch from scratch on
     every run. On a re-review its findings are scoped the way its own
     PR-attached review scopes them: files unchanged since the last review
     keep the findings that review posted, verbatim; files that changed take
     this run's findings.

Fails open: any error leaves the run exactly as it was (a first review).
"""
import hashlib
import json
import os
import re
import subprocess
import sys

RUN_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".run")
FIND = re.compile(
    r"^- (?:`(?P<dim>[^`]+)` · )?\*\*(?P<cat>[^*]+)\*\* "
    r"\((?:\[(?P<file>[^\]]+?)(?::(?P<line>\d+)(?:-\d+)?)?\]\([^)]*\)|`?(?P<na>N/A|[^)]*?)`?)\)"
    r"(?: · (?P<tag>[^:*]+?))?: (?P<text>.*)$"
)
SEV = re.compile(r"^### (Critical|High|Medium|Low|Info) \(\d+\)\s*$")
HEAD = re.compile(r"\*\*Head SHA:\*\*\s*`?([0-9a-f]{40})")


def gh(*args):
    out = subprocess.run(["gh", "api", *args], capture_output=True, text=True, timeout=120)
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip()[:300])
    return json.loads(out.stdout)


def parse_review(body):
    """Findings of the current section of a review comment, with their text."""
    body = body.split("<!-- sticky:history-start -->")[0]
    if "## Findings" not in body:
        return []
    section = body.split("## Findings", 1)[1]
    section = re.split(r"\n## (?!#)", section, maxsplit=1)[0]
    findings, severity, last = [], None, None
    for line in section.splitlines():
        m = SEV.match(line)
        if m:
            severity, last = m.group(1).lower(), None
            continue
        m = FIND.match(line)
        if m and severity:
            last = {
                "dimension": [d.strip() for d in (m.group("dim") or "").split(",") if d.strip()],
                "severity": severity,
                "category": m.group("cat"),
                "file": m.group("file"),
                "description": m.group("text").strip(),
            }
            if m.group("line"):
                last["line"] = int(m.group("line"))
            findings.append(last)
            continue
        if last is not None and line.startswith("  - Remediation: "):
            last["remediation"] = line[len("  - Remediation: "):].strip()
    return findings


def patch_hashes(repo, base, sha):
    """filename -> hash of the added and removed lines of base...sha."""
    data = gh(f"repos/{repo}/compare/{base}...{sha}?per_page=100")
    files = data.get("files") or []
    if len(files) >= 300:
        raise RuntimeError("compare truncated")
    out = {}
    for f in files:
        patch = f.get("patch")
        if patch is None:
            out[f["filename"]] = "nopatch:" + (f.get("sha") or "")
            continue
        lines = [l for l in patch.splitlines()
                 if l[:1] in ("+", "-") and not l.startswith(("+++", "---"))]
        out[f["filename"]] = hashlib.sha256("\n".join(lines).encode()).hexdigest()
    return out


def main():
    repo, number, head = os.environ["REPO"], os.environ["PR_NUMBER"], os.environ["PR_HEAD_SHA"]
    pr = gh(f"repos/{repo}/pulls/{number}")
    base = pr["base"]["ref"]
    pages = gh("--paginate", "--slurp", f"repos/{repo}/issues/{number}/comments?per_page=100")
    comments = [c for page in pages for c in page]
    prior = None
    for c in comments:
        body = c.get("body") or ""
        if ((c.get("user") or {}).get("type") == "Bot"
                and (c["user"].get("login") or "").startswith("fullsend-ai")
                and "<!-- fullsend:review-agent -->" in body and HEAD.search(body)):
            prior = c
    if prior is None:
        print("review-memory: no earlier review; first review")
        return
    prior_sha = HEAD.search(prior["body"]).group(1)
    findings = parse_review(prior["body"])
    if prior_sha == head:
        now = patch_hashes(repo, base, head)
        unchanged = sorted(now)
    else:
        before, now = patch_hashes(repo, base, prior_sha), patch_hashes(repo, base, head)
        unchanged = sorted(f for f in now if before.get(f) == now[f])
    unchanged_set = set(unchanged)

    os.makedirs(RUN_DIR, exist_ok=True)
    memory = {
        "prior_head_sha": prior_sha,
        "head_sha": head,
        "unchanged_files": unchanged,
        "changed_files": sorted(f for f in now if f not in unchanged_set),
        "findings": findings,
    }
    with open(os.path.join(RUN_DIR, "prior-findings.json"), "w") as fh:
        json.dump(memory, fh, indent=1)

    stats = {"prior_sha": prior_sha, "prior_findings": len(findings),
             "unchanged_files": len(unchanged), "changed_files": len(memory["changed_files"])}
    env_path = os.path.join(RUN_DIR, "coderabbit.json")
    if os.path.isfile(env_path):
        with open(env_path) as fh:
            envelope = json.load(fh)
        if envelope.get("status") == "ok" and isinstance(envelope.get("findings"), list):
            current = envelope["findings"]
            carried = []
            for f in findings:
                if "CodeRabbit" in f["dimension"] and f.get("file") in unchanged_set:
                    row = {"severity": f["severity"], "category": "coderabbit", "file": f["file"],
                           "description": f["description"], "actionable": True}
                    if f.get("line"):
                        row["line"] = str(f["line"])
                    if f.get("remediation"):
                        row["remediation"] = f["remediation"]
                    carried.append(row)
            fresh = [f for f in current if f.get("file") not in unchanged_set]
            rerolled = [f for f in current if f.get("file") in unchanged_set]
            envelope["findings"] = carried + fresh
            envelope.setdefault("review", {})["memory"] = {
                "carried_from_prior": len(carried),
                "fresh_on_changed_files": len(fresh),
                "rerun_on_unchanged_files_not_used": len(rerolled),
                "rerun_on_unchanged_files": [
                    {k: f.get(k) for k in ("severity", "file", "line", "description")} for f in rerolled],
            }
            with open(env_path, "w") as fh:
                json.dump(envelope, fh)
            stats.update(coderabbit_carried=len(carried), coderabbit_fresh=len(fresh),
                         coderabbit_rerun_unchanged=len(rerolled))
    print("review-memory: " + json.dumps(stats))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # fail open: the review runs as a first review
        print(f"::warning::review-memory failed, review runs without memory: {exc}")
        for name in ("prior-findings.json",):
            try:
                os.remove(os.path.join(RUN_DIR, name))
            except OSError:
                pass
        sys.exit(0)
