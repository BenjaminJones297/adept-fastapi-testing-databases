FROM python:3.13

RUN pip install pipenv

WORKDIR /fastapi-database-app 
COPY Pipfile* .

RUN pipenv install --system --deploy
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]


# docker run -d postgres





