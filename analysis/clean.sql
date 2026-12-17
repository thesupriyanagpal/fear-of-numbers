CREATE TABLE students AS
WITH valid AS (
 SELECT * FROM raw WHERE CNT IS NOT NULL AND W_FSTUWT > 0
), checked AS (
 SELECT *, count(*) over(partition by CNT,CNTSTUID) AS copies,
 CASE WHEN ANXMAT >= 1 THEN 'Elevated' WHEN ANXMAT < 1 THEN 'Below threshold' ELSE 'Missing' END AS anxiety_group
 FROM valid
)
SELECT * FROM checked;
COPY (SELECT CNT, anxiety_group, count(*) AS records, sum(W_FSTUWT) AS population,
 rank() over(partition by CNT order by sum(W_FSTUWT) desc) AS size_rank
 FROM students GROUP BY CNT, anxiety_group ORDER BY CNT,size_rank) TO 'audit.csv' (HEADER);
