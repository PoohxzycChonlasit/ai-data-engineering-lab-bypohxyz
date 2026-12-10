SELECT member_id FROM loans WHERE status='closed' GROUP BY member_id ____ SELECT member_id FROM loans WHERE status='late' GROUP BY member_id ORDER BY member_id;
