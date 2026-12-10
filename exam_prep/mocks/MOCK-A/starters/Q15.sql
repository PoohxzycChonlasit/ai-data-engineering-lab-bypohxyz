SELECT s.service_id,COALESCE(SUM(l.units),0) units FROM services s ____ visit_lines l ON l.service_id=s.service_id GROUP BY s.service_id ORDER BY s.service_id;
