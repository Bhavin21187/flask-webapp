# Use an official lightweight Python image as a base
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /app

# Copy only the necessary files first for better caching
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy requirements.txt from the docker/ folder
COPY docker/requirements.txt .

# Expose the port Flask runs on
EXPOSE 5000

# Set the environment variables
ENV FLASK_APP=app/app.py
ENV FLASK_RUN_HOST=0.0.0.0
ENV FLASK_ENV=production

# Command to run the Flask app (update module path)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app.app:app"]
