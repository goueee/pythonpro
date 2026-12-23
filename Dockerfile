FROM python:3.12
WORKDIR /app
COPY error.py .
CMD ["python" , "error.py"]