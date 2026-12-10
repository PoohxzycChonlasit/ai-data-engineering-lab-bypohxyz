SELECT branch,SUM(borrowed_days) total_days FROM loans GROUP BY branch ____ SUM(borrowed_days)>=5 ORDER BY branch;
