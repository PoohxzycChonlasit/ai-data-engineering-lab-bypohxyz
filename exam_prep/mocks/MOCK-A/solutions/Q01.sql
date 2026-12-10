SELECT l.visit_id,l.units*s.price AS line_total FROM visit_lines l JOIN services s ON s.service_id=l.service_id ORDER BY l.visit_id,l.service_id;
