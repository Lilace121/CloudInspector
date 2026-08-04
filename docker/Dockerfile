FROM python:3.10-slim


WORKDIR /app


COPY backend/requirements.txt .


RUN pip install \
    --no-cache-dir \
    --default-timeout=300 \
    -i https://mirrors.aliyun.com/pypi/simple/ \
    -r requirements.txt


COPY backend /app


COPY scripts /scripts


COPY config /config


EXPOSE 8000


CMD ["python3","-m","uvicorn","app:app","--host","0.0.0.0","--port","8000"]
