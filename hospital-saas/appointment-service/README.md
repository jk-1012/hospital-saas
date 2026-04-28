# Appointment Service README

# Appointment Service

The Appointment Service is a microservice for managing appointments in the Hospital SaaS platform. This service is built using Django and Django REST Framework, following clean architecture principles.

## Features

- Multi-tenant architecture
- UUID as primary keys for all models
- PostgreSQL-ready design
- RESTful API for managing appointments

## Getting Started

### Prerequisites

- Python 3.11
- PostgreSQL
- Docker (for containerization)

### Installation

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd appointment-service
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

To run the service using Docker, you can build and run the Docker container:

1. Build the Docker image:

   ```bash
   docker build -t appointment-service .
   ```

2. Run the Docker container:

   ```bash
   docker run -d -p 8000:8000 appointment-service
   ```

### API Documentation

Refer to the `docs/api.md` file for detailed API documentation.

### Contributing

Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

### License

This project is licensed under the MIT License. See the LICENSE file for details.