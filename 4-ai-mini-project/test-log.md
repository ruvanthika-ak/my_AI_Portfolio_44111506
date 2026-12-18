
# Project Testing Log

Project: City Air Quality Report Generator

| Test No. | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | AI Weekly Report | Generate weekly report and 3 precautions | Generated successfully | PASS |
| 2 | AI City Comparison | Generate comparison between two cities | Generated successfully | PASS |
| 3 | Missing CSV Columns | Show missing required columns | Correctly displayed missing columns | PASS |
| 4 | Empty CSV File | Handle empty file without crashing | Displayed CSV parsing error | PASS |
| 5 | AQI above 500 | Reject invalid AQI values | Displayed AQI values must be between 0 and 500 | PASS |
| 6 | Non-numeric AQI | Reject text in numeric AQI column | Displayed numeric validation error | PASS |
| 7 | Missing city name | Reject empty city names | Displayed city name validation error | PASS |
| 8 | Missing date | Reject rows with empty dates | Displayed date validation error | PASS |
| 9 | Invalid date format | Reject dates not in YYYY-MM-DD format | Displayed date validation error | PASS |
| 10 | Missing numeric value | Reject empty air-quality values | Displayed numeric validation error | PASS |


## Prompt Improvement and Retesting

**Original prompt:** Asked the AI to provide exactly three practical health precautions.

**Improvement:** Added an instruction to make the three precautions short, clear, and easy for the general public to understand.

**Retest result:** Generated the AI weekly report successfully. It displayed exactly three health precautions.

**Status:** PASS
