# Calendar comparisons for year-over-year reporting

[CompareDatePrevYearDate.py](CompareDatePrevYearDate.py) matches the same weekday occurrence in the same month one year earlier. Run it with Python and pandas.

For example, Thursday 19 December 2024 maps to Thursday 21 December 2023. Both are third Thursdays. A fifth weekday with no equivalent returns `NaT`. Track these missing matches before aggregating sales.

This approach controls for weekday position. Check moving holidays and promotional calendars separately.
