SELECT visit_day,SUM(fee) AS revenue FROM visits WHERE status='done' GROUP BY visit_day ORDER BY visit_day;
