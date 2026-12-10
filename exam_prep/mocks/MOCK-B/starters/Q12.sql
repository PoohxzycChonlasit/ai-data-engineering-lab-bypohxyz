SELECT m.member_id FROM members m WHERE NOT EXISTS(SELECT 1 FROM loans l WHERE l.member_id=____) ORDER BY 1;
