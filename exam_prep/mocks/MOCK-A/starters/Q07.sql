SELECT v.visitor_id,COUNT(x.visit_id) visit_count FROM visitors v ____ visits x ON x.visitor_id=v.visitor_id GROUP BY v.visitor_id ORDER BY v.visitor_id;
