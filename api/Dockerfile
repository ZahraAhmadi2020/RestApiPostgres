# Use official Python image for FastAPI development
FROM python:3.9-slim

# Set working directory (matches volume mount)
WORKDIR /app

# Copy requirements first (for better Docker cache)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code (changes will be overridden by volume in development)
COPY . .

# Expose port
EXPOSE 8000

# Run with uvicorn (reload enabled in docker-compose.yml)
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]