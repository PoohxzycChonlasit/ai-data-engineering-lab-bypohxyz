SELECT l.loan_id FROM loans l WHERE l.borrowed_days>(SELECT AVG(x.borrowed_days) FROM loans x WHERE x.branch=l.branch) ORDER BY l.loan_id;
