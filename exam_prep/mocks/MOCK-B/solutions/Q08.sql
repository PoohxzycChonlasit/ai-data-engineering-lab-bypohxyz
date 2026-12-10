SELECT branch,SUM(borrowed_days) total_days FROM loans GROUP BY branch HAVING SUM(borrowed_days)>=5 ORDER BY branch;
