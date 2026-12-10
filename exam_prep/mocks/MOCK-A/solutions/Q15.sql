SELECT s.service_id,COALESCE(SUM(l.units),0) AS units FROM services s LEFT JOIN visit_lines l ON l.service_id=s.service_id GROUP BY s.service_id ORDER BY s.service_id;
