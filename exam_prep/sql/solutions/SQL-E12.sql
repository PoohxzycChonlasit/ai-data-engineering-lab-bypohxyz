SELECT region,COUNT(*) n FROM customers GROUP BY region HAVING COUNT(*)>=2 ORDER BY region
