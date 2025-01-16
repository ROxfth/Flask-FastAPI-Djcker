import sqlite3

sql_request: str = """
SELECT DISTINCT s.full_name
FROM students s
JOIN assignments_grades ag ON s.student_id = ag.student_id
JOIN assignments a ON ag.assisgnment_id = a.assisgnment_id
WHERE a.teacher_id IN (
    SELECT a2.teacher_id
    FROM assignments_grades ag2
    JOIN assignments a2 ON ag2.assisgnment_id = a2.assisgnment_id
    GROUP BY a2.teacher_id
    ORDER BY AVG(ag2.grade) DESC
    LIMIT 1
);
"""

if __name__ == '__main__':
    with sqlite3.connect('../../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        result: sqlite3.Cursor = cursor.execute(sql_request)
        print(result.fetchall())
        conn.commit()
