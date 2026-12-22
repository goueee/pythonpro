FROM python:3.12
WORKDIR /app
COPY employee.py .
CMD ["python" , "employee.py"]