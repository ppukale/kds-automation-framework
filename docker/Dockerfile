FROM python:3.11-slim

RUN apt-get update && apt-get install -y \
    curl \
    nodejs \
    npm \
    openjdk-17-jdk \
    && rm -rf /var/lib/apt/lists/*

RUN npm install -g newman appium

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN playwright install chromium
RUN playwright install-deps

COPY . .

CMD ["pytest", "tests/", "-m", "smoke", "--alluredir=reports/allure-results", "-v"]
