# Examples for 8.4

## Worked example: Check first, or try and recover

Both styles give the same result here. A warning is a softer signal than an exception: it prints a message on the error stream (so it may appear in red, or in a different place) and the program carries on.

## Example 1: Checking first versus trying first

The `isdigit` check wrongly rejects "-7" and " 8 ", which `int()` accepts. Trying the conversion lets `int()` itself decide, so every case is judged by the same rules that will be used. (The Arabic-Indic digit ٣ counts as a digit and converts to 3.)

## Example 2: Warning about an old function

The warning is shown but the result still comes back, so old code keeps working while its author is told to update. With the "error" filter the same warning becomes an exception, which is how test suites catch uses of deprecated code. The first lines only make warnings print in a simple format for this example.
