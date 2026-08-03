# W2D1: FastAPI Routes and OpenAPI

## FastAPI and Uvicorn

FastAPI defines the API application, routes, validation, documentation,
and responses.

Uvicorn is the ASGI server that listens for network requests and passes
them to the FastAPI application.

## Request lifecycle

1. A client sends an HTTP request.
2. Uvicorn receives the request.
3. FastAPI matches the HTTP method and path.
4. FastAPI calls the registered route function.
5. The route returns a Python value.
6. FastAPI serializes the value into an HTTP response.

## Implemented endpoints

- `GET /health`: reports whether the API is running.
- `GET /info`: returns non-sensitive application metadata.

## OpenAPI documentation

FastAPI generates documentation automatically from the application's
routes and metadata.

- `/docs`: interactive Swagger UI.
- `/redoc`: alternative human-readable documentation.
- `/openapi.json`: machine-readable OpenAPI specification.

## Testing

`TestClient` sends HTTP-style requests directly to the ASGI application.

This tests route registration, request handling, status codes, and JSON
serialization without requiring a separately running network server.

## Architectural rule

Route functions should primarily handle HTTP concerns.

Substantial application and business logic should be placed in service
modules so that it can be reused and tested independently.
