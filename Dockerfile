FROM python:3.12
WORKDIR /app
COPY shopping.py .
CMD ["python" , "shopping.py"]