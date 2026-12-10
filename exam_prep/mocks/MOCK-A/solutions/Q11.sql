SELECT visit_id FROM visits WHERE fee>(SELECT AVG(fee) FROM visits) ORDER BY visit_id;
