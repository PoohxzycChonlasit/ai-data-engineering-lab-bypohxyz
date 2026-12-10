SELECT visit_id,SUM(fee) OVER(PARTITION BY clinic ORDER BY visit_day,visit_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_fee FROM visits ORDER BY clinic,visit_day,visit_id;
