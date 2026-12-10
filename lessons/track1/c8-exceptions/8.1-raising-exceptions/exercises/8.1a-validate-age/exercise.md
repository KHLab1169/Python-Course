# Validate age

Write set_age(age) that raises ValueError for negative ages and TypeError when age is not an int.

## Hints

- Check the type first with isinstance(age, int), then check the value.
- raise TypeError("...") and raise ValueError("...") stop the function immediately with your message.
- If both checks pass, return the age. Put a helpful value in each message, such as the type name or the bad number.

## Explanation

TypeError means the value is the wrong kind of thing; ValueError means it is the right kind but an unacceptable value. Raising early, with a clear message, saves whoever calls the function from a confusing failure later. One surprise: isinstance(True, int) is True, because True and False are a kind of int; add a check for bool if that matters to you.
