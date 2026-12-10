SELECT v.visitor_id FROM visitors v WHERE NOT EXISTS(SELECT 1 FROM visits x WHERE x.visitor_id=____) ORDER BY v.visitor_id;
