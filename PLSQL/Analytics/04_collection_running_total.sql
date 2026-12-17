-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

-- Business question: How does collection volume accumulate over time,
-- and is the program growing consistently enough for additional transport capacity?
SELECT collection_day,
       daily_collections,
       SUM(daily_collections) OVER (
           ORDER BY collection_day
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_collection_total
FROM (
    SELECT TRUNC(collection_date) AS collection_day,
           COUNT(*) AS daily_collections
    FROM collections
    GROUP BY TRUNC(collection_date)
)
ORDER BY collection_day;
