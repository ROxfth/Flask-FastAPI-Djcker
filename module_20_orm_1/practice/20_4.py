from sqlalchemy import create_engine, Column, Integer, String, Float, Index
from sqlalchemy.orm import declarative_base, sessionmaker
from flask import Flask, jsonify, abort, request

app = Flask(__name__)
engine = create_engine('sqlite:///20_2.db')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()


class Product(Base):
    """ Класс продукта """
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    count = Column(Integer, default=0)
    price = Column(Float, default=0.0)

    def __repr__(self):
        return (f'Товар {self.title}, в количестве {self.count}, цена'
                f'{self.price}')

    def to_json(self):
        """
        Метод to_json в вашем классе Product используется для преобразования объекта (экземпляра класса Product)
        в словарь Python, который затем может быть легко сериализован в JSON. Это полезно, например,
        для возврата данных в формате JSON в API, созданном с использованием Flask.

        Что делает метод to_json

        1. Преобразует объект в словарь:
        Метод проходит по всем колонкам таблицы, связанной с классом Product, и создаёт словарь, где ключи — это
        имена колонок, а значения — соответствующие значения атрибутов объекта.

        2. Использует рефлексию:
        Метод использует атрибут __table__, который предоставляет метаинформацию о таблице, связанной с классом Product.
         Это позволяет динамически получать имена колонок и их значения.

        3. Возвращает словарь:
        Возвращаемый словарь может быть легко преобразован в JSON с помощью функции jsonify из Flask.
        """
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


#  @app.before_request - ф-я before_request при первом запросе создаст БД с помощью metadata.create_all
@app.before_request
def before_request_func():
    Base.metadata.create_all(engine)


@app.route('/')
def hello_world():
    return 'Hello World!'


@app.route('/products', methods=['GET'])
def get_all_products():
    """ Получение всего списка товара """
    products = session.query(Product).all()
    products_list = []
    for product in products:
        products_list.append(product.to_json())
    return jsonify(products_list), 200


@app.route('/product/<int:id>', methods=['GET'])
def get_product(id):
    """ Получение товара по id """
    product = session.query(Product).filter(Product.id == id).one_or_none()
    #  one_or_none() - в случае отсутствия продукта, не выдаст исключение, а будет - none
    if product is None:
        abort(404)
    return jsonify(product=product.to_json()), 200


@app.route('/products', methods=['POST'])
def add_product():
    """ Добавление продукта """
    title = request.form.get('title', type=str)
    count = request.form.get('count', type=int)
    price = request.form.get('price', type=float)
    new_product = Product(title=title,
                          count=count,
                          price=price)
    session.add(new_product)
    session.commit()
    return 'Товар создан', 201


@app.route('/product/<int:id>', methods=['DELETE'])
def delete_product(id):
    """ Убрать товар со склада """
    # с помощью метода объекта query
    session.query(Product).filter(Product.id == id).delete()
    session.commit()

    # # используя спец конструкцию delete
    # from sqlalchemy import delete
    # query = delete(Product).where(Product.id == id)
    # session.execute(query)

    return 'Товар удален со склада', 200


@app.route('/product/<int:id>', methods=['PATCH'])
def update_product(id):
    """ Обновить товар на складе, частично """
    title = request.form.get('title', type=str)
    count = request.form.get('count', type=int)
    price = request.form.get('price', type=float)
    # 1-й вариант update
    product = session.query(Product).filter(Product.id == id).one_or_none()
    if title:
        product.title = title
    if count:
        product.count = count
    if price:
        product.price = price
    session.commit()

    # # 2-й вариант использование update метода query
    # session.query(Product).filter(Product.id == id)\
    #     .update({Product.title: title,
    #              Product.count: count,
    #              Product.price: price})
    # session.commit()

    # # 3-й вариант update из sqlalchemy
    # from sqlalchemy import update
    # query = update(Product).where(Product.id == id).values(title=title, count=count, price=price)
    # session.execute(query)

    return 'Товар успешно обновлен', 200


if __name__ == '__main__':
    app.run(debug=True)
