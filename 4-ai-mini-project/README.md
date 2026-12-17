# AI-16: City Air Quality Report Generator

## 1. Project Overview

The City Air Quality Report Generator is an AI-assisted application developed to analyze air quality data from different cities and generate useful reports.

## 2. Problem Statement

Air quality data contains multiple pollutants and measurements. Understanding and comparing this data manually can be difficult. This project helps users analyze city air quality information and generate easy-to-understand reports.

## 3. Solution

The application uses Python, Streamlit and Generative AI to:

- Read city air quality data from a CSV file.
- Display air quality information.
- Compare different cities.
- Generate AI-assisted weekly reports.
- Help users understand the data.

## 4. Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- Generative AI
- CSV Dataset
- GitHub

## 5. Project Workflow

1. Upload the air quality CSV dataset.
2. The application reads and processes the data.
3. Users explore air quality measurements.
4. The AI component generates a report using the available data.
5. Users review the generated report.

## 6. Sample Input

The dataset contains the following columns:

- date
- city
- pm25
- pm10
- no2
- aqi

Example:

| Date | City | PM2.5 | PM10 | NO2 | AQI |
|---|---|---:|---:|---:|---:|
| 2026-01-01 | Chennai | 145 | 25 | 36 | 58 |

## 7. Sample Output

The application displays air quality data and generates reports describing the available measurements and city comparisons.

## 8. Testing

The application was tested using multiple input cases.

- Total test cases: 10
- Test results and observations: Refer to the `test-log.md` file in the original project repository.

## 9. Improvement

The weekly report prompt was improved to produce more structured and useful reports. The improved prompt was tested again to evaluate the result.

## 10. Responsible AI

- AI-generated reports should be checked for accuracy.
- Missing data should not be treated as real measurements.
- API keys should be kept private.
- AI-generated information should be reviewed before making decisions.

## 11. Live Demonstration

[Open City Air Quality Report Generator](https://city-air-quality-report-generator-bnexyfyv5aardq8mrhjwye.streamlit.app/)

## 12. Source Code

[View the GitHub Project Repository](https://github.com/ruvanthika-ak/City-Air-Quality-Report-Generator)

## 13. Conclusion

This project demonstrates how Generative AI can be combined with Python and data analysis to create a useful application for understanding city air quality information.
