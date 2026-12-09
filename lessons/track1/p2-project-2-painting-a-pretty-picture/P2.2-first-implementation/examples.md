# Examples for P2.2

## Worked example: Turning date strings into real dates

strptime reads text using a pattern (%Y year, %m month, %d day). Real dates can be subtracted and plotted on a time axis with sensible spacing, which plain strings cannot.

## Example 1: A labelled chart with two series

Real `date` objects give a proper time axis. The dashed moving average smooths out the up-and-down days. One figure is saved twice, as PNG and PDF; the printed list confirms both files exist.

## Example 2: Turning date strings into dates

Once they are dates, the gaps between them are real: a time axis would leave space for the missing days, which a list of text labels would not.
