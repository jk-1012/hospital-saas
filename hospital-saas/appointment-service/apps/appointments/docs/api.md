# API Documentation for Appointment Service

## Overview

The Appointment Service is part of the Hospital SaaS platform, responsible for managing patient appointments. This service allows users to create, retrieve, update, and delete appointments while ensuring that all operations are tenant-aware.

## API Endpoints

### 1. Create Appointment

- **Endpoint:** `POST /appointments/`
- **Description:** Create a new appointment.
- **Request Body:**
  ```json
  {
    "patient_id": "UUID of the patient",
    "doctor_id": "UUID of the doctor",
    "appointment_time": "ISO 8601 formatted date-time",
    "tenant_id": "UUID of the tenant"
  }
  ```
- **Response:**
  - **201 Created**
    ```json
    {
      "id": "UUID of the created appointment",
      "patient_id": "UUID of the patient",
      "doctor_id": "UUID of the doctor",
      "appointment_time": "ISO 8601 formatted date-time",
      "tenant_id": "UUID of the tenant"
    }
    ```

### 2. Retrieve Appointment

- **Endpoint:** `GET /appointments/{id}/`
- **Description:** Retrieve details of a specific appointment.
- **Response:**
  - **200 OK**
    ```json
    {
      "id": "UUID of the appointment",
      "patient_id": "UUID of the patient",
      "doctor_id": "UUID of the doctor",
      "appointment_time": "ISO 8601 formatted date-time",
      "tenant_id": "UUID of the tenant"
    }
    ```
  - **404 Not Found** (if appointment does not exist)

### 3. Update Appointment

- **Endpoint:** `PUT /appointments/{id}/`
- **Description:** Update an existing appointment.
- **Request Body:**
  ```json
  {
    "appointment_time": "ISO 8601 formatted date-time",
    "tenant_id": "UUID of the tenant"
  }
  ```
- **Response:**
  - **200 OK**
    ```json
    {
      "id": "UUID of the updated appointment",
      "patient_id": "UUID of the patient",
      "doctor_id": "UUID of the doctor",
      "appointment_time": "ISO 8601 formatted date-time",
      "tenant_id": "UUID of the tenant"
    }
    ```
  - **404 Not Found** (if appointment does not exist)

### 4. Delete Appointment

- **Endpoint:** `DELETE /appointments/{id}/`
- **Description:** Delete a specific appointment.
- **Response:**
  - **204 No Content** (if successfully deleted)
  - **404 Not Found** (if appointment does not exist)

## Error Handling

All endpoints will return appropriate HTTP status codes and error messages in the following format:

```json
{
  "error": "Description of the error"
}
```

## Authentication

All requests must include a valid authentication token in the `Authorization` header:

```
Authorization: Bearer <token>
```

## Conclusion

This API documentation provides a comprehensive overview of the endpoints available in the Appointment Service. For further details, please refer to the implementation or contact the development team.