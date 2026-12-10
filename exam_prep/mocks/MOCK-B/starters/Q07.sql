SELECT m.member_id,COUNT(l.loan_id) n FROM members m ____ loans l ON l.member_id=m.member_id GROUP BY m.member_id ORDER BY 1;
