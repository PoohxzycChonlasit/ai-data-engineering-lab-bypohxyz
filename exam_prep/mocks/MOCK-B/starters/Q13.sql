WITH r AS (SELECT member_id,loan_id,ROW_NUMBER() OVER(PARTITION BY member_id ORDER BY loan_day DESC,loan_id DESC) rn FROM loans) SELECT member_id,loan_id FROM r WHERE rn=____ ORDER BY member_id;
