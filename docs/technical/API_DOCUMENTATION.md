# API Documentation

## Overview

The Flask API provides REST endpoints for health checking and making predictions with the trained model. It also serves a web interface for user interaction.

## Endpoints

### 1. Home Page
- **URL**: `/`
- **Method**: GET
- **Description**: Serves the web interface for making predictions
- **Response**: HTML page with prediction form

### 2. Health Check
- **URL**: `/health`
- **Method**: GET
- **Description**: Returns the health status of the application
- **Response**: JSON object with status information

**Example Response:**
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

### 3. Prediction
- **URL**: `/predict`
- **Method**: POST
- **Description**: Makes a prediction using the trained model
- **Request Body**: JSON object with features array

**Request Format:**
```json
{
  "features": [0.1, 0.2, 0.3, 0.4]
}
```

**Response Format:**
```json
{
  "prediction": 1,
  "confidence": 0.85
}
```

## Error Handling

The API includes comprehensive error handling:

- **Model Not Loaded**: Returns 500 error if model failed to load
- **Missing Features**: Returns 400 error if features are missing from request
- **Invalid Format**: Returns 400 error if features are not a list of 4 numbers
- **General Exceptions**: Returns 500 error with error message for unexpected issues

## Web Interface

The web interface (`/`) provides a user-friendly way to make predictions:

1. Displays health status of the application
2. Provides a form for entering 4 feature values
3. Shows prediction results with confidence score
4. Handles errors gracefully

## Usage

To run the API server locally:

```bash
python app/app.py
```

The server will start on `http://localhost:5000` by default.