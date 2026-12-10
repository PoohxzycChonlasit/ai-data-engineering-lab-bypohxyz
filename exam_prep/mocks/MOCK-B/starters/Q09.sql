SELECT loan_id,CASE WHEN status='late' THEN 'late' ____ 'other' END flag FROM loans ORDER BY loan_id;
