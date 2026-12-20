# Examples for A7B.4

## Worked example: Taking type hints apart

get_type_hints turned the class's annotations into real type objects, and get_origin and get_args took list[str] and str | None apart into their pieces: the container or union, and the types inside it. These are the building blocks of a hint-driven parser.

## Example 1: A Pydantic model

This one needs Pydantic, so run it on your computer (pip install pydantic). The valid data was coerced and checked; the invalid data produced one error per problem, each with its location inside the nested structure. Your output may word the messages slightly differently, depending on the Pydantic version.
