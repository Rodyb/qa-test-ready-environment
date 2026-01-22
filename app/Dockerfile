FROM python:3.11-slim

# --- system setup ---
WORKDIR /app
COPY . .
RUN apt-get update && \
    apt-get install -y wget unzip default-jre && \
    wget https://github.com/allure-framework/allure2/releases/download/2.27.0/allure-2.27.0.tgz && \
    tar -xvzf allure-2.27.0.tgz && \
    mv allure-2.27.0 /opt/allure && \
    ln -s /opt/allure/bin/allure /usr/bin/allure && \
    rm allure-2.27.0.tgz && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# --- python deps ---
RUN pip install --no-cache-dir \
    fastapi \
    uvicorn \
    sqlalchemy \
    psycopg2-binary \
    prometheus_client \
    httpx \
    pytest \
    allure-pytest

# --- runtime ---
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
