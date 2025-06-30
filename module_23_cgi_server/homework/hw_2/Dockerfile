FROM python:3.9

RUN apt-get update && apt-get install -y \
    build-essential gcc python3-dev \
    nginx supervisor \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY routes.py /app/routes.py
COPY uwsgi.ini /etc/uwsgi/uwsgi.ini
COPY supervisord.ini /etc/supervisor/conf.d/supervisord.ini
COPY nginx.conf /etc/nginx/nginx.conf
COPY static/ /app/static/

RUN mkdir -p /run/uwsgi && \
    chown www-data:www-data /run/uwsgi && \
    chmod 775 /run/uwsgi && \
    mkdir -p /var/log/nginx && \
    touch /var/log/nginx/access.log /var/log/nginx/error.log && \
    chown -R www-data:www-data /var/log/nginx

EXPOSE 5000

CMD ["/usr/bin/supervisord", "-c", "/etc/supervisor/conf.d/supervisord.ini"]