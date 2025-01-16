import sqlite3

sql_request: str = """
SELECT
    s.full_name,
    AVG(ag.grade) AS average_grade
FROM assignments_grades ag
JOIN students s ON ag.student_id = s.student_id
GROUP BY s.full_name
ORDER BY average_grade DESC
LIMIT 10;
"""

if __name__ == '__main__':
    with sqlite3.connect('../../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        result: sqlite3.Cursor = cursor.execute(sql_request)
        print(result.fetchall())
        conn.commit()
