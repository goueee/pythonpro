FROM python:3.12

WORKDIR /app

COPY employee.py .
COPY empmodule.py .
COPY empmod.py .

CMD ["python", "empmodule.py"]
