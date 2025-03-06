# Use a minimal Python runtime
FROM python:3.9-alpine

# Set the working directory
WORKDIR /app

# Install dependencies for Alpine
RUN apk add --no-cache gcc musl-dev libffi-dev

# Copy application files
COPY . .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir Flask==2.2.5 gunicorn==21.2.0 requests==2.31.0

# Expose port 5000
EXPOSE 5000

# Run the Flask app
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]


