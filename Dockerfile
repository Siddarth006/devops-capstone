FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .
RUN mkdir -p /data
ENV GREETING="Hello from Docker!"
EXPOSE 5000
CMD ["python", "app.py"]
