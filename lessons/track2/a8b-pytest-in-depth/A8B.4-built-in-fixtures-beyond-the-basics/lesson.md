# Built-in fixtures beyond the basics

Test a command-line program completely: what it prints to stdout and stderr with capsys, what it logs with caplog, and its exit code. Patch a name where it is used rather than where it is defined, and check warnings with pytest.warns.

## Idea

pytest ships fixtures for the things programs do besides returning values. A8.2 used `tmp_path`, `monkeypatch` and `capsys` once each; a command-line tool needs all of them together, plus two more.

**Output: `capsys`.** `capsys.readouterr()` returns what was printed since the last call, as `.out` and `.err`. Check both: errors belong on stderr, so a script piping your output into another program doesn't receive them. (`capfd` does the same at the level of file descriptors, for output from C code or subprocesses.)

**Logs: `caplog`.** Logging isn't printing: messages go to handlers, and by default only warnings and above reach the screen. `caplog` captures the records themselves. `caplog.set_level(logging.INFO)` captures lower levels too; `caplog.records` gives the record objects (`.levelname`, `.getMessage()`), and `caplog.messages` just the texts.

**Exit codes.** A `main()` that calls `sys.exit(2)` raises `SystemExit`. Catch it with `with pytest.raises(SystemExit) as exc:` and check `exc.value.code`. Easier still: let `main(argv)` **return** the code and call `sys.exit(main(sys.argv[1:]))` only under `if __name__ == "__main__":`, so tests call `main([...])` like any function.

**Patch where the name is used.** `monkeypatch.setattr(module, "name", value)` replaces a name in one module. If `report.py` says `from clock import now`, it has its **own** name `now`, bound when it was imported; replacing `clock.now` afterwards changes nothing that `report` sees. Patch `report.now` instead, the name in the module that uses it. (If `report.py` says `import clock` and calls `clock.now()`, then patching `clock.now` works, because the lookup happens on every call.) Better still, pass the dependency in, as A8.3 did with a fake clock, and nothing needs patching.

**Warnings: `pytest.warns`.** `with pytest.warns(DeprecationWarning, match="use load"):` checks that the code warns, just as `pytest.raises` checks errors. Add `-W error::DeprecationWarning` (or `filterwarnings = ["error"]` in the settings) to turn unexpected warnings into failures, so deprecations from your libraries can't pile up unnoticed.

## How

- `out, err = capsys.readouterr()`; check both.
- `caplog.set_level(logging.INFO)`; then `caplog.messages` or `caplog.records`.
- `with pytest.raises(SystemExit) as exc: ...; assert exc.value.code == 2`, or have `main(argv)` return the code.
- `monkeypatch.chdir(tmp_path)`, `monkeypatch.setenv("NAME", "x")`, `monkeypatch.setattr(module, "name", fake)`.
- Patch the module that **uses** the name: `monkeypatch.setattr(report, "now", fake_now)`.
- `with pytest.warns(DeprecationWarning, match="..."):`; `filterwarnings = ["error"]` in the settings.

## Common mistakes

**Patching where the name is defined.** The test sets `clock.now`, the code still calls its own imported `now`, and the test checks the real time. Patch the name in the module that uses it.

**Checking only stdout.** An error message printed to stdout is a bug for anyone piping the output. Check that errors go to stderr and that stdout stays clean.

**Expecting `caplog` to see debug messages without asking.** Records below the logger's level aren't created. Call `caplog.set_level(...)` first.

**Calling `sys.exit` deep inside the code.** Then every test of an error path needs `pytest.raises(SystemExit)`. Raise exceptions inside, and turn them into exit codes once, in `main`.

## Key points

- `capsys` for printed output, both `out` and `err`; `caplog` for log records.
- Return exit codes from `main(argv)`; only the `__main__` block calls `sys.exit`.
- Patch the name where it is used; better, pass dependencies in.
- `pytest.warns` checks warnings; `filterwarnings = ["error"]` makes stray ones fail.
