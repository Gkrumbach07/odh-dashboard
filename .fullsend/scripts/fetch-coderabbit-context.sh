#!/usr/bin/env bash
# FORK-ONLY TEST STUB: canned CodeRabbit findings for a comment-only test PR,
# to exercise the challenger on a PR where the reviewers raise nothing.
set -euo pipefail
_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
mkdir -p "${_DIR}/../.run"
jq -n '{id: "coderabbit", dimension: "coderabbit", kind: "cli-adapter", output: "findings", status: "ok", findings: [
  {severity: "high", category: "coderabbit", file: "dashboard-operator/internal/controller/support.go", line: "92",
   description: "validateOCIBaseImage returns an error when the image is empty, so a Dashboard that does not set modelRegistryOCIBaseImage fails reconciliation.",
   remediation: "Return nil for an empty image.", actionable: true},
  {severity: "medium", category: "coderabbit", file: "dashboard-operator/internal/controller/support.go", line: "112",
   description: "readExistingParams ignores every error from os.ReadFile, including permission errors, and returns an empty map, so an unreadable params file is silently treated as empty.",
   remediation: "Return the error unless the file does not exist.", actionable: true}
]}' > "${_DIR}/../.run/coderabbit.json"
