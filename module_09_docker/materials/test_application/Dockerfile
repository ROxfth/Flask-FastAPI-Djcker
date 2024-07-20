FROM python:3.11.9-slim-bookworm AS build

RUN mkdir /app

COPY requirements.txt /app/

RUN python -m pip install -r /app/requirements.txt

COPY app.py /app/

FROM python:3.11.9-slim-bookworm

WORKDIR /app

COPY --from=build /app/ ./

ENTRYPOINT ["python", "app.py"]


