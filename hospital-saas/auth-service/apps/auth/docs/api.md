# API Documentation for Auth Service

## Overview

The Auth Service is responsible for managing user authentication and authorization within the Hospital SaaS platform. It provides endpoints for user registration, login, logout, and token management.

## API Endpoints

### User Registration

- **Endpoint:** `/api/auth/register/`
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

### User Login

- **Endpoint:** `/api/auth/login/`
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

### User Logout

- **Endpoint:** `/api/auth/logout/`
- **Method:** `POST`
- **Headers:**
  - `Authorization: Token <token>`
- **Response:**
  - **204 No Content**

### Password Reset

- **Endpoint:** `/api/auth/password-reset/`
- **Method:** `POST`
- **Request Body:**
  ```json
  {
    "email": "string"
  }
  ```
- **Response:**
  - **200 OK**
    ```json
    {
      "message": "Password reset link sent"
    }
    ```
  - **404 Not Found**
    ```json
    {
      "error": "User not found"
    }
    ```

## Authentication

All endpoints except for registration and password reset require authentication. Use the token received from the login endpoint in the `Authorization` header as follows:

```
Authorization: Token <your_token>
```

## Error Handling

All error responses will include an `error` field with a description of the issue. Common status codes include:

- **400 Bad Request:** Invalid input data.
- **401 Unauthorized:** Authentication failed.
- **404 Not Found:** Resource not found.
- **500 Internal Server Error:** Unexpected server error.

## Conclusion

This API documentation provides a comprehensive overview of the Auth Service endpoints. For further details, please refer to the source code or contact the development team.