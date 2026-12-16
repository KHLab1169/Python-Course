# Analyse

Answer them with code that reruns from raw data to results.

## Hints

- Structure the code as stages: get_raw() (download or read, never edit), clean(), one function per question, and a main() that writes every output to results/.
- Make cleaning rules explicit constants (MIN_TRIP_SECONDS = 60) and print how many rows each rule removes.
- Prove reproducibility: delete results/, rerun, and check the files are identical. Seed any randomness and pin library versions in requirements.txt.

## Explanation

Each question is a pure function from a clean DataFrame to a result, so it can be tested and reasoned about separately, and main() is the only place that touches files. Cleaning rules are named constants with a printed count, which makes them visible and easy to argue about. Running main() twice and comparing outputs is a concrete check of the 'reruns from raw data' promise; seeded randomness and validated merges are what make it pass.

## Checklist

- Answer them with code that reruns from raw data to results
- Deleting results/ and running main() again gives the same outputs
- The raw data is never edited, and each cleaning rule prints how many rows it removed
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
