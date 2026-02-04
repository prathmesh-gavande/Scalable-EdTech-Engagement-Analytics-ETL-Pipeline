USE edtech_gold;

SELECT
    code_module,
    SUM(total_clicks) AS total_clicks
FROM daily_engagement_metrics
GROUP BY code_module
ORDER BY total_clicks DESC;

/*
+--------------+---------------+
| code_module  | total_clicks  |
+--------------+---------------+
| FFF          | 16787240      |
| DDD          | 5045477       |
| BBB          | 4977706       |
| CCC          | 4459247       |
| EEE          | 3783261       |
| GGG          | 1271038       |
| AAA          | 1133183       |
+--------------+---------------+
*/