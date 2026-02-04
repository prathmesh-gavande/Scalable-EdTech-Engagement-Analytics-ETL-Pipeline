USE edtech_gold;

SELECT
    CASE
        WHEN COUNT(*) > 0 THEN 'PASS'
        ELSE 'FAIL'
    END AS validation_status
FROM daily_engagement_metrics;

/*
+--------------------+
| validation_status  |
+--------------------+
| PASS               |
+--------------------+
*/