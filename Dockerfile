FROM python:3.12
WORKDIR /app
COPY program.py .
CMD ["python" , "program.py"]