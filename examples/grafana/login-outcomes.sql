SELECT
    CAST(day_utc AS DATETIME) AS time,
    outcome AS metric,
    attempt_count AS value
FROM daily_login_outcomes
WHERE $__timeFilter(CAST(day_utc AS DATETIME))
ORDER BY time, metric;
