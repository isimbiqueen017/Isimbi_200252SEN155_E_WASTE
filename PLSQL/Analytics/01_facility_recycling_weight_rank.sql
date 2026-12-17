-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

-- Business question: Which recycling facilities recover the most weight,
-- and how do they rank for operational prioritization?
SELECT facility_id,
       total_recovered_weight,
       RANK() OVER (ORDER BY total_recovered_weight DESC) AS recovery_rank,
       DENSE_RANK() OVER (ORDER BY total_recovered_weight DESC) AS dense_recovery_rank
FROM (
    SELECT facility_id, SUM(recovered_weight) AS total_recovered_weight
    FROM recycling_records
    GROUP BY facility_id
)
ORDER BY recovery_rank;
