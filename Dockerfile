FROM python:3.10-slim

# Prevent Python from buffering logs
ENV PYTHONUNBUFFERED=1

# Work directory inside container
WORKDIR /app

# Install system-level dependencies for psycopg2
RUN apt-get update && \
    apt-get install -y build-essential libpq-dev && \
    apt-get clean

# Copy requirement file first (layer caching)
COPY requirements.txt ./

# Install python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app ./app

# Copy environment file
COPY .env ./

# Expose FastAPI port
EXPOSE 8000

# Run FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
