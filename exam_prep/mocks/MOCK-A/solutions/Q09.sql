SELECT visitor_id,COALESCE(district,'unknown') AS district FROM visitors ORDER BY visitor_id;
