SELECT loan_id,SUM(borrowed_days) OVER(PARTITION BY branch ORDER BY loan_day,loan_id ROWS BETWEEN ____ AND CURRENT ROW) total FROM loans ORDER BY branch,loan_day,loan_id;
