#!/usr/bin/env python3
"""Read-only validation of Khidma product/technical documentation and safety gates."""
from __future__ import annotations
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "docs/OPERATING_PLAYBOOK.md",
    "docs/PRD_v0.1.md",
    "docs/EXECUTION_ORDER_v0.1.md",
    "docs/EXISTING_STATE_GAP_ANALYSIS.md",
    "docs/COLOR_POLICY_REVIEW_v0.1.md",
    "docs/COLOR_PALETTE_VALIDATION_PLAN_v0.1.md",
]
GUARDRAILS = [
    "لا تغيّر أي نظام قائم",
    "لا تنشر دون موافقة منفصلة",
    "أقل صلاحية",
    "التحقق من الصلاحيات على الخادم",
    "يمنع وضع بيانات الاعتماد أو الأسرار",
]

def validate(root: Path = ROOT) -> list[str]:
    issues = [f"ERROR: missing required document: {p}" for p in REQUIRED if not (root / p).is_file()]
    playbook = root / "docs/OPERATING_PLAYBOOK.md"
    content = playbook.read_text(encoding="utf-8").casefold() if playbook.is_file() else ""
    for term in GUARDRAILS:
        if term.casefold() not in content:
            issues.append(f"ERROR: operating playbook missing safeguard: {term}")
    return issues

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", default="artifacts/agent-contract-report.md")
    args = parser.parse_args()
    issues = validate()
    errors = [x for x in issues if x.startswith("ERROR:")]
    lines = [
        "# Khidma Product & Technical Agent — Contract Validation",
        "",
        f"- Result: **{'FAIL' if errors else 'PASS'}**",
        "- Scope: required product documents and technical/security approval safeguards.",
        "- External actions: none; no website changes, deployment, payment, data migration, or permission changes.",
        "",
        "## Findings",
    ]
    lines.extend([f"- {x}" for x in issues] if issues else ["- No issues detected."])
    lines.append("")
    output = ROOT / args.report
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(chr(10).join(lines), encoding="utf-8")
    print(chr(10).join(lines))
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
