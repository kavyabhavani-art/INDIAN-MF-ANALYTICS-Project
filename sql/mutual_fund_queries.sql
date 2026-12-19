-- 1. Display all records
SELECT * FROM HDFC_Top_100;

-- 2. Count total records
SELECT COUNT(*) FROM HDFC_Top_100;

-- 3. Find highest NAV
SELECT MAX(nav) FROM HDFC_Top_100;

-- 4. Find lowest NAV
SELECT MIN(nav) FROM HDFC_Top_100;

-- 5. Calculate average NAV
SELECT AVG(nav) FROM HDFC_Top_100;

-- 6. Find latest NAV
SELECT date, nav
FROM HDFC_Top_100
ORDER BY date DESC
LIMIT 1;

-- 7. Find earliest NAV
SELECT date, nav
FROM HDFC_Top_100
ORDER BY date ASC
LIMIT 1;

-- 8. Calculate monthly average NAV
SELECT substr(date, 1, 7) AS month,
       AVG(nav) AS average_nav
FROM HDFC_Top_100
GROUP BY substr(date, 1, 7)
ORDER BY month;

-- 9. Find duplicate dates
SELECT date, COUNT(*)
FROM HDFC_Top_100
GROUP BY date
HAVING COUNT(*) > 1;

-- 10. Find NAV values above average
SELECT date, nav
FROM HDFC_Top_100
WHERE nav > (
    SELECT AVG(nav)
    FROM HDFC_Top_100
);