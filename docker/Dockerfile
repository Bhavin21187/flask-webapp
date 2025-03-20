# Use an official lightweight Python image as a base
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /app

# Install required system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    pkg-config \
    libmariadb-dev \
    libssl-dev \
    default-libmysqlclient-dev \
    gcc \
    g++ \
    make \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Copy the entire project into the container
COPY . .

# Install Python dependencies
RUN pip install --no-cache-dir -r docker/requirements.txt

# Expose the port Flask runs on
EXPOSE 5000

# Healthcheck to ensure MySQL is available before starting
HEALTHCHECK --interval=10s --timeout=5s --start-period=10s --retries=3 \
    CMD mysqladmin ping -h"$MYSQL_HOST" --silent || exit 1

# Command to run the Flask app with Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app.app:app"]
