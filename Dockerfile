FROM python:3.11-slim

WORKDIR /app

# Install uv
COPY pyproject.toml uv.lock* ./
RUN pip install --no-cache-dir uv && \
    uv pip install --system --no-cache -r pyproject.toml

# Copy application code
COPY src/ ./src/

# Expose the port
EXPOSE 8000

# Run the application
CMD ["python", "src/main.py"]