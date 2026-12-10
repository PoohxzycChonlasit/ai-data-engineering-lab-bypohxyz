SELECT visit_id,CASE WHEN fee>=150 THEN 'high' ____ 'regular' END FROM visits ORDER BY visit_id;
