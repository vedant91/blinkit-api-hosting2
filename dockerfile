# Use specific Python version
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy requirements first (for better caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app.py .

# Make sure app.py is in the right place
RUN ls -la /app

# Expose port
EXPOSE 5000

# Run with gunicorn
CMD gunicorn --bind 0.0.0.0:$PORT app:app