FROM python:3.12
WORKDIR /app
COPY class.py .
CMD ["python" , "class.py"]