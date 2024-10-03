import sqlite3
from flask import Flask, render_template, request, redirect
from typing import List, Any
from werkzeug import Response
from models import (
    init_db, get_all_books, add_book_to_db, search_book_by_author_name, search_book_by_id, views_counter, DATA
)
from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import InputRequired

app: Flask = Flask(__name__)
app.config['WTF_CSRF_ENABLED'] = False


class AddBookForm(FlaskForm):
    """ Проверочная форма для добавления книги. """
    title: StringField = StringField(validators=[InputRequired()])
    author: StringField = StringField(validators=[InputRequired()])


class SearchBookForm(FlaskForm):
    """ Проверочная форма для поиска книг по автору. """
    author: StringField = StringField(validators=[InputRequired()])


def _get_html_table_for_books(books: List[dict]) -> str:
    """
    Получение html таблицы для книг.
    :param books: List[dict] - список книг
    :return: str - информация о книге
    """

    table = """
<table>
    <thead>
    <tr>
        <th>ID</td>
        <th>Title</td>
        <th>Author</td>
    </tr>
    </thead>
    <tbody>
        {books_rows}
    </tbody>
</table>
"""
    rows: str = ''
    for book in books:
        rows += '<tr><td>{id}</tb><td>{title}</tb><td>{author}</tb></tr>'.format(
            id=book['id'], title=book['title'], author=book['author'], views=book['views'],
        )
    return table.format(books_rows=rows)


@app.route('/books')
def all_books() -> str:
    """
    Эндпоинт для получения информации о всех книгах
    :return: str - таблицу со всеми книгами
    """
    return render_template(
        'index.html',
        books=get_all_books(),
    )


#              Задача №1
# @app.route('/books/form', methods=['GET', 'POST'])
# def get_books_form() -> Response | str:
#     """
#     Форма для добавления книги
#     :return: str -
#     """
#     if request.method == 'POST':
#         title: str = request.form.get('book_title')
#         author: str = request.form.get('author_name')
#         add_book_to_db(title, author)
#         return redirect('/books')
#
#     else:
#         return render_template('add_book.html')


@app.route('/books/form', methods=['GET', 'POST'])
def get_books_form() -> Response | str:
    """
    Форма для добавления книги
    :return: str - возвращает таблицу с книгами
    """
    form = AddBookForm()

    if request.method == 'POST':
        if form.validate_on_submit():
            title = form.title.data
            author = form.author.data
            add_book_to_db(title, author)
        return redirect('/books')

    else:
        return render_template('add_book.html', form=form)


@app.route('/books/search_books', methods=['GET', 'POST'])
def search_books() -> Response | str:
    """
    Поиск книг по автору
    :return: Response | str - возвращает список книг автора
    """
    form = SearchBookForm()

    if request.method == 'POST':
        if form.validate_on_submit():
            author = form.author.data
            return render_template('search.html', books=search_book_by_author_name(author), form=form)
    else:
        return render_template('search.html', form=form)


@app.route('/books/<int:id>')
def get_books_id(id: int) -> str:
    """
    Информация о книге по ID
    :param id: int - id книги
    :return: str - информация о книге
    """
    views_counter(id)
    book: dict = search_book_by_id(id)
    if book:
        return render_template('book_views.html', book=book)
    else:
        return f'Книга с ID - {id} отсутствует.'


if __name__ == '__main__':
    init_db(DATA)
    app.run(debug=True)
