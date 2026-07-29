# W1D2: HTTP, REST and JSON

## Concepts practised

- HTTP requests and responses
- Request and response headers
- JSON request and response bodies
- GET, POST, PUT, PATCH and DELETE
- HTTP status codes
- curl exit codes
- Request timeouts
- Python API calls using httpx
- HTTP and network exception handling

## Key distinction

An HTTP status code describes the server response.

A curl exit code describes whether curl successfully completed the transfer.

Therefore, an HTTP 500 response can still produce curl exit code 0 unless
curl is run with the `--fail` option.

## Python workflow

1. Send the request.
2. Check the status with `raise_for_status()`.
3. Decode the JSON response.
4. Handle HTTP, timeout and network errors.
