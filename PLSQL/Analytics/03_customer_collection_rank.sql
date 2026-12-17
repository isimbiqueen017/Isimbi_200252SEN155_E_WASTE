-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

-- Business question: Which customers generate the most collections,
-- so operations can plan scheduled pickups and customer support?
SELECT customer_id,
       collection_count,
       RANK() OVER (ORDER BY collection_count DESC) AS customer_rank
FROM (
    SELECT customer_id, COUNT(*) AS collection_count
    FROM collections
    GROUP BY customer_id
)
ORDER BY customer_rank;
