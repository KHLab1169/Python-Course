# Practice: Version bumps and wheel names

Releasing a package means choosing the next version number and building a wheel whose file name follows a fixed pattern.

Specification:
- bump(version, part) takes a version of the form MAJOR.MINOR.PATCH (three non-negative whole numbers) and part, one of "major", "minor" or "patch", and returns the next version: a major bump resets minor and patch to 0, a minor bump resets patch. Anything else raises ValueError.
- wheel_name(name, version) returns the file name of a pure-Python wheel: the name with every run of "-", "_" and "." replaced by a single "_" and lower-cased, then "-", the version, and "-py3-none-any.whl".

Examples:
- bump("1.4.2", "minor") returns "1.5.0"
- bump("1.4.2", "major") returns "2.0.0"
- wheel_name("Tea-Timer", "1.5.0") returns "tea_timer-1.5.0-py3-none-any.whl"

## Hints

- Split on "." and check there are exactly three pieces, each made only of digits (str.isdecimal(): str.isdigit() also accepts characters such as ², which int() refuses), before converting with int.
- A major bump gives f"{major + 1}.0.0"; a minor bump resets only the patch.
- For the wheel name, walk the lower-cased name and write one _ for each run of -, _ and . characters.

## Explanation

Semantic versioning tells users what to expect: a patch release fixes bugs, a minor one adds features without breaking anything, a major one may break existing code, so the lower numbers reset. Comparing versions as text goes wrong for the same reason this exercise tests 0.9.9 → 0.9.10: as text, "0.9.10" sorts before "0.9.9". Wheel names follow the binary distribution format, where the name is normalised so that Tea-Timer, tea_timer and tea.timer are recognised as the same project.
