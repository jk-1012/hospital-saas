# API Gateway for Hospital SaaS Platform

This project is an API Gateway designed to route requests to various microservices in a Hospital SaaS platform. It validates JWT tokens, forwards headers, and provides a scalable architecture for future enhancements.

## Features

- **Routing**: Directs incoming requests to the appropriate microservice based on the URL.
- **JWT Validation**: Ensures that all requests are authenticated using JSON Web Tokens.
- **Header Forwarding**: Preserves important headers when forwarding requests to microservices.
- **Scalability**: Built with a modular architecture to easily add new services and features.

## Project Structure

```
api-gateway/
├── api_gateway/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── development.py
│   │   ├── production.py
│   │   └── test.py
│   ├── urls.py
│   ├── wsgi.py
│   └── middleware.py
├── apps/
│   ├── gateway/
│   └── auth/
├── scripts/
│   ├── entrypoint.sh
│   └── wait-for-db.sh
├── configs/
│   ├── gunicorn.py
│   └── nginx.conf
├── requirements/
│   ├── base.txt
│   ├── dev.txt
│   └── prod.txt
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
├── .env.example
├── manage.py
├── pyproject.toml
├── pytest.ini
└── README.md
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd api-gateway
   ```

2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements/base.txt
   ```

4. Set up environment variables by copying `.env.example` to `.env` and filling in the necessary values.

## Running the Application

To run the application locally, use the following command:
```
python manage.py runserver
```

For production, use Docker:
```
docker-compose up --build
```

## Testing

Run tests using:
```
pytest
```

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.