FROM dockerhub.timeweb.cloud/library/python:3.12-slim

WORKDIR /app

RUN python -m ensurepip --upgrade && \
    pip install --no-cache-dir --upgrade pip

RUN apt-get update && \
    apt-get install -y systemd && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

ENV PYTHONUNBUFFERED=1

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

EXPOSE 8080

CMD ["python3", "main.py"]