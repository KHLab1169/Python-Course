# The order model in Pydantic

On your computer, install Pydantic (pip install pydantic) and write Pydantic models for an order:

- Item: sku matching ABC-1234 (use Field(pattern=...)), and quantity from 1 to 1000 (Field(ge=..., le=...)).
- Order: a non-empty customer, an email checked by a @field_validator that requires @ and lower-cases it, a non-empty list of Item, and express (default False).
- A @model_validator(mode="after") that refuses express orders with more than 10 items in total.
- Both models refuse unknown keys with model_config = ConfigDict(extra="forbid").

Then call Order.model_validate on a dictionary with several mistakes and print each entry of error.errors() as its location and message. The basic checks here look at the shape of your code; the checklist covers running it.

## Hints

- from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator.
- A field validator is a classmethod: @field_validator("email") above @classmethod, returning the (possibly changed) value or raising ValueError.
- An "after" model validator receives self with every field already parsed, and must return self.

## Explanation

Compare this with A7B.1 and A7B.2: the field rules, the coercion, the paths and the "every error at once" behaviour all come from the class definition. Field constraints cover the common cases declaratively, field validators handle one field's custom rules, and model validators handle rules that involve several fields. extra="forbid" gives the same typo protection as rejecting unknown keys by hand.

## Checklist

- Valid data gives an Order with a lower-cased email
- The invalid dictionary reports every problem, each with its location, such as items.0.quantity
- An express order with 11 items in total is refused by the model validator
- An unknown key such as coupon is refused
