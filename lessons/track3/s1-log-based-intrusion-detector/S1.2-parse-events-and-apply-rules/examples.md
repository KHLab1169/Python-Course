# Examples for S1.2

## Worked example: A sliding window with collections.deque

New events go on the right and anything older than the window falls off the left, so each check costs almost nothing. The alert fires once, when the count reaches the threshold, not on every later event.

## Example 1: A sliding-window rule with a cooldown

The fast attacker triggered one alert at the fifth failure; the sixth and seventh were suppressed by the cooldown. The slow IP never had five failures inside any 60-second window, so it never fired. After the cooldown, a new burst raised a fresh alert.

## Example 2: Parsing with the missing year, and thresholds from TOML

A typo in the configuration is caught at start-up with a message naming the section and key, instead of the detector silently never firing. The parser supplies the year that syslog omits, and moves December lines found in a January file back one year.
