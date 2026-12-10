PRAGMA foreign_keys=ON;
CREATE TABLE visitors(visitor_id TEXT PRIMARY KEY,district TEXT,joined_on TEXT);
CREATE TABLE visits(visit_id INTEGER PRIMARY KEY,visitor_id TEXT,clinic TEXT,visit_day TEXT,fee REAL,status TEXT,FOREIGN KEY(visitor_id) REFERENCES visitors(visitor_id));
CREATE TABLE services(service_id TEXT PRIMARY KEY,service_name TEXT,price REAL);
CREATE TABLE visit_lines(visit_id INTEGER,service_id TEXT,units INTEGER,PRIMARY KEY(visit_id,service_id));
INSERT INTO visitors VALUES('V1','North','2026-01-01'),('V2','North','2026-02-01'),('V3','South','2026-03-01'),('V4',NULL,'2026-04-01');
INSERT INTO visits VALUES(11,'V1','C1','2026-12-01',80,'done'),(12,'V1','C1','2026-12-03',120,'done'),(13,'V2','C1','2026-12-03',50,'cancelled'),(14,'V3','C2','2026-12-04',200,'done'),(15,'V3','C2','2026-12-04',200,'done');
INSERT INTO services VALUES('S1','X-ray',100),('S2','Check',40),('S3','Lab',60);
INSERT INTO visit_lines VALUES(11,'S2',1),(12,'S3',2),(13,'S2',1),(14,'S1',2),(15,'S3',1);
