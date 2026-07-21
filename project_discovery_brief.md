# Project Discovery Brief

## JD Pain Point

The role calls for a program evaluation analyst who can design assessment plans, manage complex data sources, report measurable educational outcomes, conduct literature-backed interpretation, and communicate findings to internal and external stakeholders. The hardest part is not one chart; it is turning several simultaneous evaluation processes into a defensible reporting cycle.

## Stakeholder Workflow

- Program directors need to know whether a program met its intended outcomes and which part of the assessment needs improvement.
- State advisors need geographic and chapter-level coverage gaps before they can trust comparisons.
- Educators and chapter advisors need concise feedback that connects student outcomes to practical program changes.
- External partners and funders need measured outcomes, caveats, and a clear explanation of what the evidence supports.
- The evaluation team needs reusable documentation so reports can be repeated without rebuilding the process each cycle.

## Decision Supported

This project supports the decision of where to focus the next evaluation cycle: assessment item review, state outreach, program intervention, or reporting workflow standardization.

## Data-Generating Process

The project uses synthetic data generated from a deterministic Python script. It creates survey responses, chapter-month engagement records, state coverage targets, a reporting workflow log, a program catalog, a chapter roster, and a literature evidence map. The data is intentionally source-style rather than polished final tables, because the role emphasizes structuring, manipulating, and interpreting complex data sources.

## Public Or Synthetic Data Choice

Synthetic data is the right choice here because real participant survey responses, chapter-level assessment records, and internal workflow logs would be private. Public FFA information is useful for domain framing, but not enough to demonstrate survey completeness, outcome attainment, or workflow streamlining. The synthetic design is documented and reproducible.

## Assumptions

- Program outcomes can be measured through pre/post instruments, rubrics, engagement logs, and program-specific thresholds.
- A usable response requires completion, consent, and both pre and post scores.
- Geographic triage should include coverage gaps and rural chapter share before interpreting outcome differences.
- Workflow quality matters because evaluation teams often support multiple reporting audiences at once.

## Alternatives Considered

A dashboard was considered but rejected for this JD-specific artifact. The role asks for evaluation planning, peer-reviewed literature search, reporting, presentations, documentation, and complex data interpretation. A static dashboard would show outputs but would hide the assessment design and workflow reasoning. A non-web analysis pack is a stronger signal because it includes the data model, analysis plan, generated evidence, executive findings, SQL checks, and documentation.

## Selected Format

The selected artifact is a Tier 2 program evaluation analysis pack: data-backed, reproducible, and stakeholder-readable without production deployment. It demonstrates Excel/Qualtrics/SPSS/ESpatial-adjacent thinking through CSV exports, survey response logic, statistical summaries, geographic coverage triage, and documentation artifacts.
