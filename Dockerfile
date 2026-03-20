FROM python:3.12-slim

LABEL description="Lab4 gtrans3 - googletrans 3.1.0a0 on Python 3.12"

WORKDIR /Horodynets

COPY requirements.txt .
RUN pip install --no-cache-dir googletrans==3.1.0a0

COPY translation_package/ ./translation_package/
COPY gtrans3.py .

CMD ["python", "gtrans3.py"]
