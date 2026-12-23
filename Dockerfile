FROM python:3.12
WORKDIR /app
COPY student.py .
CMD ["python" , "student.py"]