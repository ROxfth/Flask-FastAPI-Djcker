FROM python:3.9-alpine

WORKDIR /var/server
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
COPY app.py /var/server/app.py

EXPOSE 5000
CMD ["python", "app.py"]