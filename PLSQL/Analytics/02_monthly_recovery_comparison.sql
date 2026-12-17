-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

-- Business question: Did recovered weight increase or decrease compared with
-- the previous month, and which month needs a management investigation?
SELECT month_start,
       monthly_weight,
       LAG(monthly_weight) OVER (ORDER BY month_start) AS previous_month_weight,
       monthly_weight - LAG(monthly_weight) OVER (ORDER BY month_start) AS month_change
FROM (
    SELECT TRUNC(processed_date, 'MM') AS month_start,
           SUM(recovered_weight) AS monthly_weight
    FROM recycling_records
    GROUP BY TRUNC(processed_date, 'MM')
)
ORDER BY month_start;
