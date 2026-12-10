SELECT v.visitor_id FROM visitors v WHERE NOT EXISTS(SELECT 1 FROM visits x WHERE x.visitor_id=v.visitor_id) ORDER BY v.visitor_id;
