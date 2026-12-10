SELECT l.loan_id,COALESCE(COUNT(b.book_id),0) book_count FROM loans l LEFT JOIN loan_books b ON b.loan_id=l.loan_id GROUP BY l.loan_id ORDER BY l.loan_id;
