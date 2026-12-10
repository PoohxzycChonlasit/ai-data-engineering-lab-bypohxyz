SELECT visit_id,CASE WHEN fee>=150 THEN 'high' ELSE 'regular' END AS fee_band FROM visits ORDER BY visit_id;
