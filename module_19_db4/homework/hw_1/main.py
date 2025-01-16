import sqlite3

sql_request: str = """
SELECT
    t.full_name,
    AVG(ag.grade) AS avg_grade
FROM assignments_grades ag
JOIN assignments a ON ag.assisgnment_id = a.assisgnment_id
JOIN teachers t ON a.teacher_id = t.teacher_id
GROUP BY t.full_name
ORDER BY avg_grade
LIMIT 1;
"""

if __name__ == '__main__':
    with sqlite3.connect('../../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        result: sqlite3.Cursor = cursor.execute(sql_request)
        print(result.fetchall())
        conn.commit()
