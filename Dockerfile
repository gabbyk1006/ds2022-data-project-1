FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt
COPY pipeline.py .
COPY data/ data/
COPY tests/ tests/
COPY expected/ expected/
CMD ["python", "pipeline.py"]
