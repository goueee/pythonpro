FROM python:3.12
WORKDIR /app
COPY custom.py .
CMD ["python" , "custom.py"]