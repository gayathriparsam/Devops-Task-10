# Docker Deployment

## Overview

The application is containerized using Docker for easy deployment and portability. The Docker image includes all necessary dependencies and runs the Flask application using Gunicorn as the production WSGI server.

## Dockerfile

The Dockerfile implements several best practices:

1. **Base Image**: Uses `python:3.9-slim` for a smaller footprint
2. **Non-root User**: Creates and switches to a non-root user for security
3. **Dependency Caching**: Copies requirements.txt first for better layer caching
4. **File Ownership**: Sets proper ownership for application files
5. **Port Exposure**: Exposes port 5000 for the application
6. **Entrypoint**: Uses Gunicorn as the production WSGI server

## Building the Image

To build the Docker image:

```bash
docker build -t mlops-mini:latest .
```

## Running the Container

To run the container locally:

```bash
docker run -p 5000:5000 mlops-mini:latest
```

This will start the application and make it accessible at `http://localhost:5000`.

## Security Features

- **Non-root User**: The container runs as a non-root user named `appuser`
- **File Permissions**: All application files are owned by the non-root user
- **Minimal Base**: Uses the slim version of Python to reduce attack surface

## Gunicorn Configuration

The application uses Gunicorn as the production WSGI server with the following configuration:

- **Binding**: `0.0.0.0:5000` to accept connections from any IP
- **Module**: `app.app:app` refers to the Flask application instance

## Testing the Dockerized Application

After running the container, you can test the endpoints:

```bash
# Test health endpoint
curl http://localhost:5000/health

# Test prediction endpoint
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [0.1, 0.2, 0.3, 0.4]}'
```