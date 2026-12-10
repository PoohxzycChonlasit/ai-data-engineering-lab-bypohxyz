SELECT b.genre,COALESCE(SUM(lb.days),0) total_days FROM books b LEFT JOIN loan_books lb ON lb.book_id=b.book_id GROUP BY b.genre ORDER BY b.genre;
