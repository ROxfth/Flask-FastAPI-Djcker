SELECT customer.full_name, order_no
FROM "order"
INNER JOIN customer ON customer.customer_id = "order".customer_id
WHERE "order".manager_id IS NULL;