FROM python:3.11.4

SHELL ["/bin/bash", "-c"]

# set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

EXPOSE 8000

RUN pip install --upgrade pip

RUN apt update && apt -qy install gcc libjpeg-dev libxslt-dev libpq-dev libmariadb-dev  \
    gettext cron openssh-client flake8 locales vim

RUN useradd -rms /bin/bash yt && chmod 777 /opt /run

WORKDIR /yt

RUN mkdir /yt/static  && mkdir /yt/media && chown -R yt:yt /yt && chmod 755 /yt

COPY --chown=yt:yt . .

RUN pip install -r requirements.txt

USER yt

CMD ["gunicorn", "-b", "0.0.0.0:8000", "crypto_exchange.wsgi"]


#команды для запуска
#docker build -t django-app .
#sudo docker run -p 8000:8000 ab3bf0f8f888