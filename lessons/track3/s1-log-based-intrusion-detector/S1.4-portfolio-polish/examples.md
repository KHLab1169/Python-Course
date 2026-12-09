# Examples for S1.4

## Worked example: Fixtures and parametrised tests

tmp_path gives every test its own folder, and parametrize turns one test into several named cases, which is how the end-to-end tests check both sides of a threshold. Timings vary between runs.

## Example 1: End-to-end scenarios as a parametrized test

Each scenario is a realistic log file with the exact alerts it should produce, and the "typo then login" and "noise" cases prove the detector stays quiet when it should. Adding a scenario means one log file and one table row. These tests are also what you point to in an interview.

## Example 2: README opening and CV bullets

The README shows what it does in one sentence, how it works in one diagram, and what it looks like in real output, then admits its limits. The CV bullets name the techniques and a measurable outcome, which is what distinguishes them from "made a security tool".
