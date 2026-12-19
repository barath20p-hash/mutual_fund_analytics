-- Total schemes count
SELECT COUNT(*) AS total_schemes FROM nav_clean;

-- Average, min, max NAV
SELECT ROUND(AVG(nav), 2) AS avg_nav, MIN(nav) AS min_nav, MAX(nav) AS max_nav FROM nav_clean;

-- Top 10 schemes by NAV
SELECT scheme_code, scheme_name, nav FROM nav_clean ORDER BY nav DESC LIMIT 10;
