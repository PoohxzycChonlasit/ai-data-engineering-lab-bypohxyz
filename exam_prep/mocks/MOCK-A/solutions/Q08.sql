SELECT clinic,AVG(fee) AS avg_fee FROM visits GROUP BY clinic HAVING COUNT(*)>=2 ORDER BY clinic;
