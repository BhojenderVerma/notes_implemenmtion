# Use python base image
FROM python:3.13

WORKDIR /app

COPY requirements.txt .
COPY app.py .
COPY model.pkl .

RUN pip install -r requirements.txt

CMD ["python", "app.py"]