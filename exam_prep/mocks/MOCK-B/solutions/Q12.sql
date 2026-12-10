SELECT m.member_id FROM members m WHERE NOT EXISTS(SELECT 1 FROM loans l WHERE l.member_id=m.member_id) ORDER BY m.member_id;
