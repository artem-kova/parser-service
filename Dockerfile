# Use Python 3.12 (matches your pyproject.toml)
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy dependency files
COPY pyproject.toml poetry.lock ./

# Install Poetry and dependencies
RUN pip install poetry && \
    poetry config virtualenvs.create false && \
    poetry install --only=main --no-root

# Copy source code
COPY src/ ./src/
COPY bin/ ./bin/

# Set Python path to include src
ENV PYTHONPATH=/app/src

# Make the script executable
RUN chmod +x bin/run_parser.py

# Run the parser
CMD ["python", "bin/run_parser.py"]
