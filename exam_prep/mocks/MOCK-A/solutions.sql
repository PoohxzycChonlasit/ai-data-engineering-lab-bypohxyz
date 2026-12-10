-- Q01
SELECT l.visit_id,l.units*s.price AS line_total FROM visit_lines l JOIN services s ON s.service_id=l.service_id ORDER BY l.visit_id,l.service_id;
-- Q02
SELECT DISTINCT visitor_id FROM visits ORDER BY visitor_id;
-- Q03
SELECT visit_id FROM visits WHERE status='done' AND fee>=100 ORDER BY visit_id;
-- Q04
SELECT visit_id FROM visits WHERE status IN ('done','cancelled') ORDER BY visit_id;
-- Q05
SELECT visit_id FROM visits WHERE visit_day BETWEEN '2026-12-01' AND '2026-12-03' ORDER BY visit_id;
-- Q06
SELECT visit_id FROM visits WHERE clinic LIKE 'C%' ORDER BY visit_id;
-- Q07
SELECT v.visitor_id,COUNT(x.visit_id) AS visit_count FROM visitors v LEFT JOIN visits x ON x.visitor_id=v.visitor_id GROUP BY v.visitor_id ORDER BY v.visitor_id;
-- Q08
SELECT clinic,AVG(fee) AS avg_fee FROM visits GROUP BY clinic HAVING COUNT(*)>=2 ORDER BY clinic;
-- Q09
SELECT visitor_id,COALESCE(district,'unknown') AS district FROM visitors ORDER BY visitor_id;
-- Q10
SELECT visit_id,CASE WHEN fee>=150 THEN 'high' ELSE 'regular' END AS fee_band FROM visits ORDER BY visit_id;
-- Q11
SELECT visit_id FROM visits WHERE fee>(SELECT AVG(fee) FROM visits) ORDER BY visit_id;
-- Q12
SELECT v.visitor_id FROM visitors v WHERE NOT EXISTS(SELECT 1 FROM visits x WHERE x.visitor_id=v.visitor_id) ORDER BY v.visitor_id;
-- Q13
WITH ranked AS (SELECT visitor_id,visit_id,ROW_NUMBER() OVER(PARTITION BY visitor_id ORDER BY visit_day DESC,visit_id DESC) rn FROM visits) SELECT visitor_id,visit_id FROM ranked WHERE rn=1 ORDER BY visitor_id;
-- Q14
SELECT visit_id,SUM(fee) OVER(PARTITION BY clinic ORDER BY visit_day,visit_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_fee FROM visits ORDER BY clinic,visit_day,visit_id;
-- Q15
SELECT s.service_id,COALESCE(SUM(l.units),0) AS units FROM services s LEFT JOIN visit_lines l ON l.service_id=s.service_id GROUP BY s.service_id ORDER BY s.service_id;
-- Q16
SELECT visit_day,SUM(fee) AS revenue FROM visits WHERE status='done' GROUP BY visit_day ORDER BY visit_day;
