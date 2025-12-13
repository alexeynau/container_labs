FROM python:3.10.5

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chmod 777 ./entrypoint.sh

ENTRYPOINT ["./entrypoint.sh"]