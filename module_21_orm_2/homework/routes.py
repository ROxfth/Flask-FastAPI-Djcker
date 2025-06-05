import csv
from datetime import datetime
from io import TextIOWrapper
from typing import Type, Any
from filling_tables_data import FillingTables
from flask import Flask, jsonify, request
from models import Book, Student, ReceivingBooks
from engine_data import Base, engine, SessionLocal
from sqlalchemy import func, select
from sqlalchemy.orm import joinedload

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
            books: list[Type[Book]] = session.query(Book).options(joinedload(Book.author)).all()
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
            ).options(joinedload(ReceivingBooks.student), joinedload(ReceivingBooks.book)).all()

            debtor_list: list[dict[str, int]] = []
            for debtor in debtors:
                debtor_list.append({
                    'student_name': debtor.student.name,
                    'student_surname': debtor.student.surname,
                    'book_name': debtor.book.name,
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
            books: Any = session.query(Book).options(joinedload(Book.author)).filter(
                func.lower(Book.name).like(f'%{search_string_lower}%')).all()

            books_data: list[dict[str, Any]] = [
                {
                    'book_id': book.book_id,
                    'name': book.name,
                    'count': book.count,
                    'release_date': book.release_date.strftime('%Y-%m-%d'),
                    'author_id': book.author_id,
                    'author_name': f"{book.author.name} {book.author.surname}"
                }
                for book in books
            ]
            return jsonify(books_data), 200

        except Exception as e:
            return jsonify({'Ошибка при поиске книг': str(e)}), 500


@app.route('/author_books_count', methods=['GET'])
def get_author_books_count():
    """Получение количества оставшихся книг по автору."""
    with SessionLocal() as session:
        try:
            author_id: Any = request.args.get('author_id')

            if not author_id:
                return jsonify({'error': 'Необходимо указать author_id в параметрах запроса'}), 400

            try:
                author_id = int(author_id)
            except ValueError:
                return jsonify({'error': 'author_id должен быть целым числом'}), 400

            total_books = session.query(func.sum(Book.count)).filter(
                Book.author_id == author_id
            ).scalar()

            return jsonify({
                'author_id': author_id,
                'total_books': total_books or 0
            }), 200

        except Exception as e:
            return jsonify({'Ошибка при получении количества книг': str(e)}), 500


@app.route('/unread_books', methods=['GET'])
def get_unread_books():
    """Получение списка книг, которые студент не читал, но читал других авторов."""
    with SessionLocal() as session:
        try:
            student_id: str | None = request.args.get('student_id')
            # Находим всех авторов, чьи книги студент уже брал
            authors_read: Any = session.query(Book.author_id).join(ReceivingBooks).filter(
                ReceivingBooks.student_id == student_id
            ).distinct().subquery()

            # Находим книги, которые студент уже брал у этих авторов
            books_read: Any = session.query(ReceivingBooks.book_id).filter(
                ReceivingBooks.student_id == student_id
            ).subquery()

            # Находим книги тех же авторов, которые студент не брал
            unread_books: Any = session.query(Book).options(joinedload(Book.author)).filter(
                Book.book_id.notin_(books_read),
                Book.author_id.in_(select(authors_read.c.author_id)),
                Book.count > 0
            ).all()

            books_data: list[dict[str, str]] = [
                {
                    'book_id': book.book_id,
                    'name': book.name,
                    'count': book.count,
                    'release_date': book.release_date.strftime('%Y-%m-%d'),
                    'author_id': book.author_id,
                    'author_name': f"{book.author.name} {book.author.surname}"
                }
                for book in unread_books
            ]
            return jsonify(books_data), 200
        except Exception as e:
            return jsonify({'Ошибка при получении непрочитанных книг': str(e)}), 500


@app.route('/avg_books_this_month', methods=['GET'])
def get_avg_books_this_month():
    """Получение среднего количества книг, взятых студентами в этом месяце."""
    with SessionLocal() as session:
        try:
            current_month: int = datetime.utcnow().month
            current_year: int = datetime.utcnow().year

            # Подсчет количества взятых книг на студента
            books_per_student: Any = session.query(
                ReceivingBooks.student_id,
                func.count(ReceivingBooks.id).label('books_count')
            ).filter(
                func.extract('month', ReceivingBooks.date_of_issue) == current_month,
                func.extract('year', ReceivingBooks.date_of_issue) == current_year
            ).group_by(ReceivingBooks.student_id).subquery()

            # Вычисление среднего значения
            avg_books: Any = session.query(
                func.avg(books_per_student.c.books_count)
            ).scalar()

            return jsonify({
                'month': current_month,
                'year': current_year,
                'avg_books_per_student': round(avg_books or 0, 2)
            }), 200
        except Exception as e:
            return jsonify({'Ошибка при расчете среднего количества книг': str(e)}), 500


@app.route('/popular_book_high_score', methods=['GET'])
def get_popular_book_high_score():
    """Получение самой популярной книги среди студентов с высоким средним баллом."""
    with SessionLocal() as session:
        try:
            # Находим самую популярную книгу среди студентов с average_score > 4.0
            popular_book: Any = session.query(
                Book,
                func.count(ReceivingBooks.id).label('count')
            ).join(ReceivingBooks).join(Student).filter(
                Student.average_score > 4.0
            ).group_by(Book.book_id).order_by(
                func.count(ReceivingBooks.id).desc()
            ).first()

            if not popular_book:
                return jsonify({'message': 'Нет данных о популярных книгах'}), 404

            book, count = popular_book
            return jsonify({
                'book_id': book.book_id,
                'name': book.name,
                'author_id': book.author_id,
                'times_borrowed': count
            }), 200
        except Exception as e:
            return jsonify({'Ошибка при поиске популярной книги': str(e)}), 500


@app.route('/top_readers_this_year', methods=['GET'])
def get_top_readers_this_year():
    """Получение ТОП-10 самых читающих студентов в этом году."""
    with SessionLocal() as session:
        try:
            current_year: int = datetime.utcnow().year

            top_readers: Any = session.query(
                Student,
                func.count(ReceivingBooks.id).label('books_read')
            ).join(ReceivingBooks).filter(
                func.extract('year', ReceivingBooks.date_of_issue) == current_year
            ).group_by(Student.student_id).order_by(
                func.count(ReceivingBooks.id).desc()
            ).limit(10).all()

            readers_data: list[dict[str, Any]] = [
                {
                    'student_id': student.student_id,
                    'name': student.name,
                    'surname': student.surname,
                    'books_read': books_read
                }
                for student, books_read in top_readers
            ]
            return jsonify(readers_data), 200
        except Exception as e:
            return jsonify({'Ошибка при получении ТОП читателей': str(e)}), 500


@app.route('/upload_students_csv', methods=['POST'])
def upload_students_csv():
    """Загрузка студентов из CSV-файла students.csv."""
    if 'students_file' not in request.files:
        return jsonify({'error': 'Файл не найден'}), 400

    file: Any = request.files['students_file']
    if file.filename == '':
        return jsonify({'error': 'Файл не выбран'}), 400

    if not file.filename.endswith('.csv'):
        return jsonify({'error': 'Файл должен быть в формате CSV'}), 400

    try:
        students: list[dict[str, str | float | bool]] = []
        csv_file: TextIOWrapper = TextIOWrapper(file.stream, encoding='utf-8')
        reader: csv.DictReader[str] = csv.DictReader(csv_file, delimiter=';')

        for row in reader:
            students.append({
                'name': row['name'],
                'surname': row['surname'],
                'phone': row['phone'],
                'email': row['email'],
                'average_score': float(row['average_score']),
                'scholarship': row['scholarship'].lower() == 'true'
            })

        with SessionLocal() as session:
            session.bulk_insert_mappings(Student, students)
            session.commit()

        return jsonify({'message': f'Успешно загружено {len(students)} студентов'}), 200
    except Exception as e:
        return jsonify({'error': f'Ошибка при обработке файла: {str(e)}'}), 500


if __name__ == '__main__':
    initialize_database()
    app.run(debug=True)
