# Examples for A1.1

## Worked example: A first script

In the REPL a bare expression echoes its value; in a script only print() produces output. type() tells you what kind of object a value is.

## Example 1: Reading command-line arguments

The first item of `sys.argv` is always the script name. The usage message goes to standard error and the function returns a non-zero code, the convention for "something was wrong" that shells and CI tools check. In a real script you would finish with `sys.exit(main(sys.argv))`.

## Example 2: The REPL as a calculator and explorer

`_` holds the previous result, so you can refine a calculation step by step. `dir` lists what an object can do. The last line fails, and the traceback's final line, a ValueError naming the bad text, tells you exactly why.
