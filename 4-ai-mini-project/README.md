# AI-16: City Air Quality Report Generator

## 1. Project Overview

The City Air Quality Report Generator is an AI-assisted application developed to analyze air quality data from different cities and generate useful reports.

## 2. Problem Statement

Air quality data contains multiple pollutants and measurements. Understanding and comparing this data manually can be difficult. This project helps users analyze city air quality information and generate easy-to-understand reports.

## 3. Solution

The application uses Python, Streamlit, Pandas and Generative AI to:

- Read city air quality data from a CSV file.
- Validate uploaded data.
- Display air quality information.
- Categorize AQI values.
- Calculate weekly average AQI.
- Compare different cities.
- Generate AI-assisted weekly reports.
- Help users understand air quality trends.

## 4. Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- Generative AI
- Plotly
- CSV Dataset
- GitHub

## 5. Project Workflow

1. Upload the air quality CSV dataset.
2. The application validates the uploaded data.
3. Pandas reads and processes the data.
4. Users explore air quality measurements, charts and weekly summaries.
5. Users select cities for comparison.
6. The AI component generates reports using the available data.
7. Users review and download the generated reports.

## 5.1 Prompts Used

The application uses two prompt templates:

1. `weekly_report.txt` – Generates structured weekly air quality reports.
2. `city_comparison.txt` – Generates comparisons between two selected cities.

These prompts guide the AI to generate useful explanations based on the uploaded dataset.

The prompt files are available in the `prompts` folder.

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

The project includes a sample dataset containing 210 records.

## 7. Sample Output

The application displays:

- Air quality information for selected cities.
- AQI categories and visualizations.
- Weekly average AQI summaries.
- Best and worst air quality days.
- AI-generated weekly reports.
- AI-assisted comparisons between two cities.

Users can review and download generated reports.

## 8. Testing

The application was tested using multiple input cases.

- Total test cases documented: 10.
- Tests include missing columns, empty CSV files, invalid AQI values, non-numeric values, empty city names and invalid dates.
- AI weekly report generation and city comparison were also tested.

Detailed test results and observations are available in `test-log.md` in this portfolio repository.

## 9. Failure Observations

During testing, invalid or incomplete CSV inputs were identified.

Examples include:

- Missing required columns.
- Empty CSV files.
- AQI values outside the accepted range.
- Invalid date formats.
- Missing city names or numeric values.

The application uses validation checks to identify these problems and display appropriate error messages.

AI-generated reports may also require manual review to ensure that the explanations accurately represent the uploaded data.

## 10. Improvement and Retesting

The weekly report prompt was improved to produce more structured and useful reports.

The improved prompt was tested again to evaluate the generated output.

The application also includes input validation to handle incorrect or incomplete datasets more effectively.

## 11. Responsible AI

- AI-generated reports should be checked for accuracy.
- Missing data should not be treated as real measurements.
- AI should not invent pollutant values or statistics.
- API keys should be kept private.
- Uploaded data should be handled responsibly.
- AI-generated information should be reviewed before making decisions.

## 12. Live Demonstration

[Open City Air Quality Report Generator](https://city-air-quality-report-generator-bnexyfyv5aardq8mrhjwye.streamlit.app/)

## 13. Source Code

[View the GitHub Project Repository](https://github.com/ruvanthika-ak/City-Air-Quality-Report-Generator)

## 14. Project Files

- `app.py` – Main Streamlit application.
- `generate_data.py` – Generates the sample dataset.
- `requirements.txt` – Required Python packages.
- `.env.example` – Example environment configuration.
- `data/air_quality.csv` – Sample air quality dataset.
- `prompts/weekly_report.txt` – Weekly report prompt.
- `prompts/city_comparison.txt` – City comparison prompt.
- `test-log.md` – Testing evidence.

## 15. Conclusion

This project demonstrates how Generative AI can be combined with Python and data analysis to create a useful application for understanding city air quality information.

Through this project, I learned about prompt engineering, data validation, AI-assisted application development, testing and responsible use of Generative AI.
