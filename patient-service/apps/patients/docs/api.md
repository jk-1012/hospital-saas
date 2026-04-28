# API Documentation for Patient Service

## Overview
The Patient Service is a microservice designed to manage patient-related data for the Hospital SaaS platform. This service provides a RESTful API for creating, retrieving, updating, and deleting patient records.

## Base URL
```
http://<host>:<port>/api/patients/
```

## Authentication
This API uses token-based authentication. You must include a valid token in the `Authorization` header of your requests.

```
Authorization: Token <your_token>
```

## Endpoints

### 1. Create Patient
- **URL:** `/`
- **Method:** `POST`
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
  - **201 Created**
```json
{
    "id": "uuid",
    "first_name": "string",
    "last_name": "string",
    "date_of_birth": "YYYY-MM-DD",
    "gender": "string",
    "contact_number": "string",
    "email": "string"
}
```

### 2. Retrieve Patient
- **URL:** `/<patient_id>/`
- **Method:** `GET`
- **Response:**
  - **200 OK**
```json
{
    "id": "uuid",
    "first_name": "string",
    "last_name": "string",
    "date_of_birth": "YYYY-MM-DD",
    "gender": "string",
    "contact_number": "string",
    "email": "string"
}
```

### 3. Update Patient
- **URL:** `/<patient_id>/`
- **Method:** `PUT`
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
    "id": "uuid",
    "first_name": "string",
    "last_name": "string",
    "date_of_birth": "YYYY-MM-DD",
    "gender": "string",
    "contact_number": "string",
    "email": "string"
}
```

### 4. Delete Patient
- **URL:** `/<patient_id>/`
- **Method:** `DELETE`
- **Response:**
  - **204 No Content**

## Error Responses
- **400 Bad Request:** Invalid input data.
- **401 Unauthorized:** Authentication failed.
- **404 Not Found:** Patient not found.
- **500 Internal Server Error:** An unexpected error occurred.

## Example Requests
### Create Patient
```bash
curl -X POST http://<host>:<port>/api/patients/ \
-H "Authorization: Token <your_token>" \
-H "Content-Type: application/json" \
-d '{
    "first_name": "John",
    "last_name": "Doe",
    "date_of_birth": "1990-01-01",
    "gender": "Male",
    "contact_number": "1234567890",
    "email": "john.doe@example.com"
}'
```

### Retrieve Patient
```bash
curl -X GET http://<host>:<port>/api/patients/<patient_id>/ \
-H "Authorization: Token <your_token>"
```

## Conclusion
This API provides a comprehensive interface for managing patient records in the Hospital SaaS platform. Ensure to handle authentication and error responses appropriately in your application.