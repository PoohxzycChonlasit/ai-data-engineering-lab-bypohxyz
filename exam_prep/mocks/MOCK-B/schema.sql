CREATE TABLE members(member_id TEXT PRIMARY KEY,tier TEXT,joined_on TEXT);
CREATE TABLE loans(loan_id INTEGER PRIMARY KEY,member_id TEXT,branch TEXT,loan_day TEXT,borrowed_days INTEGER,status TEXT);
CREATE TABLE books(book_id TEXT PRIMARY KEY,title TEXT,genre TEXT);
CREATE TABLE loan_books(loan_id INTEGER,book_id TEXT,days INTEGER,PRIMARY KEY(loan_id,book_id));
INSERT INTO members VALUES('M1','Gold','2026-01-01'),('M2','Gold','2026-02-01'),('M3','Silver','2026-03-01'),('M4','Basic','2026-04-01');
INSERT INTO loans VALUES(21,'M1','B1','2026-12-01',2,'open'),(22,'M1','B1','2026-12-03',5,'closed'),(23,'M2','B1','2026-12-03',8,'late'),(24,'M3','B2','2026-12-05',3,'closed'),(25,'M3','B2','2026-12-05',3,'closed');
INSERT INTO books VALUES('BK1','North Wind','Fiction'),('BK2','River','History'),('BK3','Moon','Fiction');
INSERT INTO loan_books VALUES(21,'BK1',2),(22,'BK2',5),(23,'BK1',8),(24,'BK3',3);
