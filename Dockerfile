FROM python:3.12
WORKDIR /app
COPY age.py .
CMD ["python" , "age.py"]