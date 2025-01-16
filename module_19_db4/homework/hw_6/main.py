import sqlite3

sql_request: str = """
SELECT
    ag.assisgnment_id,
    ROUND(AVG(ag.grade), 2) AS avg_grade
FROM assignments_grades ag
WHERE ag.assisgnment_id IN (
    SELECT a.assisgnment_id
    FROM assignments a
    WHERE a.assignment_text LIKE '%прочитать%'
       OR a.assignment_text LIKE '%выучить%'
)
GROUP BY ag.assisgnment_id;
"""

if __name__ == '__main__':
    with sqlite3.connect('../../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        result: sqlite3.Cursor = cursor.execute(sql_request)
        print(result.fetchall())
        conn.commit()
