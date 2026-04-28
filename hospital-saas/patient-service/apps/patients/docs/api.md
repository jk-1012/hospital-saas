# API Documentation for Patient Service

## Overview

The Patient Service is a microservice responsible for managing patient-related data in the Hospital SaaS platform. This service provides a RESTful API for creating, retrieving, updating, and deleting patient records.

## API Endpoints

### 1. Create Patient

- **Endpoint:** `/api/patients/`
- **Method:** `POST`
- **Description:** Create a new patient record.
- **Request Body:**
  ```json
  {
    "tenant_id": "UUID",
    "first_name": "string",
    "last_name": "string",
    "date_of_birth": "YYYY-MM-DD",
    "gender": "string",
    "contact_number": "string",
    "email": "string"
  }
  ```
- **Response:**
  - **201 Created**
  ```json
  {
    "id": "UUID",
    "tenant_id": "UUID",
    "first_name": "string",
    "last_name": "string",
    "date_of_birth": "YYYY-MM-DD",
    "gender": "string",
    "contact_number": "string",
    "email": "string"
  }
  ```

### 2. Retrieve Patient

- **Endpoint:** `/api/patients/{id}/`
- **Method:** `GET`
- **Description:** Retrieve a patient record by ID.
- **Response:**
  - **200 OK**
  ```json
  {
    "id": "UUID",
    "tenant_id": "UUID",
    "first_name": "string",
    "last_name": "string",
    "date_of_birth": "YYYY-MM-DD",
    "gender": "string",
    "contact_number": "string",
    "email": "string"
  }
  ```

### 3. Update Patient

- **Endpoint:** `/api/patients/{id}/`
- **Method:** `PUT`
- **Description:** Update an existing patient record.
- **Request Body:**
  ```json
  {
    "first_name": "string",
    "last_name": "string",
    "date_of_birth": "YYYY-MM-DD",
    "gender": "string",
    "contact_number": "string",
    "email": "string"
  }
  ```
- **Response:**
  - **200 OK**
  ```json
  {
    "id": "UUID",
    "tenant_id": "UUID",
    "first_name": "string",
    "last_name": "string",
    "date_of_birth": "YYYY-MM-DD",
    "gender": "string",
    "contact_number": "string",
    "email": "string"
  }
  ```

### 4. Delete Patient

- **Endpoint:** `/api/patients/{id}/`
- **Method:** `DELETE`
- **Description:** Delete a patient record by ID.
- **Response:**
  - **204 No Content**

## Error Handling

The API will return appropriate HTTP status codes and error messages for various scenarios, such as:

- **400 Bad Request:** Invalid input data.
- **404 Not Found:** Patient record not found.
- **500 Internal Server Error:** Unexpected server error.

## Authentication

All endpoints require authentication. Please include a valid token in the `Authorization` header as follows:

```
Authorization: Bearer <token>
```

## Conclusion

This API documentation provides a comprehensive overview of the Patient Service endpoints, request/response formats, and error handling. For further details, please refer to the source code and implementation.