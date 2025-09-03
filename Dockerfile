# Use an official Python runtime as a base image
FROM python:3.9-slim

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . .

# Install the required python packages
RUN pip install --no-cache-dir requests

# Make the script executable (if you added the shebang)
RUN chmod +x sitecheck.py

# Set the script as the entrypoint so the container runs as a command
ENTRYPOINT ["python", "sitecheck.py"]