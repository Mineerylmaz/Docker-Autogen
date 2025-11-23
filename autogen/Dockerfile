FROM python:3.11-slim

RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# pip güncelle
RUN pip install --no-cache-dir --upgrade pip

# ÖNEMLİ: Artık 'autogen' paketini kuruyoruz
RUN pip install --no-cache-dir \
    autogen \
    requests

COPY . /app

CMD ["python", "app.py"]
