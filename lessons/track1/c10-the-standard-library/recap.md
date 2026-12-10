# Recap: The standard library

## Summary

- A module is just a .py file; import runs it once and gives you its names.
- if __name__ == "__main__" keeps test code from running when a module is imported.
- A package is a folder of modules, imported with dotted names.
- dir, help, __doc__ and __file__ let you explore any module from the interpreter.
- The standard library already solves many everyday jobs: arguments and paths, sets and heaps, random numbers, dates, JSON and regular expressions.

## Functions

| Call | What it does |
| --- | --- |
| import module / from module import name | Loads a module and makes its names available. |
| dir(object) | Lists the names an object or module contains. |
| help(object) | Shows the documentation for an object. |
| sys.argv | The list of command-line arguments, starting with the script name. |
| sys.exit([message]) | Stops the program, optionally printing a message. |
| os.getcwd() / os.listdir(path) | The current folder, and the names inside a folder. |
| os.path.join(a, b) | Builds a file path with the right separator. |
| fileinput.input(files) | Reads the lines of several files as one stream. |
| set(), &, \|, - | Makes a set, and finds shared, combined or missing items. |
| heapq.nsmallest(n, items) / nlargest | The n smallest or largest items. |
| collections.deque(maxlen=n) | A list-like queue that is fast at both ends. |
| random.randint(a, b) / random.choice(seq) | A random whole number, or a random item. |
| json.dumps / json.loads / json.dump / json.load | Converts between Python data and JSON text or files. |
| shelve.open(filename) | A dictionary that is saved in a file. |
| re.search / re.findall / re.sub / re.split | Find, collect, replace or split text using a pattern. |
| argparse.ArgumentParser() | Reads command-line arguments and writes help text. |

## Next

So far files have only appeared in passing; the next chapter shows how to open, read and write them properly.
