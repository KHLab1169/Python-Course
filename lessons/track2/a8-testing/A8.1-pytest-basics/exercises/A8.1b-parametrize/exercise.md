# Parametrize

Turn repetitive tests into @pytest.mark.parametrize with readable ids.

## Hints

- Find the tests that differ only in their input and expected value. Those become rows of one table.
- @pytest.mark.parametrize takes the argument names, then a list of tuples. The test function receives each name as a parameter.
- Wrap a row in pytest.param(..., id="century-not-leap") to get a readable name in the output, or pass ids= a function that builds one from the value.

## Explanation

Parametrize turns five copies of a test into one test with five cases, and pytest still reports each case separately, so one failing year does not hide the others. Readable ids matter: test_is_leap[century-not-leap] says what failed, test_is_leap[year2-expected2] does not. Keep the assertion logic identical across rows; if a row needs different logic, it belongs in a different test.

## Checklist

- Turn repetitive tests into @pytest.mark.parametrize with readable ids
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
