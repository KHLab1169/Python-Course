# Examples for A8.1

## Worked example: Plain asserts and pytest.raises

pytest finds functions named test_* and shows the values on both sides when an assert fails. pytest.raises checks both the exception type and, with match, its message. Run times vary.

## Example 1: A test file run by pytest, with one failure

pytest found four tests: three from the parametrized table and one for the error. The accented title failed, and the report shows exactly which case, the expected and actual strings, and the line. One table row failing does not hide the others, which is why parametrize beats a loop. (Timings and file paths were trimmed so the output is stable.)

## Example 2: What assert rewriting shows you

A plain `assert ==` on two dictionaries produced a precise explanation: which keys match, which key differs, and a line-by-line diff pointing at the exact list item that changed. No special assertion method was needed; pytest rewrote the assert before running it.
