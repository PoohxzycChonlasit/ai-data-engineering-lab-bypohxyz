SELECT member_id FROM loans WHERE status='closed' GROUP BY member_id EXCEPT SELECT member_id FROM loans WHERE status='late' GROUP BY member_id ORDER BY member_id;
