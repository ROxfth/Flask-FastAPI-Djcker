SELECT customer.full_name, manager.full_name, purchase_amount, date
FROM "order"
INNER JOIN customer ON customer.customer_id = "order".customer_id
INNER JOIN manager ON manager.manager_id = "order".manager_id;