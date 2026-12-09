# Gratitude Log

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Made by Shabd Vyas](https://img.shields.io/badge/Made%20by-Shabd%20Vyas-orange)

A simple command-line tool to record what you are grateful for each day, and look back at the good things. All data is saved locally in JSON.

## Features

- Log one gratitude at a time — aim for a few each day
- Entries grouped by date when listing
- Statistics: total gratitudes, days logged, average per day, current streak, and your most mentioned words
- JSON persistence — your data stays on your own machine
- Built-in `--demo` mode with sample data (no setup needed)

## How to Run

```bash
python3 gratitude_log.py add "My family supporting my studies"
python3 gratitude_log.py list
python3 gratitude_log.py stats
python3 gratitude_log.py demo
```

Use `--data <file.json>` to store entries in a different file.

## Example Output

```
$ python3 gratitude_log.py demo
=== Gratitude Log demo ===
2026-12-03:
  - My family supporting my studies
  - A sunny morning walk
2026-12-04:
  - My teacher explaining a hard topic patiently
  - Good food at home
2026-12-05:
  - Finishing my coding project
  - My friends cheering me up

Total gratitudes logged: 6
Days logged: 3
Average per day: 2.0
Current streak: 0 day(s)
Most mentioned words: {'family': 1, 'supporting': 1, 'studies': 1, 'sunny': 1, 'morning': 1}
```

## Author

**Shabd Vyas**
