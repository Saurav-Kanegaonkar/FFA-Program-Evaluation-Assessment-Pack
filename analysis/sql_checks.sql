-- SQLite-compatible validation checks for the generated evaluation pack.

-- 1. Survey response completeness by program.
SELECT
  program_id,
  COUNT(*) AS response_rows,
  SUM(CASE WHEN usable_for_analysis = 'True' THEN 1 ELSE 0 END) AS usable_rows,
  ROUND(1.0 * SUM(CASE WHEN usable_for_analysis = 'True' THEN 1 ELSE 0 END) / COUNT(*), 3) AS usable_response_rate
FROM participant_survey_responses
GROUP BY program_id
ORDER BY usable_response_rate ASC;

-- 2. Duplicate response identifier check.
SELECT
  response_id,
  COUNT(*) AS row_count
FROM participant_survey_responses
GROUP BY response_id
HAVING COUNT(*) > 1;

-- 3. Coverage target gaps for ESpatial-style triage.
SELECT
  state,
  region,
  target_usable_responses,
  usable_responses,
  response_coverage_rate,
  espatial_priority_score
FROM state_coverage_targets
ORDER BY espatial_priority_score DESC
LIMIT 15;

-- 4. Reporting workflow bottlenecks.
SELECT
  deliverable_type,
  COUNT(*) AS items,
  AVG(cycle_time_days) AS avg_cycle_time_days,
  AVG(CASE WHEN on_time = 'True' THEN 1.0 ELSE 0.0 END) AS on_time_rate,
  AVG(CASE WHEN rework_required = 'True' THEN 1.0 ELSE 0.0 END) AS rework_rate
FROM reporting_workflow_log
GROUP BY deliverable_type
ORDER BY avg_cycle_time_days DESC;
