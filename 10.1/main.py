from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI(title="Task 10.1")


class ErrorResponse(BaseModel):
    error_code: str
    message: str


class AgeValidationException(Exception):
    def __init__(self, message: str = "Age must be greater than or equal to 18"):
        self.message = message


class ResourceNotFoundException(Exception):
    def __init__(self, message: str = "Resource not found"):
        self.message = message


@app.exception_handler(AgeValidationException)
def age_exception_handler(request: Request, exc: AgeValidationException):
    print(f"Age validation error: {exc.message}")
    return JSONResponse(
        status_code=400,
        content=ErrorResponse(error_code="AGE_ERROR", message=exc.message).model_dump(),
    )


@app.exception_handler(ResourceNotFoundException)
def resource_exception_handler(request: Request, exc: ResourceNotFoundException):
    print(f"Resource error: {exc.message}")
    return JSONResponse(
        status_code=404,
        content=ErrorResponse(error_code="NOT_FOUND", message=exc.message).model_dump(),
    )


items = {
    1: {"id": 1, "name": "First item"},
    2: {"id": 2, "name": "Second item"},
}


@app.get("/check-age/{age}")
def check_age(age: int):
    if age < 18:
        raise AgeValidationException()
    return {"message": "Age is valid"}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items:
        raise ResourceNotFoundException("Item not found")
    return items[item_id]
