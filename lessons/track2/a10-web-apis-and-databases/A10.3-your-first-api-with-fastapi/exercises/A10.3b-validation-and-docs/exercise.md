# Validation and docs

Add field constraints and a custom error response. Check the generated /docs page.

## Hints

- Put constraints on the model fields with Field(min_length=..., max_length=..., ge=..., le=...) and use Literal for a fixed set of choices. A @field_validator handles rules the constraints cannot express, such as a title that is only spaces.
- Register a handler with @app.exception_handler(RequestValidationError). exc.errors() gives a list of dicts with loc and msg; reshape it into the error format you want and return a JSONResponse with status 422.
- Everything you declared appears in /openapi.json, which is what /docs renders. Fetch it with the TestClient and check that your constraints (maxLength, enum) are there.

## Explanation

Field constraints and Literal are checked by Pydantic before your code runs and are also published in the OpenAPI schema, so clients and the /docs page learn the rules for free. The field_validator runs after the built-in checks, which is why '   ' passes min_length but is still rejected. The custom handler gives clients one stable error shape; drop the first loc element ('body') so field names read naturally.

## Checklist

- Add field constraints and a custom error response
- Too long, too short, out-of-range and whitespace-only values are refused with 422
- The custom error response has the same shape for every validation error
- Check the generated /docs page
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
