SELECT m.member_id,COUNT(l.loan_id) n FROM members m LEFT JOIN loans l ON l.member_id=m.member_id GROUP BY m.member_id ORDER BY m.member_id;
