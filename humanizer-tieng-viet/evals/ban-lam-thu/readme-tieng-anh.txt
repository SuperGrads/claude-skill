=====
# alarm-grouper

alarm-grouper groups the lines of an alarm log by tag and time window, so you can read a long log as a short list. It takes CSV and XLSX files. The window is 30 seconds unless you change it, and a log of 4,000 lines takes 2 seconds.

## Installation

```
pip install -r requirements.txt
python group.py alarms.csv --window 30
```

## Limitations

It does not read PDF exports.
=====
