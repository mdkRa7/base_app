FROM python:3.13.13-bookworm

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

RUN pip install --upgrade pip wheel "poetry==2.2.1"
#RUN python -m pip install --upgrade pip setuptools wheel
#RUN pip install --no-cache-dir poetry==2.2.1

RUN poetry config virtualenvs.create false

COPY pyproject.toml poetry.lock ./

RUN poetry install --no-root

COPY fastapi-application .

RUN chmod +x run

RUN chmod +x prestart.sh

ENTRYPOINT ["./prestart.sh"]

CMD ["./run"]

