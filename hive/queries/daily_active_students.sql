USE edtech_gold;

SELECT
    activity_date,
    SUM(daily_active_students) AS total_active_students
FROM daily_engagement_metrics
GROUP BY activity_date
ORDER BY activity_date;

/*
+----------------+------------------------+
| activity_date  | total_active_students  |
+----------------+------------------------+
| NULL           | 1700367                |
+----------------+------------------------+
*/