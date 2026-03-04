"""Simple validation layer for request data."""

from .services import ValidationError


def validate_required_fields(data, required_fields):
    """Check if all required fields are present in data."""
    if not data:
        raise ValidationError("No data provided")
    
    for field in required_fields:
        if field not in data:
            raise ValidationError(f"Missing required field: {field}")


def validate_string_field(data, field_name, required=False):
    """Validate a string field is not empty after stripping whitespace."""
    if field_name in data:
        if not isinstance(data[field_name], str):
            raise ValidationError(f"{field_name} must be a string")
        if not data[field_name].strip():
            raise ValidationError(f"{field_name} cannot be empty")
    elif required:
        raise ValidationError(f"Missing required field: {field_name}")


def validate_integer_field(data, field_name, required=False):
    """Validate an integer field."""
    if field_name in data:
        if not isinstance(data[field_name], int):
            raise ValidationError(f"{field_name} must be an integer")
    elif required:
        raise ValidationError(f"Missing required field: {field_name}")


def validate_book_create(data):
    """Validate book creation data."""
    validate_required_fields(data, ["title", "isbn", "author_id"])
    validate_string_field(data, "title", required=True)
    validate_string_field(data, "isbn", required=True)
    validate_integer_field(data, "author_id", required=True)
    
    # Return sanitized data
    return {
        "title": data["title"].strip(),
        "isbn": data["isbn"].strip(),
        "author_id": data["author_id"]
    }


def validate_book_update(data):
    """Validate book update data."""
    if not data:
        raise ValidationError("No data provided")
    
    updatable_fields = ["title", "isbn", "author_id"]
    if not any(field in data for field in updatable_fields):
        raise ValidationError("No valid fields to update")
    
    # Validate each field that's present
    if "title" in data:
        validate_string_field(data, "title")
    if "isbn" in data:
        validate_string_field(data, "isbn")
    if "author_id" in data:
        validate_integer_field(data, "author_id")
    
    # Return sanitized data
    sanitized = {}
    if "title" in data:
        sanitized["title"] = data["title"].strip()
    if "isbn" in data:
        sanitized["isbn"] = data["isbn"].strip()
    if "author_id" in data:
        sanitized["author_id"] = data["author_id"]
    
    return sanitized


def validate_author_create(data):
    """Validate author creation data."""
    validate_required_fields(data, ["name"])
    validate_string_field(data, "name", required=True)
    
    # Return sanitized data
    return {
        "name": data["name"].strip()
    }


def validate_author_update(data):
    """Validate author update data."""
    if not data:
        raise ValidationError("No data provided")
    
    if "name" not in data:
        raise ValidationError("No valid fields to update")
    
    validate_string_field(data, "name", required=True)
    
    # Return sanitized data
    return {
        "name": data["name"].strip()
    }
