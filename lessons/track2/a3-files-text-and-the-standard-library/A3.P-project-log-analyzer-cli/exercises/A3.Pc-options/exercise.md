# Options

Add --since, --level and --json flags, with a README example.

## Hints

- Add --since (parsed with datetime.fromisoformat), --level with choices, and --json as a store_true flag.
- Map level names to numbers, for example DEBUG=10 up to CRITICAL=50, and skip lines below the requested level or before --since.
- Print json.dumps(report, indent=2) when --json is set and the text report otherwise; put a usage example in the module docstring.

## Explanation

argparse can call any one-argument function as type=, so datetime.fromisoformat validates --since for free and gives a clear error for bad input. Filtering happens inside the same single pass, so the tool stays streaming. JSON output makes the tool composable: another program, a dashboard or jq can consume it without scraping text.
