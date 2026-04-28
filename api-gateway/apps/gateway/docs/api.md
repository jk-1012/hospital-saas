# API Documentation for Gateway Service

## Overview
The Gateway Service acts as an API Gateway for routing requests to various microservices within the Hospital SaaS platform. It handles authentication, authorization, and request forwarding, ensuring a seamless interaction between clients and backend services.

## Authentication
All requests to the Gateway Service must include a valid JWT (JSON Web Token) in the `Authorization` header. The token should be prefixed with the word `Bearer`.

### Example
```
Authorization: Bearer <your_jwt_token>
```

## Endpoints

### 1. Health Check
- **URL**: `/health`
- **Method**: `GET`
- **Description**: Checks the health status of the API Gateway.
- **Response**:
  - **200 OK**: Returns a simple JSON response indicating the service is up.
  
  ```json
  {
    "status": "healthy"
  }
  ```

### 2. Route to Patient Service
- **URL**: `/api/patients/<id>/`
- **Method**: `GET`
- **Description**: Retrieves patient information from the Patient Service.
- **Headers**:
  - `Authorization`: Bearer token
- **Response**:
  - **200 OK**: Returns patient details.
  
  ```json
  {
    "id": "uuid",
    "name": "John Doe",
    "age": 30,
    "tenant_id": "uuid"
  }
  ```

### 3. Route to Auth Service
- **URL**: `/api/auth/login/`
- **Method**: `POST`
- **Description**: Authenticates a user and returns a JWT.
- **Request Body**:
  
  ```json
  {
    "username": "user@example.com",
    "password": "your_password"
  }
  ```
- **Response**:
  - **200 OK**: Returns the JWT token.
  
  ```json
  {
    "token": "<your_jwt_token>"
  }
  ```

## Error Handling
The API Gateway standardizes error responses. All error responses will have the following structure:

### Error Response
- **Response**:
  
```json
{
  "error": {
    "code": "error_code",
    "message": "Error description"
  }
}
```

### Common Error Codes
- **401 Unauthorized**: Invalid or missing JWT.
- **404 Not Found**: Requested resource not found.
- **500 Internal Server Error**: An unexpected error occurred.

## Conclusion
This API Gateway serves as a crucial component in the Hospital SaaS architecture, providing a unified entry point for clients while ensuring security and efficient routing to backend services.