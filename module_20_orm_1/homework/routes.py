from datetime import datetime
from typing import Type, Any
from filling_tables_data import FillingTables
from flask import Flask, jsonify, request
from models import Book, Student, ReceivingBooks
from engine_data import Base, engine, SessionLocal
from sqlalchemy import func, select

app: Flask = Flask(__name__)
app.json.ensure_ascii = False


def initialize_database():
    """Инициализация базы данных."""
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    filler: FillingTables = FillingTables()
    try:
        filler.add_authors()
        filler.add_books()
        filler.add_students()
        filler.add_in_table_receiving_books()
    except Exception as e:
        print(f'Ошибка при инициализации БД: {e}')
        raise


@app.route('/books', methods=['GET'])
def get_all_books():
    """Получение всех книг в библиотеке."""
    with SessionLocal() as session:
        try:
            books: list[Type[Book]] = session.query(Book).all()
            books_data: list = [
                {'book_id': book.book_id,
                 'name': book.name,
                 'count': book.count,
                 'release_date': book.release_date.strftime('%Y-%m-%d'),
                 'author_id': book.author_id}
                for book in books
            ]
            return jsonify(books_data), 200

        except Exception as e:
            return jsonify({'Ошибка в получении книг': str(e)}), 500


@app.route('/debtors', methods=['GET'])
def get_debtors():
    """Получение списка должников, держащих книги у себя более 14 дней."""
    with SessionLocal() as session:
        try:
            today: datetime = datetime.utcnow()
            debtors: Any = session.query(ReceivingBooks).filter(
                func.julianday(today) - func.julianday(ReceivingBooks.date_of_issue) > 14,
                ReceivingBooks.date_of_return == None
            ).all()

            debtor_list: list[dict[str, int]] = []
            for debtor in debtors:
                student: Any | None = session.query(Student).get(debtor.student_id)
                book: Any | None = session.query(Book).get(debtor.book_id)
                if student and book:
                    debtor_list.append({
                        'student_name': student.name,
                        'student_surname': student.surname,
                        'book_name': book.name,
                        'days_overdue': int((today - debtor.date_of_issue).days)
                    })
            return jsonify(debtor_list), 200
        except Exception as e:
            return jsonify({'Ошибка в получении списка должников': str(e)}), 500


@app.route('/issue_book', methods=['POST'])
def issue_book():
    """Выдача книги студенту."""
    with SessionLocal() as session:
        try:
            data: Any = request.get_json()
            book_id: Any = data.get('book_id')
            student_id: Any = data.get('student_id')

            if not book_id or not student_id:
                return jsonify({'error': 'Необходимо указать ID книги и ID студента'}), 400

            book: Book | None = session.get(Book, book_id)

            if book is None:
                return jsonify({'error': 'Книга не найдена'}), 404

            if book.count <= 0:
                return jsonify({'error': 'Книга недоступна для выдачи'}), 400
            session.expire_all()

            book: Book | None = session.query(Book).filter(
                Book.book_id == book_id).with_for_update().first()

            if book is None:
                return jsonify({'error': 'Книга не найдена'}), 404

            if book.count <= 0:
                return jsonify({'error': 'Книга недоступна для выдачи'}), 400

            student: Any | None = session.get(Student, student_id)

            if not student:
                return jsonify({'error': 'Неверный ID студента'}), 400

            such_issue: ReceivingBooks | None = session.query(ReceivingBooks).filter_by(
                book_id=book_id,
                student_id=student_id,
                date_of_return=None
            ).first()

            if such_issue:
                return jsonify({'error': 'Эта книга уже выдана этому студенту'}), 400

            receiving: ReceivingBooks = ReceivingBooks(
                book_id=book_id,
                student_id=student_id,
                date_of_issue=datetime.utcnow()
            )
            session.add(receiving)
            book.count -= 1
            session.commit()
            return jsonify({'message': 'Книга успешно выдана'}), 200
        except Exception as e:
            session.rollback()
            return jsonify({'Ошибка при выдаче книги': str(e)}), 500


@app.route('/return_book', methods=['POST'])
def return_book():
    """Сдача книги в библиотеку."""
    with SessionLocal() as session:
        try:
            data: Any = request.get_json()
            book_id: Any = data.get('book_id')
            student_id: Any = data.get('student_id')

            if not book_id or not student_id:
                return jsonify({'error': 'Необходимо указать ID книги и ID студента'}), 400

            receiving: Type[ReceivingBooks] | None = session.query(ReceivingBooks).filter_by(
                book_id=book_id,
                student_id=student_id,
                date_of_return=None
            ).first()

            if not receiving:
                return jsonify({'error': 'Данная книга не была выдана этому студенту или уже возвращена'}), 404

            receiving.date_of_return = datetime.utcnow()
            book: Any | None = session.query(Book).get(book_id)
            book.count += 1
            session.commit()
            return jsonify({'message': 'Книга успешно возвращена'}), 200
        except Exception as e:
            session.rollback()
            return jsonify({'Ошибка при возврате книги': str(e)}), 500


@app.route('/search_book', methods=['GET'])
def search_book():
    """Поиск книги по названию."""
    with SessionLocal() as session:
        try:
            search_string: str | None = request.args.get('query')

            if not search_string:
                return jsonify({'error': 'Необходимо указать строку для поиска'}), 400

            search_string_lower: str = search_string.lower()
            books: Any = session.query(Book).filter(func.lower(Book.name).like(f'%{search_string_lower}%')).all()

            books_data: list[dict[str, Any]] = [
                {
                    'book_id': book.book_id,
                    'name': book.name,
                    'count': book.count,
                    'release_date': book.release_date.strftime('%Y-%m-%d'),
                    'author_id': book.author_id,
                }
                for book in books
            ]
            return jsonify(books_data), 200

        except Exception as e:
            return jsonify({'Ошибка при поиске книг': str(e)}), 500


if __name__ == '__main__':
    initialize_database()
    app.run(debug=True)
