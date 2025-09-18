# Use official Python base image
FROM python:3.11-slim

# Set working directory inside the container
WORKDIR /app

# Copy application code into container
COPY . /app

# Install required Python packages
RUN pip install flask psycopg2-binary redis

# Expose the Flask default port
EXPOSE 5000

# Run the Flask app (make sure you have an app.py file in web folder)
CMD ["python", "app.py"]
