SELECT order_no, manager.full_name, customer.full_name
FROM "order"
INNER JOIN customer ON customer.customer_id = "order".customer_id
INNER JOIN manager ON manager.manager_id = "order".manager_id
WHERE manager.city != customer.city;