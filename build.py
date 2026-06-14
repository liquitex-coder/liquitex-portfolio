"""Build this portfolio with the Claim builder's web generator (FR-BLD-50).

The site is *generated* by claim_builder.web.render_site from the content model below — not
hand-written — and verified by claim_builder.web.verify_site. Run: python build.py
"""

from __future__ import annotations

import pathlib
import sys

from claim_builder.web import SiteContent, render_site, verify_site
from claim_builder.web.site_generator import Project, WorkItem, best_assurance

CONTENT = SiteContent(
    name="liquitex",
    role="AI-era Security & Verification Engineer",
    title_line_1="I build systems that verify",
    title_accent="what AI actually did.",
    lede=("Not 'the code looks fine' — the gap between what an agent said it did and what the "
          "diff actually shows. Deterministic, LLM-free in the verdict, and honest about its limits."),
    stats=(("4", "cooperating systems"), ("L0–L3", "auto-graded security"),
           ("0", "paper-tiger requirements")),
    projects=(
        Project("auditor", "Claim-Auditor",
                "An LLM-free, self-introspecting code auditor: spec↔code drift, false commit "
                "claims, resurrected discarded designs, illegitimate test-count reduction — plus "
                "a Critical Taboo Gate for catastrophic, irreversible operations.",
                "deterministic · LLM-free verdict · self-applied"),
        Project("builder", "Claim-Builder",
                "A generator/orchestrator that classifies each requirement by how it can be "
                "checked, builds into a constrained scaffold, attacks the result, and hands it to "
                "the auditor. Database design & query-correctness know-how included.",
                "decidability taxonomy · rebuttal layer · honest assurance"),
        Project("security", "Claim-Security",
                "Security built in from the start. A sealed, non-user-tamperable sandbox "
                "constructs and fires known and novel attacks, proposes grounded countermeasures, "
                "and adopts them through the rebuttal layer. L0–L3 grades; daily-refreshed intel.",
                "self-attack · OWASP-LLM · MITRE ATLAS · fail-closed"),
        Project("console", "Claim-Console",
                "The human control surface: pick the security grade and adoption mode, choose "
                "which verified intel feeds and product plugins are on. Choices, never weapons.",
                "user decisions · escalate-only · auditable"),
    ),
    principles=(
        "No paper tigers. Every requirement is witnessed by a passing test, enforced in CI.",
        "Honest assurance. A clean verdict certifies the absence of a known bad pattern, not correctness.",
        "Narrow what's decidable. Schema/type conformance, query equivalence, the double-entry "
        "invariant — pushed to proven; only intent stays human.",
        "Sealed self-attack. The security tool attacks itself in containment and never becomes a weapon.",
    ),
    work=(
        WorkItem("Claim platform", "AI-secure software construction",
                 "A four-repo system that takes a requirements definition and builds a product: "
                 "classified, generated, self-attacked, audited, signed. Ran SaaS and ERP-class "
                 "engagements end-to-end."),
        WorkItem("Deterministic verification", "claim-vs-reality detection",
                 "AST-based, LLM-free detectors for the gap between an agent's claims and the "
                 "actual diff, with a measured precision/recall harness."),
        WorkItem("AI-era security engineering", "OWASP-LLM · MITRE ATLAS · NIST AI RMF",
                 "Threat modeling and a continuous, sandboxed red-team loop for adaptive AI "
                 "adversaries, with grounded, literature-cited mitigations."),
    ),
    email="liquitex@gmail.com",
    github="https://github.com/liquitex-coder",
)


def main() -> int:
    out = pathlib.Path(__file__).resolve().parent
    files = render_site(CONTENT)
    for rel, text in files.items():
        path = out / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print(f"  wrote {rel} ({len(text)} bytes)")
    findings = verify_site(files)
    print(f"\n  verify_site → {best_assurance(findings).name}")
    failed = [f for f in findings if not f.ok]
    for f in findings:
        print(f"    {'✓' if f.ok else '✗'} {f.check}: {f.detail}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
