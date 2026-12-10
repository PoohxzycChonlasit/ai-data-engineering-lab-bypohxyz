SELECT loan_id,date(loan_day,'+'||borrowed_days||' days') AS due_day FROM loans ORDER BY loan_id;
