#!/bin/sh

python manage.py  collectstatic --noinput

exec gunicorn -c /app/gunicorn.conf.py  appsegoauth2.wsgi:application


