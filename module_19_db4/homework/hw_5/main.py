import sqlite3

sql_request: str = """
SELECT
    sg.group_id,
    COUNT(DISTINCT s.student_id) AS total_students,
    ROUND(AVG(ag.grade), 2) AS avg_grade,
    SUM(CASE WHEN ag.grade = 0 THEN 1 ELSE 0 END) AS students_not_submitted,
    SUM(CASE WHEN a.due_date < CURRENT_DATE AND ag.grade IS NULL THEN 1 ELSE 0 END) AS students_missed_deadline,
    COUNT(CASE WHEN repeat_attempts.repeat_count > 1 THEN 1 END) AS repeat_attempts
FROM students s
JOIN students_groups sg ON s.group_id = sg.group_id
LEFT JOIN assignments_grades ag ON s.student_id = ag.student_id
LEFT JOIN assignments a ON ag.assisgnment_id = a.assisgnment_id
LEFT JOIN (
    SELECT
        student_id,
        assisgnment_id,
        COUNT(*) AS repeat_count
    FROM assignments_grades
    GROUP BY student_id, assisgnment_id
) AS repeat_attempts ON s.student_id = repeat_attempts.student_id AND a.assisgnment_id = repeat_attempts.assisgnment_id
GROUP BY sg.group_id;
"""

if __name__ == '__main__':
    with sqlite3.connect('../../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        result: sqlite3.Cursor = cursor.execute(sql_request)
        print(result.fetchall())
        conn.commit()
