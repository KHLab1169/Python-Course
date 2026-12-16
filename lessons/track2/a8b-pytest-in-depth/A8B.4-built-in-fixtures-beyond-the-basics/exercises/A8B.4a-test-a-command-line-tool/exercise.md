# Test a command-line tool

Write dedupe.py, a tool that reads a text file and prints its lines with duplicates removed, keeping the first of each, in order. Usage: dedupe FILE [--ignore-case]. It exits with 0 on success, 1 when the file is missing (a message on stderr), and 2 for wrong arguments (usage on stderr). It logs at INFO level how many duplicates it removed, and a WARNING when the file is empty.

Give it a main(argv) that returns the exit code, and test every path: output, stderr, exit code and logs. Use tmp_path for files and monkeypatch.chdir so relative paths work.

argv holds the arguments only, without the program name, so the __main__ block calls main(sys.argv[1:]).

## Hints

- argparse calls sys.exit(2) on bad arguments: catch that with pytest.raises(SystemExit) and check exc.value.code, or parse argv yourself and return 2.
- caplog.set_level(logging.INFO, logger="dedupe") captures the INFO record; without it only the warning is captured.
- Check that stdout is empty when there is an error, not just that stderr has a message.

## Explanation

The tests treat the tool as a function from arguments and files to output, logs and an exit code, which is all a user or a shell script can observe. Returning the code from main is what keeps the tests short; only the __main__ block calls sys.exit. Checking that stdout stays clean on errors protects anyone who pipes the output into another program.

## Checklist

- main(argv) returns 0, 1 or 2; only the __main__ block calls sys.exit
- Tests for success, --ignore-case, a missing file, wrong arguments and an empty file
- Each test checks the exit code and both stdout and stderr
- The INFO and WARNING log records are checked with caplog
