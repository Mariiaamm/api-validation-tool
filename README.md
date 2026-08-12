# API Validation Tool

A Python-based API validation framework designed to verify REST API responses through configurable test cases and multiple validation layers.

The tool executes HTTP requests, validates responses against expected behavior, and provides detailed validation results with execution logging.

The project demonstrates clean architecture principles, automated testing practices, and backend engineering patterns.

## Features

- HTTP request execution layer
- Configurable API test cases
- Multiple response validators:
    - HTTP status code validation
    - Response headers validation
    - JSON schema validation
    - Permission validation
    - Response time validation
- Structured validation results
- Execution logging
- Unit tests for validators
- Integration tests for HTTP client and test runner
- Custom exception handling
- Domain-specific error reporting
- Report Service
- Environment Service

## Architecture

The application follows a layered architecture:

- Models layer - defines request, response and validation entities
- Infrastructure layer - handles external communication
- Application layer - orchestrates test execution
- Validators layer - performs response validation
- Core layer - shared infrastructure components such as logging

## Tech Stack

- Python 3.x
- Pydantic
- Requests
- Pytest
- Logging module

## Installation 

git clone https://github.com/Mariiaamm/api-validation-tool.git
cd api-validation-tool
python -m venv .venv
pip install -r requirements.txt

## Testing

Run all tests:

```bash 
python -m pytest -v