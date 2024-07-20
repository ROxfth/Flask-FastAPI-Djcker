import os

from flask import Flask, jsonify, make_response


APP = Flask(__name__)
SERVICE_NAME = os.environ.get('SERVICE_NAME', 'application')
ADMIN_NAME = os.environ.get('ADMIN_NAME', 'aergfzsagh')


@APP.route('/hello/<user>')
def hello_user(user: str):
    return make_response(
        jsonify(
            {'message': f'Hello from {SERVICE_NAME}, {user}. Admin: {ADMIN_NAME}!'}
        ),
        200
    )


if __name__ == '__main__':
    APP.run()
