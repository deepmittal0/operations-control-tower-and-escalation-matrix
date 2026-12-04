-- Assign escalation ownership from delay duration.
SELECT order_id,CASE WHEN delay_hours>=24 THEN 'operations lead' WHEN delay_hours>0 THEN 'coordinator' ELSE 'none' END AS owner
FROM observations
ORDER BY delay_hours DESC;
