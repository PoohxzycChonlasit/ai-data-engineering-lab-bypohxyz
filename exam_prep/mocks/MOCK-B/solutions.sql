-- Q01 SQLite date arithmetic
SELECT loan_id,date(loan_day,'+'||borrowed_days||' days') AS due_day FROM loans ORDER BY loan_id;
-- Q02
SELECT DISTINCT genre FROM books ORDER BY genre;
-- Q03
SELECT loan_id FROM loans WHERE status='late' AND borrowed_days>0 ORDER BY loan_id;
-- Q04
SELECT member_id FROM members WHERE tier IN ('Gold','Silver') ORDER BY member_id;
-- Q05
SELECT loan_id FROM loans WHERE loan_day BETWEEN '2026-12-01' AND '2026-12-03' ORDER BY loan_id;
-- Q06
SELECT book_id FROM books WHERE title LIKE '%River%' ORDER BY book_id;
-- Q07
SELECT m.member_id,COUNT(l.loan_id) n FROM members m LEFT JOIN loans l ON l.member_id=m.member_id GROUP BY m.member_id ORDER BY m.member_id;
-- Q08
SELECT branch,SUM(borrowed_days) total_days FROM loans GROUP BY branch HAVING SUM(borrowed_days)>=5 ORDER BY branch;
-- Q09
SELECT loan_id,CASE WHEN status='late' THEN 'late' ELSE 'other' END flag FROM loans ORDER BY loan_id;
-- Q10
SELECT l.loan_id,COALESCE(COUNT(b.book_id),0) book_count FROM loans l LEFT JOIN loan_books b ON b.loan_id=l.loan_id GROUP BY l.loan_id ORDER BY l.loan_id;
-- Q11
SELECT l.loan_id FROM loans l WHERE l.borrowed_days>(SELECT AVG(x.borrowed_days) FROM loans x WHERE x.branch=l.branch) ORDER BY l.loan_id;
-- Q12
SELECT m.member_id FROM members m WHERE NOT EXISTS(SELECT 1 FROM loans l WHERE l.member_id=m.member_id) ORDER BY m.member_id;
-- Q13
WITH r AS (SELECT member_id,loan_id,ROW_NUMBER() OVER(PARTITION BY member_id ORDER BY loan_day DESC,loan_id DESC) rn FROM loans) SELECT member_id,loan_id FROM r WHERE rn=1 ORDER BY member_id;
-- Q14
SELECT loan_id,SUM(borrowed_days) OVER(PARTITION BY branch ORDER BY loan_day,loan_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) total FROM loans ORDER BY branch,loan_day,loan_id;
-- Q15
SELECT b.genre,COALESCE(SUM(lb.days),0) total_days FROM books b LEFT JOIN loan_books lb ON lb.book_id=b.book_id GROUP BY b.genre ORDER BY b.genre;
-- Q16
SELECT member_id FROM loans WHERE status='closed' GROUP BY member_id EXCEPT SELECT member_id FROM loans WHERE status='late' GROUP BY member_id ORDER BY member_id;
