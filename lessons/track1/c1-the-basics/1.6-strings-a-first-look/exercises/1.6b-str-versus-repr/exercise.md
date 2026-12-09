# str versus repr

Print 'Hello,\nworld!' with print() and with repr(). Then write the Windows path C:\new\table as a raw string and explain what goes wrong without the r.

## Hints

- print() turns \n into a real line break; repr() shows the string the way you would type it in code.
- Try print(repr(s)) so you see repr's result without extra quotes around it.
- In "C:\new\table", Python reads \n as a new line and \t as a tab. Putting r before the opening quote switches that off.

## Explanation

str is the friendly version meant for people, and repr is the precise version meant for programmers, so repr shows the \n escape instead of a line break. Without the r, the path turns into C:, a new line, ew, a tab and able. Raw strings are the usual fix for Windows paths and, later, for regular expressions.
