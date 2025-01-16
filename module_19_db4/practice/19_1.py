# из урока 19.1
agf = """
SELECT DISTINCT city, full_name
FROM customer;

SELECT count(*)
FROM orders;

SELECT round(avg(purchase_amount)) AS awg_sum
FROM orders;

SELECT max(purchase_amount) AS total_amount
FROM orders;

SELECT min(purchase_amount) AS max_purchase,
        m.full_name
FROM orders o
INNER JOIN manager m ON m.manager_id = o.customer_id;

SELECT group_concat(full_name) FROM manager;
"""

#  дз 19.1
rrr = """
SELECT avg(grade) AS awg_grade
FROM assignments_grades;

SELECT max(grade) AS max_grade
FROM assignments_grades;

SELECT min(grade) AS max_grade
FROM assignments_grades;

SELECT count(*)
FROM students;

SELECT count(*)
FROM teachers;
"""

# из урока 19.2

# группировка покупок по менеджерам и суммы их продаж
qrt = """
SELECT sum(purchase_amount),
       manager_id
FROM orders
GROUP BY manager_id;
"""

# группировка покупок по менеджерам и суммы их продаж с именами менеджеров
asdc = """
SELECT sum(purchase_amount),
       full_name
FROM orders
LEFT OUTER JOIN manager m ON m.manager_id = orders.manager_id
GROUP BY orders.manager_id;
"""

# группировка покупок по менеджерам и средняя сумма их продаж с именами менеджеров несколько вариантов
afg = """
SELECT avg(purchase_amount),
       full_name
FROM orders
LEFT OUTER JOIN manager m ON m.manager_id = orders.manager_id
GROUP BY orders.manager_id;

SELECT purchase_amount,
       manager_id
FROM orders
GROUP BY manager_id, purchase_amount;
"""

# сколько тратят покупатели в разных городах, средняя по сумме продаж для каждого города
zxfer = """
SELECT city,
       avg(purchase_amount)
FROM customer
INNER JOIN orders o ON customer.customer_id = o.customer_id
GROUP BY city;
"""

# сколько тратят покупатели в разных городах, средняя по сумме продаж для каждого города и сортировка по убыванию
zxfesdr = """
SELECT city,
       avg(purchase_amount) avg_purchase
FROM customer
INNER JOIN orders o ON customer.customer_id = o.customer_id
GROUP BY city
ORDER BY avg_purchase DESC;
"""
# все продавцы имевшие более 500 продаж
akiu = """
SELECT full_name,
       count(purchase_amount) AS cnt_purchases
FROM orders
INNER JOIN manager m ON m.manager_id = orders.manager_id
GROUP BY full_name
HAVING cnt_purchases > 500;
"""
# количество продаж "Пет%" всех фамилий начинающихся с пет
dthjftj = """
SELECT full_name,
       count(purchase_amount) AS cnt_purchases
FROM orders
INNER JOIN manager m ON m.manager_id = orders.manager_id
GROUP BY full_name
HAVING full_name LIKE 'А%';
"""

# практика 19.2
# Проанализируйте, у какого класса максимальная средняя оценка.
fghfgh = """
SELECT
  group_id,
  AVG(grade) AS average_grade
FROM assignments_grades
JOIN students
  ON assignments_grades.student_id = students.student_id
GROUP BY
  group_id
ORDER BY
  average_grade DESC
LIMIT 1;
"""
# Проанализируйте, сколько учеников учится в каждом классе.
kjh = """
SELECT
  group_id,
  COUNT(student_id) AS student_count
FROM students
GROUP BY
  group_id;
"""

# из урока 19.3
# Все продажи менеджера "Семенов%" вложенным скалярным запросом или с помощью JOIN
uhkff = """
SELECT count(order_no)
FROM orders
WHERE manager_id =
      (SELECT manager_id
       FROM manager
       WHERE full_name LIKE "Семенов%");
       
SELECT count(order_no)
FROM orders
JOIN manager m ON m.manager_id = orders.manager_id
WHERE m.full_name LIKE 'Семенов%';
"""

# имена всех продавцов кто не живеи в Сочи
hkdhngfg = """
SELECT full_name
FROM manager
WHERE city IN
    (SELECT DISTINCT city
     FROM manager
     WHERE city != 'Сочи');
     
     
"""

# возврат целой строки
liukf = """
SELECT order_no,
       man_name,
       cus_name
FROM orders
INNER JOIN
    (SELECT m.full_name AS man_name,
         manager_id AS man_id,
         city AS c_city
     FROM manager m) ON orders.manager_id = man_id
INNER JOIN
    (SELECT full_name AS cus_name,
            customer_id AS cus_id,
            city AS m_city
     FROM customer c) ON cus_id = orders.customer_id
WHERE c_city == m_city;
"""

# 10 самых последних продаж, где сумма продажи < 900
fsyjty = """
SELECT full_name, date, amount
FROM manager
INNER JOIN
    (SELECT date AS date,
            purchase_amount AS amount,
            manager_id AS man_id
     FROM orders) ON manager_id = man_id
WHERE amount > 900
ORDER BY date DESC
LIMIT 10;
"""

# все покупатели, у которых инициалы совпадают с инициалами менеджеров

gydfzdb = """
SELECT full_name AS c_full_name
FROM customer
WHERE exists(
    SELECT full_name AS m_name
    FROM manager
    WHERE full_name LIKE '%' || substr(c_full_name, -4)
);
"""
