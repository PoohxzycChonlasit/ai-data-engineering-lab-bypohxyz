-- Run only in an owner-approved empty training schema, never production.
-- Select the training schema manually before running. No DROP or DELETE.
CREATE TABLE lab_customers (customer VARCHAR(8) PRIMARY KEY, region VARCHAR(40) NOT NULL);
CREATE TABLE lab_sales (line_id INT PRIMARY KEY, invoice VARCHAR(8) NOT NULL, customer VARCHAR(8) NOT NULL, day DATE NOT NULL, quantity INT NOT NULL, price INT NOT NULL, FOREIGN KEY (customer) REFERENCES lab_customers(customer));
INSERT INTO lab_customers VALUES ('A','Bangkok'),('B','Chiang Mai'),('C','Bangkok'),('D','Nonthaburi');
INSERT INTO lab_sales VALUES (1,'I1','A','2026-12-01',2,50),(2,'I1','A','2026-12-01',1,30),(3,'I2','B','2026-12-02',3,25),(4,'I3','A','2026-12-04',1,50),(5,'I4','C','2026-12-04',4,50),(6,'I5','B','2026-12-05',2,30);
