# Patient Service

## Overview
The Patient Service is a microservice designed for a Hospital SaaS platform, built using Django and Django REST Framework. This service is responsible for managing patient-related data and operations, adhering to clean architecture principles.

## Features
- Patient registration and management
- API endpoints for CRUD operations on patient data
- Custom permissions and validation for patient data
- Integration with other services in the Hospital SaaS platform

## Folder Structure
```
patient-service
├── patient_service
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── development.py
│   │   ├── production.py
│   │   └── test.py
│   ├── urls.py
│   ├── wsgi.py
│   └── middleware.py
├── apps
│   └── patients
│       ├── __init__.py
│       ├── admin.py
│       ├── apps.py
│       ├── migrations
│       │   └── __init__.py
│       ├── models.py
│       ├── serializers.py
│       ├── views.py
│       ├── urls.py
│       ├── permissions.py
│       ├── services.py
│       ├── repositories.py
│       ├── use_cases.py
│       ├── validators.py
│       ├── tests
│       │   ├── __init__.py
│       │   ├── test_models.py
│       │   ├── test_views.py
│       │   └── test_services.py
│       └── docs
│           └── api.md
├── scripts
│   ├── entrypoint.sh
│   └── wait-for-db.sh
├── configs
│   ├── gunicorn.py
│   └── nginx.conf
├── requirements
│   ├── base.txt
│   ├── dev.txt
│   └── prod.txt
├── docker
│   ├── Dockerfile
│   └── docker-compose.yml
├── .env.example
├── .gitignore
├── manage.py
├── pyproject.toml
├── pytest.ini
└── README.md
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd patient-service
   ```

2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the dependencies:
   ```
   pip install -r requirements/base.txt
   ```

4. Set up the environment variables by copying `.env.example` to `.env` and updating the values as needed.

## Running the Service
To run the development server, use:
```
python manage.py runserver
```

For production, use Gunicorn:
```
gunicorn patient_service.wsgi:application
```

## Testing
To run the tests, use:
```
pytest
```

## API Documentation
Refer to `apps/patients/docs/api.md` for detailed API documentation.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for discussion.

## License
This project is licensed under the MIT License. See the LICENSE file for details.