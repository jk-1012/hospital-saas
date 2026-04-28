# API Documentation for Auth Service

## Overview

The Auth service is responsible for user authentication and authorization within the API Gateway. It handles user registration, login, token generation, and validation.

## Authentication

### JWT Authentication

The Auth service uses JSON Web Tokens (JWT) for authentication. Upon successful login, a JWT is issued to the user, which must be included in the Authorization header for subsequent requests.

## Endpoints

### 1. User Registration

- **URL:** `/auth/register/`
- **Method:** `POST`
- **Request Body:**
  ```json
  {
    "username": "string",
    "password": "string",
    "email": "string"
  }
  ```
- **Response:**
  - **201 Created**
    ```json
    {
      "id": "uuid",
      "username": "string",
      "email": "string"
    }
    ```
  - **400 Bad Request**
    ```json
    {
      "error": "string"
    }
    ```

### 2. User Login

- **URL:** `/auth/login/`
- **Method:** `POST`
- **Request Body:**
  ```json
  {
    "username": "string",
    "password": "string"
  }
  ```
- **Response:**
  - **200 OK**
    ```json
    {
      "token": "string"
    }
    ```
  - **401 Unauthorized**
    ```json
    {
      "error": "Invalid credentials"
    }
    ```

### 3. Token Validation

- **URL:** `/auth/validate-token/`
- **Method:** `GET`
- **Headers:**
  - `Authorization: Bearer <token>`
- **Response:**
  - **200 OK**
    ```json
    {
      "valid": true
    }
    ```
  - **401 Unauthorized**
    ```json
    {
      "error": "Invalid or expired token"
    }
    ```

## Error Handling

All error responses will include an `error` field with a description of the issue. Common status codes include:

- **400 Bad Request:** The request was invalid.
- **401 Unauthorized:** Authentication failed.
- **403 Forbidden:** The user does not have permission to access the resource.
- **404 Not Found:** The requested resource was not found.

## Conclusion

This API documentation provides a comprehensive overview of the Auth service endpoints, request/response formats, and error handling. For further details, please refer to the source code and additional documentation within the project.