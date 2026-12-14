SHOW DATABASES;
SHOW DATABASES;
USE website_monitor;
SHOW TABLES;

DESCRIBE website_checks;

SELECT * FROM website_checks;

USE website_monitor;

SELECT * FROM website_checks;

SELECT COUNT(*) AS total_checks
FROM website_checks;

SELECT website_status, COUNT(*) AS total
FROM website_checks
GROUP BY website_status;

SELECT website, ROUND(AVG(response_time), 2) AS avg_response_time
FROM website_checks
GROUP BY website;

SELECT
    website,
    COUNT(*) AS total_checks,
    SUM(CASE WHEN website_status = 'UP' THEN 1 ELSE 0 END) AS successful_checks,
    ROUND(
        SUM(CASE WHEN website_status = 'UP' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS uptime_percentage
FROM website_checks
GROUP BY website;