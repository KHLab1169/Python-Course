# Examples for P4.3

## Worked example: Anything with the right method will do

announce never asks what kind of object it has; it only needs a show method. This is how the news agent can send headlines to a terminal, a file or anything else you write later.

## Example 1: Sources, destinations and an agent

The agent knows nothing about where items come from or how they are shown. Both destinations got the same filtered items, and adding, say, an email destination would be one more small class.

## Example 2: Removing duplicates that several feeds carry

Two feeds linked to the same story with slightly different addresses. Normalising the link (lower case, no trailing slash) before comparing catches the duplicate, and the generator keeps the first copy it saw.
