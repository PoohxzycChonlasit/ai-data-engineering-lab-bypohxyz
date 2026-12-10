SELECT loan_id,CASE WHEN status='late' THEN 'late' ELSE 'other' END flag FROM loans ORDER BY loan_id;
