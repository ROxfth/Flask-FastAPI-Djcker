FROM python:3.11.9-alpine3.20

RUN mkdir /new_year_application

WORKDIR /new_year_application

COPY requirements.txt .

RUN python -m pip install -r ./requirements.txt

COPY ./static ./static

COPY ./templates ./templates

COPY app.py .

ENTRYPOINT ["python", "app.py"]