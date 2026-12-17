-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

-- Business question: How does each item's weight compare with the previous
-- and next item within its collection when audits inspect unusual weights?
SELECT collection_id,
       item_id,
       weight,
       LAG(weight) OVER (PARTITION BY collection_id ORDER BY item_id) AS previous_item_weight,
       LEAD(weight) OVER (PARTITION BY collection_id ORDER BY item_id) AS next_item_weight
FROM e_waste_items
ORDER BY collection_id, item_id;
