
# Python and FastAPI Fundamentals

## 1. Python

Python is a high-level programming language commonly used in backend development, automation, data engineering, and machine learning.

Python supports procedural, object-oriented, and functional programming styles.

Its extensive ecosystem makes it useful for building APIs, processing data, and integrating AI models.

## 2. Virtual Environments

A Python virtual environment isolates project dependencies from the system Python installation and other projects.

Create a virtual environment:

`python -m venv .venv`

Activate it on Windows PowerShell:

`.venv\Scripts\Activate.ps1`

Activate it on Linux or macOS:

`source .venv/bin/activate`

Install dependencies using:

`pip install package-name`

A dependency file can be generated with:

`pip freeze > requirements.txt`

## 3. Python Modules and Packages

A module is a Python file containing code that can be imported into another module.

A package organizes related modules into a directory structure.

Python projects commonly separate application logic, configuration, data processing, and tests into different modules.

## 4. Exception Handling

Python uses exceptions to report errors during program execution.

The `try`, `except`, `else`, and `finally` statements control exception handling.

Example:

```python
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print(result)
finally:
    print("Operation completed")
```

Applications should handle expected errors explicitly and avoid silently hiding unexpected failures.

## 5. Type Hints

Type hints describe the expected types of variables, function parameters, and return values.

Example:

```python
def calculate_total(price: float, quantity: int) -> float:
    return price * quantity
```

Type hints improve readability and support static analysis tools. Python does not enforce them automatically at runtime.

## 6. What Is FastAPI?

FastAPI is a Python framework for building HTTP APIs.

It uses Python type hints to validate request data and generate API documentation.

FastAPI supports asynchronous request handlers and integrates with Pydantic for data validation.

## 7. API Endpoints

An API endpoint defines a URL and HTTP method through which a client interacts with an application.

Example:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "healthy"}
```

This creates a GET endpoint at `/health`.

## 8. Request and Response Models

FastAPI uses Pydantic models to validate structured request data.

Example:

```python
from pydantic import BaseModel

class QuestionRequest(BaseModel):
    question: str

@app.post("/question")
def ask_question(request: QuestionRequest):
    return {"question": request.question}
```

The request body is validated against the declared model.

## 9. Asynchronous Endpoints

FastAPI supports asynchronous functions through Python's `async` and `await` syntax.

Example:

```python
@app.get("/async-health")
async def async_health_check():
    return {"status": "healthy"}
```

Asynchronous endpoints are useful when working with asynchronous I/O operations.

Using `async` does not automatically make CPU-intensive operations faster. Blocking operations may require a separate thread or process.

## 10. Dependency Management

FastAPI provides dependency injection through `Depends`.

Dependencies can be used to share reusable logic such as authentication, database sessions, and configuration.

This helps separate application components and improves testability.

## 11. Testing FastAPI Applications

FastAPI provides a test client that can be used with pytest.

Tests should verify expected response codes, response data, input validation, and error handling.

Example:

```python
from fastapi.testclient import TestClient

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
```

## 12. Running a FastAPI Application

An ASGI server such as Uvicorn can run a FastAPI application.

Example:

`uvicorn main:app --host 0.0.0.0 --port 8000`

The application is then accessible on the configured host and port.

For production, deployment should include appropriate process management, security configuration, and monitoring.

## Sources

- https://docs.python.org/3/tutorial/
- https://docs.python.org/3/library/venv.html
- https://docs.python.org/3/library/typing.html
- https://fastapi.tiangolo.com/
- https://fastapi.tiangolo.com/tutorial/body/
- https://fastapi.tiangolo.com/tutorial/dependencies/
- https://fastapi.tiangolo.com/tutorial/testing/
- https://www.uvicorn.org/

Document type: Curated technical notes
Topic: Python and FastAPI fundamentals
