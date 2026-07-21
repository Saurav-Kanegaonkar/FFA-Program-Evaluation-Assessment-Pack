from __future__ import annotations

from pathlib import Path
import textwrap

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "analysis" / "outputs"
IMAGE_DIR = ROOT / "docs" / "images"

RNG = np.random.default_rng(42)


PROGRAMS = [
    {
        "program_id": "P01",
        "program_name": "Agriscience Fair Research Prep",
        "strategic_priority": "Research readiness",
        "primary_outcome": "experimental_design_confidence",
        "target_goal_rate": 0.72,
        "target_gain": 12,
        "assessment_method": "pre/post survey plus rubric",
    },
    {
        "program_id": "P02",
        "program_name": "CDE/LDE Competition Readiness",
        "strategic_priority": "Career and leadership development",
        "primary_outcome": "career_skill_application",
        "target_goal_rate": 0.70,
        "target_gain": 10,
        "assessment_method": "coach checklist plus participant survey",
    },
    {
        "program_id": "P03",
        "program_name": "Chapter Officer Leadership Institute",
        "strategic_priority": "Student leadership",
        "primary_outcome": "leadership_self_efficacy",
        "target_goal_rate": 0.76,
        "target_gain": 11,
        "assessment_method": "Qualtrics pre/post instrument",
    },
    {
        "program_id": "P04",
        "program_name": "SAE Planning Bootcamp",
        "strategic_priority": "Work-based learning",
        "primary_outcome": "sae_plan_completion",
        "target_goal_rate": 0.68,
        "target_gain": 9,
        "assessment_method": "portfolio milestone extract",
    },
    {
        "program_id": "P05",
        "program_name": "Teacher Advisor Evaluation Clinic",
        "strategic_priority": "Educator capacity",
        "primary_outcome": "assessment_plan_quality",
        "target_goal_rate": 0.74,
        "target_gain": 8,
        "assessment_method": "advisor rubric plus workflow log",
    },
    {
        "program_id": "P06",
        "program_name": "Alumni Mentor Connection Pilot",
        "strategic_priority": "Community connection",
        "primary_outcome": "mentor_touchpoint_completion",
        "target_goal_rate": 0.66,
        "target_gain": 7,
        "assessment_method": "mentor log plus participant pulse",
    },
    {
        "program_id": "P07",
        "program_name": "Grant-Funded Innovation Showcase",
        "strategic_priority": "Program innovation",
        "primary_outcome": "project_milestone_attainment",
        "target_goal_rate": 0.71,
        "target_gain": 10,
        "assessment_method": "chapter submission plus rubric",
    },
    {
        "program_id": "P08",
        "program_name": "Classroom Assessment Support Series",
        "strategic_priority": "Instructional support",
        "primary_outcome": "formative_assessment_use",
        "target_goal_rate": 0.73,
        "target_gain": 8,
        "assessment_method": "educator survey plus artifact review",
    },
]

STATES = [
    ("AL", "South"), ("AK", "West"), ("AZ", "West"), ("AR", "South"), ("CA", "West"),
    ("CO", "West"), ("CT", "Northeast"), ("DE", "Northeast"), ("FL", "South"),
    ("GA", "South"), ("HI", "West"), ("ID", "West"), ("IL", "Midwest"), ("IN", "Midwest"),
    ("IA", "Midwest"), ("KS", "Midwest"), ("KY", "South"), ("LA", "South"), ("ME", "Northeast"),
    ("MD", "Northeast"), ("MA", "Northeast"), ("MI", "Midwest"), ("MN", "Midwest"),
    ("MS", "South"), ("MO", "Midwest"), ("MT", "West"), ("NE", "Midwest"), ("NV", "West"),
    ("NH", "Northeast"), ("NJ", "Northeast"), ("NM", "West"), ("NY", "Northeast"),
    ("NC", "South"), ("ND", "Midwest"), ("OH", "Midwest"), ("OK", "South"), ("OR", "West"),
    ("PA", "Northeast"), ("RI", "Northeast"), ("SC", "South"), ("SD", "Midwest"),
    ("TN", "South"), ("TX", "South"), ("UT", "West"), ("VT", "Northeast"), ("VA", "South"),
    ("WA", "West"), ("WV", "South"), ("WI", "Midwest"), ("WY", "West"), ("DC", "Northeast"),
    ("PR", "Territory"), ("VI", "Territory"), ("GU", "Territory"),
]


def ensure_dirs() -> None:
    for directory in [DATA_DIR, OUTPUT_DIR, IMAGE_DIR]:
        directory.mkdir(parents=True, exist_ok=True)


def save_csv(frame: pd.DataFrame, path: Path) -> None:
    frame.to_csv(path, index=False)


def generate_program_catalog() -> pd.DataFrame:
    catalog = pd.DataFrame(PROGRAMS)
    catalog["evaluation_owner"] = [
        "Research and impact",
        "Education programs",
        "Leadership development",
        "Work-based learning",
        "Educator support",
        "Alumni engagement",
        "Foundation programs",
        "Classroom resources",
    ]
    catalog["reporting_audience"] = [
        "Program directors",
        "Event staff and state advisors",
        "Leadership team",
        "Educators and chapter advisors",
        "Evaluation team",
        "External partners",
        "Funders",
        "Curriculum stakeholders",
    ]
    return catalog


def generate_chapters() -> pd.DataFrame:
    state_codes = [state for state, _ in STATES]
    state_region = dict(STATES)
    weights = np.array([1.9 if state in {"TX", "CA", "IN", "OH", "IA", "GA", "NC", "MO"} else 1.0 for state in state_codes])
    weights = weights / weights.sum()
    rows = []
    for idx in range(180):
        state = RNG.choice(state_codes, p=weights)
        rurality = RNG.choice(["rural", "small_town", "suburban", "urban"], p=[0.46, 0.25, 0.21, 0.08])
        base_members = {"rural": 74, "small_town": 91, "suburban": 112, "urban": 86}[rurality]
        rows.append(
            {
                "chapter_id": f"CH{idx + 1:04d}",
                "chapter_name": f"{state} Chapter {idx + 1:03d}",
                "state": state,
                "region": state_region[state],
                "rurality": rurality,
                "active_members": int(max(22, RNG.normal(base_members, 28))),
                "advisor_tenure_years": round(float(max(0.5, RNG.gamma(2.0, 2.2))), 1),
                "prior_evaluation_participation": bool(RNG.random() < 0.58),
                "broadband_access_score": round(float(np.clip(RNG.normal(0.72 if rurality == "rural" else 0.84, 0.12), 0.35, 0.99)), 2),
            }
        )
    return pd.DataFrame(rows)


def generate_engagement(chapters: pd.DataFrame) -> pd.DataFrame:
    months = pd.period_range("2025-09", "2026-04", freq="M")
    program_ids = [program["program_id"] for program in PROGRAMS]
    rows = []
    for _, chapter in chapters.iterrows():
        chapter_effect = RNG.normal(0, 0.07)
        for month in months:
            program_id = RNG.choice(program_ids)
            rural_penalty = -0.04 if chapter["rurality"] == "rural" else 0.02
            eval_boost = 0.05 if chapter["prior_evaluation_participation"] else -0.03
            participation_rate = np.clip(RNG.normal(0.55 + chapter_effect + rural_penalty + eval_boost, 0.12), 0.12, 0.93)
            participants = int(max(4, round(chapter["active_members"] * participation_rate)))
            sessions = int(max(1, RNG.poisson(2.5 + participants / 70)))
            contact_hours = round(float(sessions * participants * RNG.uniform(0.8, 1.7)), 1)
            rows.append(
                {
                    "month": str(month),
                    "chapter_id": chapter["chapter_id"],
                    "state": chapter["state"],
                    "region": chapter["region"],
                    "program_id": program_id,
                    "active_participants": participants,
                    "member_participation_rate": round(float(participation_rate), 3),
                    "sessions_delivered": sessions,
                    "student_contact_hours": contact_hours,
                    "advisor_checkins": int(max(0, RNG.poisson(1.4 + eval_boost * 5))),
                    "digital_resource_views": int(max(0, RNG.normal(participants * 1.8, 18))),
                    "chapter_report_submitted": bool(RNG.random() < (0.84 + eval_boost)),
                }
            )
    return pd.DataFrame(rows)


def generate_survey_responses(chapters: pd.DataFrame) -> pd.DataFrame:
    program_lookup = {program["program_id"]: program for program in PROGRAMS}
    program_ids = list(program_lookup)
    rows = []
    chapter_lookup = chapters.set_index("chapter_id")
    chapter_ids = chapters["chapter_id"].to_numpy()
    selection_weights = chapters["active_members"].to_numpy(dtype=float)
    selection_weights = selection_weights / selection_weights.sum()
    for idx in range(2800):
        chapter_id = RNG.choice(chapter_ids, p=selection_weights)
        chapter = chapter_lookup.loc[chapter_id]
        program_id = RNG.choice(program_ids)
        program = program_lookup[program_id]
        grade_band = RNG.choice(["9-10", "11-12", "postsecondary"], p=[0.42, 0.53, 0.05])
        channel = RNG.choice(["Qualtrics link", "paper import", "chapter tablet"], p=[0.76, 0.14, 0.10])
        completed = RNG.random() < (0.93 if channel == "Qualtrics link" else 0.86)
        consent = RNG.random() < 0.975
        pre_missing = RNG.random() < (0.025 if channel == "Qualtrics link" else 0.06)
        post_missing = RNG.random() < (0.04 if completed else 0.44)
        base_pre = RNG.normal(58, 11)
        program_gain = program["target_gain"] + RNG.normal(0, 5)
        engagement_gain = 2.2 if chapter["prior_evaluation_participation"] else -1.0
        rural_adjustment = -1.4 if chapter["rurality"] == "rural" and chapter["broadband_access_score"] < 0.65 else 0.7
        pre_score = None if pre_missing else round(float(np.clip(base_pre, 18, 95)), 1)
        post_score = None if post_missing else round(float(np.clip((pre_score or base_pre) + program_gain + engagement_gain + rural_adjustment, 20, 100)), 1)
        usable = bool(completed and consent and pre_score is not None and post_score is not None)
        goal_threshold = 72 + (program["target_gain"] / 3)
        rows.append(
            {
                "response_id": f"SR{idx + 1:05d}",
                "chapter_id": chapter_id,
                "state": chapter["state"],
                "region": chapter["region"],
                "rurality": chapter["rurality"],
                "program_id": program_id,
                "grade_band": grade_band,
                "survey_channel": channel,
                "completed_survey": completed,
                "consent_to_use": consent,
                "pre_score": pre_score,
                "post_score": post_score,
                "learning_gain": None if pre_score is None or post_score is None else round(float(post_score - pre_score), 1),
                "confidence_rating": None if not completed else int(np.clip(round(RNG.normal(4.0, 0.8)), 1, 5)),
                "program_relevance_rating": None if not completed else int(np.clip(round(RNG.normal(4.1, 0.7)), 1, 5)),
                "outcome_goal_met": bool(usable and post_score >= goal_threshold),
                "usable_for_analysis": usable,
                "response_seconds": int(max(35, RNG.normal(420 if completed else 95, 130))),
                "qualitative_theme": RNG.choice(
                    ["career clarity", "advisor support", "practice access", "mentor connection", "assessment confusion", "travel barrier"],
                    p=[0.24, 0.18, 0.20, 0.14, 0.14, 0.10],
                ),
            }
        )
    return pd.DataFrame(rows)


def generate_state_coverage(chapters: pd.DataFrame, surveys: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for state, region in STATES:
        state_chapters = chapters[chapters["state"] == state]
        state_surveys = surveys[surveys["state"] == state]
        target = int(max(35, round(state_chapters["active_members"].sum() * 0.12))) if len(state_chapters) else 35
        usable = int(state_surveys["usable_for_analysis"].sum())
        participating_chapters = int(state_surveys["chapter_id"].nunique())
        eligible_chapters = int(max(len(state_chapters), 1))
        rural_share = 0 if len(state_chapters) == 0 else float((state_chapters["rurality"] == "rural").mean())
        coverage_rate = usable / target
        rows.append(
            {
                "state": state,
                "region": region,
                "eligible_chapters": eligible_chapters,
                "participating_chapters": participating_chapters,
                "estimated_active_members": int(state_chapters["active_members"].sum()),
                "target_usable_responses": target,
                "usable_responses": usable,
                "response_coverage_rate": round(float(coverage_rate), 3),
                "chapter_coverage_rate": round(float(participating_chapters / eligible_chapters), 3),
                "rural_chapter_share": round(rural_share, 3),
                "espatial_priority_score": round(float(np.clip((1 - min(coverage_rate, 1)) * 55 + rural_share * 30 + RNG.normal(8, 4), 0, 100)), 1),
            }
        )
    return pd.DataFrame(rows)


def generate_workflow_log() -> pd.DataFrame:
    deliverables = [
        "survey launch QA",
        "program director pulse report",
        "state advisor extract",
        "board-ready findings deck",
        "rubric coding QA",
        "literature scan memo",
        "data completeness exception log",
        "funder outcome table",
    ]
    stakeholder_groups = ["education programs", "foundation", "state associations", "teacher advisors", "executive leadership"]
    rows = []
    for idx in range(168):
        deliverable = RNG.choice(deliverables)
        template_reused = RNG.random() < 0.63
        requested = pd.Timestamp("2025-09-01") + pd.Timedelta(days=int(RNG.integers(0, 220)))
        base_cycle = {
            "survey launch QA": 4,
            "program director pulse report": 7,
            "state advisor extract": 3,
            "board-ready findings deck": 11,
            "rubric coding QA": 5,
            "literature scan memo": 9,
            "data completeness exception log": 3,
            "funder outcome table": 6,
        }[deliverable]
        cycle = max(1, int(round(RNG.normal(base_cycle - (1.7 if template_reused else 0), 2.0))))
        due = requested + pd.Timedelta(days=int(base_cycle + RNG.integers(-1, 4)))
        completed = requested + pd.Timedelta(days=cycle)
        rows.append(
            {
                "workflow_item_id": f"WF{idx + 1:04d}",
                "requested_date": requested.date().isoformat(),
                "completed_date": completed.date().isoformat(),
                "due_date": due.date().isoformat(),
                "stakeholder_group": RNG.choice(stakeholder_groups),
                "deliverable_type": deliverable,
                "template_reused": template_reused,
                "cycle_time_days": cycle,
                "on_time": bool(completed <= due),
                "rework_required": bool(RNG.random() < (0.12 if template_reused else 0.27)),
                "documentation_updated": bool(RNG.random() < (0.78 if template_reused else 0.48)),
            }
        )
    return pd.DataFrame(rows)


def generate_literature_map() -> pd.DataFrame:
    rows = [
        ("positive youth development", "Lerner et al. (2005), Journal of Early Adolescence", "Use leadership, competence, connection, and confidence as outcome families.", "program outcome design"),
        ("after-school program quality", "Durlak, Weissberg, and Pachan (2010), American Journal of Community Psychology", "Track implementation quality and skill-building sequence, not only participation counts.", "program quality measures"),
        ("experiential learning", "Kolb (1984), Experiential Learning", "Treat reflection and applied practice as measurable components in career-readiness programming.", "survey item bank"),
        ("youth-adult partnerships", "Zeldin, Christens, and Powers (2013), American Journal of Community Psychology", "Include mentor and advisor touchpoints as mechanisms for student agency.", "engagement dosage"),
        ("agricultural education SAE", "Roberts and Harlin (2007), Journal of Agricultural Education", "Measure SAE planning and supervised experience quality alongside completion.", "SAE rubric"),
        ("evaluation utilization", "Patton (2008), Utilization-Focused Evaluation", "Design reporting around the decision each stakeholder must make after the findings.", "reporting workflow"),
        ("survey response quality", "Dillman, Smyth, and Christian (2014), Internet, Phone, Mail, and Mixed-Mode Surveys", "Monitor usable response rate and mode effects before interpreting outcomes.", "data quality checks"),
        ("logic model practice", "W.K. Kellogg Foundation (2004), Logic Model Development Guide", "Connect inputs, activities, outputs, short-term outcomes, and impact assumptions.", "assessment plan structure"),
        ("geographic equity", "National Academies youth program evaluation guidance", "Disaggregate reach and outcomes by place when program access varies.", "coverage gap review"),
        ("continuous improvement", "Bryk et al. (2015), Learning to Improve", "Use practical measures and iterative cycles to convert findings into operating routines.", "documentation and workflow"),
    ]
    return pd.DataFrame(rows, columns=["evidence_theme", "source", "evaluation_implication", "where_used_in_pack"])


def analyze(catalog: pd.DataFrame, chapters: pd.DataFrame, engagement: pd.DataFrame, surveys: pd.DataFrame, coverage: pd.DataFrame, workflow: pd.DataFrame) -> dict:
    surveys_with_catalog = surveys.merge(catalog[["program_id", "program_name", "target_goal_rate", "target_gain"]], on="program_id", how="left")
    program_summary = (
        surveys_with_catalog.groupby(["program_id", "program_name", "target_goal_rate"], as_index=False)
        .agg(
            responses=("response_id", "count"),
            usable_responses=("usable_for_analysis", "sum"),
            avg_pre_score=("pre_score", "mean"),
            avg_post_score=("post_score", "mean"),
            avg_learning_gain=("learning_gain", "mean"),
            outcome_goal_rate=("outcome_goal_met", "mean"),
        )
    )
    program_summary["usable_response_rate"] = program_summary["usable_responses"] / program_summary["responses"]
    program_summary["target_gap_points"] = (program_summary["outcome_goal_rate"] - program_summary["target_goal_rate"]) * 100
    numeric_cols = ["avg_pre_score", "avg_post_score", "avg_learning_gain", "outcome_goal_rate", "usable_response_rate", "target_gap_points"]
    program_summary[numeric_cols] = program_summary[numeric_cols].round(3)
    program_summary = program_summary.sort_values("target_gap_points")
    save_csv(program_summary, OUTPUT_DIR / "program_outcome_summary.csv")

    engagement_summary = (
        engagement.merge(catalog[["program_id", "program_name"]], on="program_id", how="left")
        .groupby(["program_id", "program_name"], as_index=False)
        .agg(
            avg_participation_rate=("member_participation_rate", "mean"),
            total_contact_hours=("student_contact_hours", "sum"),
            avg_resource_views=("digital_resource_views", "mean"),
            report_submission_rate=("chapter_report_submitted", "mean"),
        )
    )
    engagement_summary[["avg_participation_rate", "total_contact_hours", "avg_resource_views", "report_submission_rate"]] = engagement_summary[
        ["avg_participation_rate", "total_contact_hours", "avg_resource_views", "report_submission_rate"]
    ].round(3)
    save_csv(engagement_summary.sort_values("avg_participation_rate", ascending=False), OUTPUT_DIR / "participant_engagement_summary.csv")

    coverage_gaps = coverage.sort_values("espatial_priority_score", ascending=False)
    save_csv(coverage_gaps, OUTPUT_DIR / "geographic_coverage_gaps.csv")

    workflow_summary = (
        workflow.groupby(["deliverable_type"], as_index=False)
        .agg(
            items=("workflow_item_id", "count"),
            median_cycle_time_days=("cycle_time_days", "median"),
            on_time_rate=("on_time", "mean"),
            rework_rate=("rework_required", "mean"),
            documentation_update_rate=("documentation_updated", "mean"),
        )
        .sort_values("median_cycle_time_days", ascending=False)
    )
    workflow_summary[["on_time_rate", "rework_rate", "documentation_update_rate"]] = workflow_summary[
        ["on_time_rate", "rework_rate", "documentation_update_rate"]
    ].round(3)
    save_csv(workflow_summary, OUTPUT_DIR / "workflow_reporting_summary.csv")

    total_responses = len(surveys)
    usable_responses = int(surveys["usable_for_analysis"].sum())
    usable_rate = usable_responses / total_responses
    avg_gain = surveys["learning_gain"].mean()
    goal_rate = surveys["outcome_goal_met"].mean()
    below_target = program_summary[program_summary["target_gap_points"] < 0]
    top_gap_program = below_target.iloc[0] if len(below_target) else program_summary.iloc[0]
    top_coverage_state = coverage_gaps.iloc[0]
    workflow_on_time = workflow["on_time"].mean()
    workflow_rework = workflow["rework_required"].mean()
    median_cycle = workflow["cycle_time_days"].median()

    readiness = []
    for _, row in program_summary.iterrows():
        program_id = row["program_id"]
        eng = engagement_summary[engagement_summary["program_id"] == program_id].iloc[0]
        readiness.append(
            {
                "program_name": row["program_name"],
                "Outcome attainment": max(0, min(100, row["outcome_goal_rate"] / row["target_goal_rate"] * 100)),
                "Data completeness": row["usable_response_rate"] * 100,
                "Engagement": eng["avg_participation_rate"] * 100,
                "Reporting readiness": eng["report_submission_rate"] * 100,
            }
        )
    readiness_frame = pd.DataFrame(readiness)
    save_csv(readiness_frame.round(2), OUTPUT_DIR / "evaluation_readiness_scorecard.csv")

    metrics = {
        "total_responses": total_responses,
        "usable_responses": usable_responses,
        "usable_rate": usable_rate,
        "avg_gain": avg_gain,
        "goal_rate": goal_rate,
        "below_target_programs": int(len(below_target)),
        "top_gap_program": top_gap_program["program_name"],
        "top_gap_points": float(top_gap_program["target_gap_points"]),
        "top_coverage_state": top_coverage_state["state"],
        "top_coverage_score": float(top_coverage_state["espatial_priority_score"]),
        "workflow_on_time": workflow_on_time,
        "workflow_rework": workflow_rework,
        "median_cycle": median_cycle,
        "program_count": len(catalog),
        "chapter_count": len(chapters),
        "state_count": len(coverage),
    }
    write_executive_findings(metrics, program_summary, coverage_gaps, workflow_summary)
    make_images(program_summary, coverage_gaps, readiness_frame)
    return metrics


def write_executive_findings(metrics: dict, program_summary: pd.DataFrame, coverage_gaps: pd.DataFrame, workflow_summary: pd.DataFrame) -> None:
    low_programs = ", ".join(program_summary.head(3)["program_name"].tolist())
    top_states = ", ".join(coverage_gaps.head(5)["state"].tolist())
    slow_workflow = workflow_summary.iloc[0]["deliverable_type"]
    content = f"""# Executive Findings

## Bottom Line

This synthetic assessment pack models how a national education nonprofit could combine survey, engagement, geographic, literature, and workflow data into a repeatable evaluation cycle. Across {metrics["total_responses"]:,} survey rows, {metrics["usable_responses"]:,} were usable for outcome analysis ({metrics["usable_rate"]:.1%}), with an average learning gain of {metrics["avg_gain"]:.1f} points.

## Findings

1. Outcome attainment is uneven by program. The lowest three programs by target gap are {low_programs}, which suggests the first action should be a program-specific item review rather than a generic participation campaign.
2. Geographic evidence is good enough for triage, but not for final equity claims. The highest ESpatial-style priority states are {top_states}, driven by usable response coverage, chapter coverage, and rural chapter share.
3. Reporting workflow has a visible operating lever. Median cycle time is {metrics["median_cycle"]:.0f} days, on-time delivery is {metrics["workflow_on_time"]:.1%}, and rework appears in {metrics["workflow_rework"]:.1%} of deliverables. Template reuse and documentation updates should be tracked as evaluation operations metrics.

## Recommendations

1. Run an item-level review for the lowest-attainment programs before the next survey launch. The review should compare pre/post item difficulty, missingness, and qualitative themes by chapter rurality.
2. Use the coverage gap table as the next outreach list for state advisors. The immediate target is not equal representation everywhere; it is enough usable responses in priority states to make program comparisons defensible.
3. Create a standing evaluation packet template for program directors: one outcome table, one coverage exception table, one literature-backed interpretation note, and one decision request.
4. Keep a workflow log beside the analysis outputs. A program evaluation function is only scalable if reporting cycle time, rework, and documentation updates improve alongside the program metrics.

## Follow-Up Measurement

The next cycle should measure whether targeted outreach lifts usable response coverage by at least 10 percentage points in priority states, whether low-attainment programs close half of their target gap, and whether reporting rework falls below 15%.
"""
    (ROOT / "analysis" / "executive_findings.md").write_text(content, encoding="utf-8")


def make_images(program_summary: pd.DataFrame, coverage_gaps: pd.DataFrame, readiness_frame: pd.DataFrame) -> None:
    plt.style.use("seaborn-v0_8-whitegrid")

    fig, ax = plt.subplots(figsize=(11.5, 6.8))
    ordered = program_summary.sort_values("outcome_goal_rate")
    colors = ["#b44b3f" if gap < 0 else "#3f7f66" for gap in ordered["target_gap_points"]]
    ax.barh(ordered["program_name"], ordered["outcome_goal_rate"] * 100, color=colors)
    ax.scatter(ordered["target_goal_rate"] * 100, ordered["program_name"], color="#1f2d3d", marker="D", s=45, label="Target")
    ax.set_title("Program Outcome Attainment vs. Evaluation Targets", fontsize=15, weight="bold")
    ax.set_xlabel("Participants meeting outcome goal (%)")
    ax.set_xlim(0, 100)
    ax.legend(loc="lower right")
    for idx, value in enumerate(ordered["outcome_goal_rate"] * 100):
        ax.text(value + 1, idx, f"{value:.1f}%", va="center", fontsize=9)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / "outcome_attainment_by_program.png", dpi=180)
    plt.close(fig)

    top = coverage_gaps.head(15).sort_values("espatial_priority_score")
    fig, ax = plt.subplots(figsize=(10.8, 6.6))
    ax.barh(top["state"], top["espatial_priority_score"], color="#486f9f")
    ax.set_title("ESpatial-Style Coverage Gap Priority", fontsize=15, weight="bold")
    ax.set_xlabel("Priority score (response gap + rural share + chapter coverage)")
    ax.set_xlim(0, 100)
    for idx, row in enumerate(top.itertuples(index=False)):
        ax.text(row.espatial_priority_score + 1, idx, f"{row.espatial_priority_score:.1f}", va="center", fontsize=9)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / "geographic_coverage_gap_priority.png", dpi=180)
    plt.close(fig)

    heat = readiness_frame.set_index("program_name")
    fig, ax = plt.subplots(figsize=(11.8, 6.4))
    im = ax.imshow(heat.values, cmap="RdYlGn", vmin=45, vmax=105, aspect="auto")
    ax.set_xticks(range(len(heat.columns)), heat.columns, rotation=25, ha="right")
    ax.set_yticks(range(len(heat.index)), heat.index)
    ax.set_title("Evaluation Readiness Scorecard", fontsize=15, weight="bold")
    for i in range(heat.shape[0]):
        for j in range(heat.shape[1]):
            ax.text(j, i, f"{heat.values[i, j]:.0f}", ha="center", va="center", color="#111111", fontsize=8)
    cbar = fig.colorbar(im, ax=ax)
    cbar.set_label("Readiness score")
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / "evaluation_readiness_heatmap.png", dpi=180)
    plt.close(fig)


def write_readme_metrics(metrics: dict) -> None:
    lines = [
        "# Generated Analysis Metrics",
        "",
        f"- Total survey responses: {metrics['total_responses']:,}",
        f"- Usable survey responses: {metrics['usable_responses']:,}",
        f"- Usable response rate: {metrics['usable_rate']:.1%}",
        f"- Average learning gain: {metrics['avg_gain']:.1f} points",
        f"- Overall outcome goal rate: {metrics['goal_rate']:.1%}",
        f"- Programs below target: {metrics['below_target_programs']}",
        f"- Highest coverage priority state: {metrics['top_coverage_state']} ({metrics['top_coverage_score']:.1f})",
        f"- Workflow median cycle time: {metrics['median_cycle']:.0f} days",
        f"- Workflow on-time rate: {metrics['workflow_on_time']:.1%}",
        f"- Workflow rework rate: {metrics['workflow_rework']:.1%}",
    ]
    (OUTPUT_DIR / "generated_metrics.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    ensure_dirs()
    catalog = generate_program_catalog()
    chapters = generate_chapters()
    engagement = generate_engagement(chapters)
    surveys = generate_survey_responses(chapters)
    coverage = generate_state_coverage(chapters, surveys)
    workflow = generate_workflow_log()
    literature = generate_literature_map()

    save_csv(catalog, DATA_DIR / "program_catalog.csv")
    save_csv(chapters, DATA_DIR / "chapter_roster.csv")
    save_csv(engagement, DATA_DIR / "chapter_engagement_monthly.csv")
    save_csv(surveys, DATA_DIR / "participant_survey_responses.csv")
    save_csv(coverage, DATA_DIR / "state_coverage_targets.csv")
    save_csv(workflow, DATA_DIR / "reporting_workflow_log.csv")
    save_csv(literature, DATA_DIR / "literature_evidence_map.csv")

    metrics = analyze(catalog, chapters, engagement, surveys, coverage, workflow)
    write_readme_metrics(metrics)
    print(
        textwrap.dedent(
            f"""
            Generated FFA program evaluation pack
            - survey rows: {metrics['total_responses']:,}
            - usable responses: {metrics['usable_responses']:,}
            - chapters: {metrics['chapter_count']:,}
            - states/territories: {metrics['state_count']:,}
            - images: {IMAGE_DIR}
            """
        ).strip()
    )


if __name__ == "__main__":
    main()
