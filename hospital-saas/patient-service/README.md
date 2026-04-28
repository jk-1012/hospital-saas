# Patient Service README

# Patient Service

The Patient Service is a microservice for managing patient-related data in the Hospital SaaS platform. This service is built using Django and Django REST Framework, following clean architecture principles.

## Features

- Multi-tenant architecture with tenant_id included in all models.
- Uses PostgreSQL as the database backend.
- UUIDs as primary keys for all models.
- RESTful API endpoints for managing patient data.

## Getting Started

### Prerequisites

- Python 3.11
- PostgreSQL
- Docker (for containerization)

### Installation

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd patient-service
   ```

2. Create a virtual environment and activate it:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Set up the environment variables. Create a `.env` file based on the `.env.example` provided.

5. Run migrations:

   ```bash
   python manage.py migrate
   ```

6. Start the development server:

   ```bash
   python manage.py runserver
   ```

### Docker

To run the service using Docker, build the Docker image and run the container:

```bash
docker build -t patient-service .
docker run -d -p 8000:8000 --env-file .env patient-service
```

### API Documentation

Refer to the `docs/api.md` file for detailed API documentation.

### Testing

Run the tests using:

```bash
python manage.py test
```

### Contributing

Contributions are welcome! Please submit a pull request or open an issue for any improvements or bug fixes.

### License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.