<!-- fullsend:review-agent -->
<!-- fullsend:review-findings-v2:eyJ2ZXJzaW9uIjoyLCJhY3Rpb24iOiJjb21tZW50IiwiZmluZGluZ3MiOlt7InNldmVyaXR5IjoibWVkaXVtIiwiY2F0ZWdvcnkiOiJsb2dpYy1lcnJvciIsImZpbGUiOiIuZnVsbHNlbmQvc2NyaXB0cy9wcl9vd25fY2hhbmdlcy5weSIsImlkIjoiZl8yOTEyZjFjYWU4MDI1NjU1IiwibGluZSI6MTQyLCJhY3Rpb25hYmxlIjp0cnVlLCJkaW1lbnNpb24iOiJjb3JyZWN0bmVzcyJ9LHsic2V2ZXJpdHkiOiJtZWRpdW0iLCJjYXRlZ29yeSI6ImxvZ2ljLWVycm9yIiwiZmlsZSI6Ii5mdWxsc2VuZC9wZXJzb25hcy9yYmFjLXJldmlldy5tZCIsImlkIjoiZl9hOWE0M2EwNjhlNTFhNDk3IiwibGluZSI6MTUyLCJhY3Rpb25hYmxlIjp0cnVlLCJkaW1lbnNpb24iOiJjb3JyZWN0bmVzcyJ9LHsic2V2ZXJpdHkiOiJsb3ciLCJjYXRlZ29yeSI6ImVkZ2UtY2FzZSIsImZpbGUiOiIuZnVsbHNlbmQvc2NyaXB0cy9wcl9vd25fY2hhbmdlcy5weSIsImlkIjoiZl83MWNmZjY2ZjUzMTgyNGZjIiwibGluZSI6MTM5LCJhY3Rpb25hYmxlIjp0cnVlLCJkaW1lbnNpb24iOiJjb3JyZWN0bmVzcyJ9LHsic2V2ZXJpdHkiOiJtZWRpdW0iLCJjYXRlZ29yeSI6InJiYWMtdmlvbGF0aW9uIiwiZmlsZSI6Ii5mdWxsc2VuZC9wZXJzb25hcy9yYmFjLXJldmlldy5tZCIsImlkIjoiZl9jOTc1NWIxMzhkZTMwZGQzIiwibGluZSI6MTUwLCJhY3Rpb25hYmxlIjp0cnVlLCJkaW1lbnNpb24iOiJzZWN1cml0eSJ9LHsic2V2ZXJpdHkiOiJtZWRpdW0iLCJjYXRlZ29yeSI6InN0YWxlLWRvYyIsImZpbGUiOiIuZnVsbHNlbmQvcGVyc29uYXMvZG9jcy1jdXJyZW5jeS5tZCIsImlkIjoiZl9hNDRhZTViMzBlODNiNWZkIiwibGluZSI6MTE3LCJhY3Rpb25hYmxlIjp0cnVlLCJkaW1lbnNpb24iOiJkb2NzLWN1cnJlbmN5In1dfQ== -->
<!-- coderabbit-memory-v1:eyJ2ZXJzaW9uIjoxLCJoZWFkX3NoYSI6IjQ3YjFiNTEzMjI4MjlkZTZjZmE3ZmEzOTA0YmIyZDc3ZDg3MTc4YTYiLCJmaW5kaW5ncyI6W10sImJhc2VfcmVmIjoibWFpbiIsImJhc2Vfc2hhIjoiNjI5NjRkYzUyZTFjZjc5NGNiMDAwYjZjNzJlNjUwZDJhYzcxOGIwMCJ9 -->
<!-- **Head SHA:** 47b1b51322829de6cfa7fa3904bb2d77d87178a6 -->

Finished Review · `comment` · Commit: `47b1b51`
Started 18:07 UTC · Completed 18:34 UTC · [View workflow run](https://example.invalid/github/opendatahub-io/odh-dashboard/actions/runs/49867725836)

## Change summary

Narrows style, documentation and RBAC re-reviews to newly introduced PR lines, using a host-generated patch comparison to exclude base-merge noise and restoring full RBAC scope for permission changes. Adds an orchestrator rule to leave unidentifiable prior findings open rather than fail the review, plus staging, drift checks, fixtures and documentation.

## Status

💬 **Needs human judgment** — 4 non-gating findings. Human still finalizes.

### Signals

| Signal | Level | Assessment |
| --- | --- | --- |
| Risk | `high` | This changes the repository-wide review pipeline: four reviewers receive narrower re-review scope, and the orchestrator gets new rules for retaining unverifiable prior findings instead of failing. Mistakes could affect review coverage and disposition handling across otherwise unrelated feature packages. |
| Confidence | `medium` | The full diff matches the described re-review changes, with committed fixture tests for patch comparison and checks for staging, fallback behavior and prompt drift. Evidence remains partial for the central prompt-driven behavior: those structural checks do not demonstrate an actual re-review retaining an unverifiable finding while completing normally, and the body explicitly reports no live re-review yet. |

### Checks

| Check | Status | Details |
| --- | --- | --- |
| Test: Automation | 🟡 warning | Durable self-tests cover the main path, but conservative scoping edges lack coverage.<br><br>pr_own_changes.py tests shifted hunks, edits and invalid compares; it does not exercise newly entered patchless files, changed binary blobs or deletion-only changes.<br><br>Add fixtures asserting whole-file fallback for unavailable patches and the expected output for removal-only edits. |
| Test: Efficiency | ✅ pass | Appropriate lightweight tiers: pr_own_changes.py self-tests plus mocked host integration in pre-review.sh. |
| Test: Evidence depth | 🟡 warning | Reported self-tests verify staging and drift guards, not the changed orchestrator decision.<br><br>The body explicitly reports no live re-review; phrase checks and existing ledger tests do not demonstrate that an ambiguous prior now permits a completed review.<br><br>Supply a representative sandbox replay or evaluation showing an unmatchable prior left open, current findings retained and a carried high still blocking approval. |
| Test: Visual evidence | ➖ N/A | none: internal review scripts, prompts and configuration change no rendered UI. |
| PR description: Problem | ✅ pass | The body explains recurring failed re-reviews, their reviewer impact, and the ambiguity behind them. |
| PR description: Solution | ✅ pass | The body explains the open-finding fallback, its rationale, safeguards, dependency, and limitations. |
| PR description: Evidence | ✅ pass | The body supplies diagnostic examples and local self-test results, and notes live validation remains pending. |

## Findings

### Medium (4)

- `Correctness` · **logic-error** ([.fullsend/scripts/pr_own_changes.py:142](https://example.invalid/github/opendatahub-io/odh-dashboard/pull/11101/changes#diff-1f773e55d6241275ce90d45c8eeaa23a377c4536a4c861f16e3aa604e400ab6aR142)): Comparing only added/removed text makes actual relocations invisible. Moving the same added line from one function to another, with different unchanged context, returns an empty file list. Reordering previously added lines also produces new_lines: [] because the Counter discards ordering. The scoped reviewers consequently cannot report issues introduced by those edits, even though they are changes since the previous review. See also: the separate [edge-case] finding near this location.
  - Remediation: Match additions using location/context-aware, order-preserving correspondence rather than file-wide text equality and multisets. Conservatively mark ambiguous relocations as changed, and add regression tests for moved and reordered additions.

- `Correctness` · **logic-error** ([.fullsend/personas/rbac-review.md:152](https://example.invalid/github/opendatahub-io/odh-dashboard/pull/11101/changes#diff-77a979a92c52bd2ae33ef9057c3226de2dde720d4b87b28a951e3b24678646f6R152)): The full-scope exception checks only new lines, so it cannot detect a deletion-only permission change. For example, removing a previously added `if (!canRead) return null;` while retaining another PR addition produces new_lines: [] and dropped_lines: 1. This prompt then requires no new findings instead of rechecking the newly unprotected code. Saying that new lines can 'remove' a gate does not cover removed lines. See also: [rbac-violation] finding at this location.
  - Remediation: Evaluate the full incremental patch, including deletions and files leaving the PR, when deciding whether a permission gate changed. Treat deletion-only or unanchored permission changes conservatively, and test removal of a previously added gate.

- `CodeRabbit` · **rbac-violation** ([.fullsend/personas/rbac-review.md:150](https://example.invalid/github/opendatahub-io/odh-dashboard/pull/11101/changes#diff-77a979a92c52bd2ae33ef9057c3226de2dde720d4b87b28a951e3b24678646f6R150)): **Deletion-only permission-gate removals skip full-PR review.**  A push that only removes a permission gate, such as `if (!allowed) return null;`, leaves `new_lines` empty for that file. The full-scope trigger requires a file with new lines, and its gate clause applies only to new lines. The `new_removals` count is recorded, but no review rule reads it. The reviewer therefore keeps narrow scope and cannot report the removed gate's consequence in unchanged code.  Make the full-scope trigger match a permission-file change that removes lines, not only one that adds or changes lines. The JSON gives only a removal count, not the removed text, so the trigger must not depend on reading removed content. Keep narrow scope for unrelated edits. Open prior findings still get checked under rule 4, but a gate removal that no prior finding covers is not reviewed.

- `CodeRabbit` · **stale-doc** ([.fullsend/personas/docs-currency.md:117](https://example.invalid/github/opendatahub-io/odh-dashboard/pull/11101/changes#diff-9df426cd970ab5cb04ca271dd4a62d0ec8dc68ff5334f86e19132415ffc6b6d0R117)): **Include removed identifiers in re-review searches.**  If a push renames `legacyOption` to `replacementOption`, these rules permit searching only for `replacementOption`. Unchanged documentation that still names `legacyOption` is excluded. A deletion-only change excludes the removed identifier entirely.  Extract identifiers from both added and removed incremental lines. Keep the restriction against searching identifiers from unrelated earlier changes. This preserves the stock rename/removal checks without restoring whole-PR searches.

### Low (1)

- `Correctness` · **edge-case** ([.fullsend/scripts/pr_own_changes.py:139](https://example.invalid/github/opendatahub-io/odh-dashboard/pull/11101/changes#diff-1f773e55d6241275ce90d45c8eeaa23a377c4536a4c861f16e3aa604e400ab6aR139)) · actionable follow-up: A file newly entering the PR without a GitHub patch, such as a new binary or oversized file, reaches parse_patch(None) and raises AttributeError. The `before is None` branch bypasses both missing-patch branches. The shell wrapper catches the nonzero exit, but discards the entire precise change list and falls back to stock scoping instead of marking just that file as changed in full. See also: the separate [logic-error] finding near this location.
  - Remediation: Handle a missing head patch before branching on whether the file existed previously, and add a test for a newly entered file without a patch.

## TODO

Address all **gating** findings. Addressing **non-gating** findings is optional.

- **5 non-gating** (4 medium, 1 low) — 3 with a suggested fix

Judgement
- A human must decide whether to approve: risk is high. This changes the repository-wide review pipeline: four reviewers receive narrower re-review scope, and the orchestrator gets new rules for retaining unverifiable prior findings instead of failing. Mistakes could affect review coverage and dispos...

<details>
<summary>🔍 <strong>Review details</strong> — 10 producer(s) ran, 1 unavailable, 3 skipped</summary>

### Producers

| Producer | Type | Ran | Result |
| --- | --- | --- | --- |
| PR description | check | ✅ | 3 checks: 3 pass |
| Test impact | check | ✅ | 4 checks: 2 warning, 1 pass, 1 N/A |
| Jira | context | ⚪ | no issue key |
| CodeRabbit | findings | ✅ | 4 findings: coderabbit |
| Correctness | findings | ✅ | 3 findings: logic-error, edge-case |
| Cross-repo contracts | findings | ➖ | not selected |
| Docs currency | findings | ✅ | No findings. |
| Intent coherence | findings | ✅ | No findings. |
| RBAC | findings | ➖ | not selected |
| Security | findings | ✅ | 1 finding: injection-vuln |
| Style | findings | ➖ | not selected |
| Style conventions | findings | ✅ | No findings. |
| Product ask | section | ✅ | product_ask none |
| Rating | signal | ✅ | risk high · confidence medium |

### Challenger

Adjudicated 8 findings; kept 0 (downgraded 1).

### Signals

+1356 / −6 · 15 files

### Labels

- `infrastructure` — add: This PR changes internal review infrastructure and re-review automation.


</details>
