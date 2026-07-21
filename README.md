# FFA Program Evaluation Assessment Pack

## Motivation

Program evaluation is only useful when it helps educators, program directors, state advisors, and external partners make a better next decision. I built this analysis pack to model a repeatable evaluation cycle for national agricultural education programming: define measurable outcomes, collect usable assessment data, find coverage gaps, connect findings to literature, and turn reporting into a documented workflow.

## What This Project Is

This is a non-web, data-backed program evaluation analysis pack. It combines synthetic survey exports, chapter engagement records, state coverage targets, reporting workflow logs, a program catalog, and a literature evidence map into reproducible findings and recommendations.

The pack is designed for the kind of work that happens before a dashboard is useful: assessment planning, data completeness checks, outcome interpretation, geographic triage, and stakeholder-ready documentation.

## Why This Problem Matters

A national youth leadership and agricultural education organization has to evaluate programs across many stakeholders at once. A program director may need outcome evidence, a state advisor may need participation gaps, a funder may need a concise impact table, and an evaluation team may need to know whether the data is complete enough to defend the conclusion.

Without a shared evaluation packet, teams can confuse activity counts with outcomes, overstate findings from incomplete survey data, or spend too much time rebuilding the same report for every audience.

## Data Or Evidence Used

All data is synthetic and generated from `scripts/generate_program_evaluation_pack.py`. The data model mirrors likely source systems:

- `participant_survey_responses.csv`: 2,800 synthetic survey responses with completion, consent, pre/post outcome scores, survey channel, and usability flags.
- `chapter_engagement_monthly.csv`: 1,440 chapter-month engagement rows with participation, sessions, contact hours, resource views, and report submission.
- `state_coverage_targets.csv`: 54 state and territory rows for ESpatial-style coverage triage.
- `reporting_workflow_log.csv`: 168 reporting deliverables with cycle time, due date, rework, and documentation signals.
- `program_catalog.csv`, `chapter_roster.csv`, and `literature_evidence_map.csv`: supporting source tables for program objectives, chapter context, and literature-backed interpretation.

## How The Project Works

The Python script generates the source-style CSVs, computes program and workflow summaries, writes executive findings, and renders evidence images into `docs/images/`.

The analysis follows four steps:

1. Check whether survey responses are usable for outcome analysis.
2. Compare outcome attainment against program-specific targets.
3. Rank geographic coverage gaps for state advisor outreach.
4. Summarize reporting cycle time, rework, and documentation quality.

## Outputs Or Views

### Program Outcome Attainment

![Program outcome attainment by program](docs/images/outcome_attainment_by_program.png)

This figure compares each program's outcome goal rate with its target. It supports program-specific assessment review instead of a broad, unfocused improvement plan.

### Geographic Coverage Triage

![Geographic coverage gap priority](docs/images/geographic_coverage_gap_priority.png)

This ESpatial-style priority view ranks states and territories by response coverage gap, chapter coverage, and rural chapter share. It supports targeted outreach before final outcome claims are made.

### Evaluation Readiness

![Evaluation readiness heatmap](docs/images/evaluation_readiness_heatmap.png)

This scorecard combines outcome attainment, data completeness, engagement, and reporting readiness so stakeholders can see which programs need measurement cleanup versus program intervention.

Generated output files:

- `analysis/outputs/program_outcome_summary.csv`
- `analysis/outputs/participant_engagement_summary.csv`
- `analysis/outputs/geographic_coverage_gaps.csv`
- `analysis/outputs/workflow_reporting_summary.csv`
- `analysis/outputs/evaluation_readiness_scorecard.csv`
- `analysis/outputs/generated_metrics.md`

## What The Analysis Says

Across 2,800 synthetic survey responses, 2,335 were usable for outcome analysis, for an 83.4% usable response rate. Average learning gain was 10.5 points, but outcome goal attainment varied sharply by program.

The most important interpretation is not that one program is permanently underperforming. It is that some programs need item-level review, some states need more usable responses before equity claims are defensible, and reporting operations need a standing template to reduce rework.

## Recommendations

1. Run a pre/post item review for the lowest-attainment programs before the next survey launch.
2. Use `geographic_coverage_gaps.csv` as the next state advisor outreach list, especially where coverage gaps and rural chapter share overlap.
3. Standardize a program director packet with one outcome table, one coverage exception table, one literature-backed interpretation note, and one decision request.
4. Treat reporting cycle time, rework rate, and documentation updates as evaluation operations metrics, not administrative afterthoughts.

## Repository Structure

```text
.
├── README.md
├── STATUS.md
├── project_discovery_brief.md
├── data_dictionary.md
├── requirements.txt
├── data/
├── analysis/
│   ├── analysis_plan.md
│   ├── executive_findings.md
│   ├── sql_checks.sql
│   └── outputs/
├── docs/
│   └── images/
└── scripts/
    └── generate_program_evaluation_pack.py
```

## How To Run Or Inspect

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/generate_program_evaluation_pack.py
```

Inspect the generated findings in `analysis/executive_findings.md`, output tables in `analysis/outputs/`, and rendered evidence in `docs/images/`.

## Caveats And Limitations

This repository uses synthetic data. It does not report actual National FFA Organization performance, member records, chapter records, survey exports, or internal workflow data. The literature map is a compact evidence scaffold, not a full systematic review. The coverage priority score is intended for triage and should not be interpreted as a final equity measure without real sampling design review.
