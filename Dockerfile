# Use official Python base image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy application code
COPY . .

# Install Flask
RUN pip install -r requirements.txt

# Expose port 5000 for Flask
EXPOSE 8080

# Run the Flask app
CMD ["python", "app.py"]

