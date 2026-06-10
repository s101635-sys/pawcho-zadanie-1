
FROM python:3.11-alpine


LABEL org.opencontainers.image.authors="Tomasz Nowak"

WORKDIR /app


RUN apk add --no-cache gcc musl-dev libffi-dev


COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt


COPY main.py .

EXPOSE 8080


CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]