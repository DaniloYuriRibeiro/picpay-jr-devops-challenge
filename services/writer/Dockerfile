FROM python:3.9
WORKDIR /app
RUN pip install redis
COPY . .
EXPOSE 8081
ENTRYPOINT ["python","main.py"]