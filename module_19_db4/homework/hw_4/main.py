import sqlite3

sql_request: str = """
SELECT
    subquery.group_id,
    MIN(expired_count) AS min,
    ROUND(AVG(expired_count)) AS avg,
    MAX(expired_count) AS max
FROM
(
    SELECT
        a.group_id,
        COUNT(CASE WHEN ag.date > a.due_date THEN 1 END) AS expired_count
    FROM
        assignments a
    LEFT JOIN
        assignments_grades ag ON a.assisgnment_id = ag.assisgnment_id
    GROUP BY a.group_id, a.assisgnment_id
) AS subquery
GROUP BY subquery.group_id;
"""

if __name__ == '__main__':
    with sqlite3.connect('../../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        result: sqlite3.Cursor = cursor.execute(sql_request)
        print(result.fetchall())
        conn.commit()
