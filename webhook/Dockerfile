FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install \
    --no-cache-dir \
    -i https://mirrors.aliyun.com/pypi/simple/ \
    -r requirements.txt

COPY app.py .

EXPOSE 5678

CMD ["python3","app.py"]
