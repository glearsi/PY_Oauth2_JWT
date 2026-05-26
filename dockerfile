
FROM python:3.12-slim-bookworm AS builder

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
 
RUN pip install --upgrade pip
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

#construccion imagen
FROM python:3.12-slim-bookworm

WORKDIR /app

COPY --from=builder /install /usr/local
COPY .	.

COPY entrypoint.sh  /entrypoint.sh
RUN chmod +x /entrypoint.sh


RUN useradd -u 1000 -m djangou

RUN mkdir -p /var/run/django 
RUN mkdir -p /app/staticfiles 

RUN chown -R 1000:1000 /var/run/django
RUN chown -R 1000:1000 /app/staticfiles
RUN chown -R 1000:1000 /app

USER 1000:1000

ENTRYPOINT ["/entrypoint.sh"]



