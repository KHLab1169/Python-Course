# Test the rubric

Apply it to three scripts you wrote earlier and measure.

## Hints

- Pick three earlier scripts with different profiles: one that mostly waits (an API client), one that mostly computes (prime counting), and one you are unsure about (the log analyzer).
- Write down the rubric's prediction for each before measuring, then run each workload sequentially, with threads and with processes.
- Compare predictions with results and note any surprise. Make each worker's task large enough that start-up and pickling costs do not dominate.

## Explanation

Writing the prediction down first is what makes this a test of the rubric rather than a benchmark. The waiting workload and the computing workload behave as predicted. The log parser shows that a label like CPU-bound depends on the exact code: the stand-in builds lines in memory, while a real analyzer reading from disk spends much of its time waiting. Times vary by machine.

## Checklist

- Apply it to three scripts you wrote earlier and measure
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
