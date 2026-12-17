
import streamlit as st
import pandas as pd
import os
import json
from pathlib import Path
import plotly.graph_objects as go
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
PROMPTS_DIR = BASE_DIR / "prompts"

st.set_page_config(
    page_title="City Air Quality Report Generator",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 City Air Quality Report Generator")
st.write(
    "Upload air quality data to generate an easy-to-understand report."
)


# 1. AQI Category Function
def get_aqi_category(aqi):
    if 0 <= aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Satisfactory"
    elif aqi <= 200:
        return "Moderate"
    elif aqi <= 300:
        return "Poor"
    elif aqi <= 400:
        return "Very Poor"
    elif aqi <= 500:
        return "Severe"
    else:
        return "Invalid"


# 2. Read Prompt Files
def load_prompt(filename):
    prompt_path = PROMPTS_DIR / filename

    if not prompt_path.exists():
        raise FileNotFoundError(
            f"Prompt file not found: prompts/{filename}"
        )

    prompt_text = prompt_path.read_text(
        encoding="utf-8"
    ).strip()

    if not prompt_text:
        raise ValueError(
            f"The prompt file is empty: prompts/{filename}"
        )

    return prompt_text


# 3. Groq Client
def get_groq_client():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        try:
            api_key = st.secrets["GROQ_API_KEY"]
        except Exception:
            api_key = None

    if not api_key:
        raise ValueError(
            "Groq API key not found. Please configure it in "
            "Streamlit Cloud Secrets."
        )

    return Groq(api_key=api_key)


# 4. Generate Structured JSON Response
def generate_ai_json(client, prompt, max_tokens=2000):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": (
                    "Follow the user's instructions carefully. "
                    "Return only valid JSON. "
                    "Do not include Markdown code fences."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        response_format={"type": "json_object"},
        reasoning_effort="low",
        max_completion_tokens=max_tokens
    )

    if not response.choices:
        raise ValueError("Groq returned no response choices.")

    content = response.choices[0].message.content

    if not content or not content.strip():
        raise ValueError("Groq returned an empty response.")

    try:
        return json.loads(content)
    except json.JSONDecodeError:
        raise ValueError(
            "Groq returned invalid JSON. Please try again."
        )


# 5. CSV Upload
st.header("📁 Upload Air Quality Dataset")

uploaded_file = st.file_uploader(
    "Choose an air quality CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        if df.empty:
            st.error("The uploaded CSV file is empty.")

        else:
            required_columns = [
                "date", "city", "pm25", "pm10", "no2", "aqi"
            ]

            missing_columns = [
                column for column in required_columns
                if column not in df.columns
            ]

            if missing_columns:
                st.error(
                    f"Missing required columns: {missing_columns}"
                )

            else:

                # Validate city names
                if (
                    df["city"].isna().any()
                    or (df["city"].astype(str).str.strip() == "").any()
                ):
                    st.error("City names cannot be empty.")
                    st.stop()

                df["city"] = df["city"].astype(str).str.strip()

                # Validate numeric columns
                numeric_columns = ["pm25", "pm10", "no2", "aqi"]

                for column in numeric_columns:
                    df[column] = pd.to_numeric(
                        df[column],
                        errors="coerce"
                    )

                if df[numeric_columns].isna().any().any():
                    st.error(
                        "Air quality values must be numeric "
                        "and cannot be empty."
                    )
                    st.stop()

                # Validate AQI range
                if ((df["aqi"] < 0) | (df["aqi"] > 500)).any():
                    st.error("AQI values must be between 0 and 500.")
                    st.stop()

                # Validate dates
                df["date"] = pd.to_datetime(
                    df["date"],
                    errors="coerce"
                )

                if df["date"].isna().any():
                    st.error(
                        "Please check the date values in your CSV file."
                    )
                    st.stop()

                st.success("Dataset uploaded successfully!")

                # 6. Dataset Preview
                st.subheader("Dataset Preview")
                st.dataframe(df.head(10), width="stretch")

                st.write("Total records:", len(df))
                st.write("Total cities:", df["city"].nunique())

                # 7. AQI Categories and Weeks
                df["aqi_category"] = df["aqi"].apply(
                    get_aqi_category
                )

                df["week"] = (
                    ((df["date"].dt.day - 1) // 7) + 1
                )

                df["week"] = "Week " + df["week"].astype(str)

                st.subheader("AQI Categories - Weekly Results")

                st.dataframe(
                    df[
                        [
                            "city",
                            "date",
                            "week",
                            "aqi",
                            "aqi_category"
                        ]
                    ],
                    width="stretch"
                )

                # 8. AQI Category Summary
                st.subheader("AQI Category Summary")

                category_order = [
                    "Good",
                    "Satisfactory",
                    "Moderate",
                    "Poor",
                    "Very Poor",
                    "Severe"
                ]

                category_counts = (
                    df["aqi_category"]
                    .value_counts()
                    .reindex(category_order, fill_value=0)
                )

                st.bar_chart(category_counts)

                # 9. City-wise Average AQI
                st.subheader("City-wise Average AQI")

                city_average = (
                    df.groupby("city")["aqi"]
                    .mean()
                    .reset_index(name="average_aqi")
                )

                city_average["average_aqi"] = (
                    city_average["average_aqi"].round(2)
                )

                st.dataframe(city_average, width="stretch")

                # 10. Weekly Average AQI
                st.subheader("Weekly Average AQI")

                weekly_average = (
                    df.groupby(["city", "week"])["aqi"]
                    .mean()
                    .reset_index(name="average_aqi")
                )

                weekly_average["average_aqi"] = (
                    weekly_average["average_aqi"].round(2)
                )

                st.dataframe(weekly_average, width="stretch")

                # 11. Best and Worst AQI Days
                st.subheader("Best and Worst AQI Days")

                daily_data = (
                    df.groupby(["city", "date"])["aqi"]
                    .mean()
                    .reset_index()
                )

                best_days = daily_data.loc[
                    daily_data.groupby("city")["aqi"].idxmin()
                ].copy()

                worst_days = daily_data.loc[
                    daily_data.groupby("city")["aqi"].idxmax()
                ].copy()

                st.write("Best AQI day for each city")
                st.dataframe(best_days, width="stretch")

                st.write("Worst AQI day for each city")
                st.dataframe(worst_days, width="stretch")

                # 12. AQI Trend Line Chart
                st.header("📈 AQI Trend Line Chart")

                selected_city = st.selectbox(
                    "Select a city for the AQI trend",
                    sorted(df["city"].unique()),
                    key="trend_city"
                )

                city_trend = df[
                    df["city"] == selected_city
                ]

                daily_trend = (
                    city_trend.groupby("date")["aqi"]
                    .mean()
                    .reset_index()
                    .sort_values("date")
                )

                fig = go.Figure()

                fig.add_trace(
                    go.Scatter(
                        x=daily_trend["date"],
                        y=daily_trend["aqi"],
                        mode="lines+markers",
                        name="Daily Average AQI",
                        line=dict(color="black", width=3),
                        marker=dict(size=7),
                        hovertemplate=(
                            "Date: %{x|%Y-%m-%d}<br>"
                            "AQI: %{y:.2f}<extra></extra>"
                        )
                    )
                )

                # AQI category colour bands
                bands = [
                    (0, 50, "green", "Good"),
                    (50, 100, "yellow", "Satisfactory"),
                    (100, 200, "orange", "Moderate"),
                    (200, 300, "red", "Poor"),
                    (300, 400, "purple", "Very Poor"),
                    (400, 500, "maroon", "Severe")
                ]

                for lower, upper, colour, label in bands:
                    fig.add_hrect(
                        y0=lower,
                        y1=upper,
                        fillcolor=colour,
                        opacity=0.15,
                        line_width=0,
                        annotation_text=label,
                        annotation_position="top left"
                    )

                fig.update_layout(
                    title=f"Daily AQI Trend - {selected_city}",
                    xaxis_title="Date",
                    yaxis_title="Air Quality Index (AQI)",
                    yaxis=dict(
                        range=[0, 500],
                        dtick=50
                    ),
                    hovermode="x unified",
                    height=600
                )

                st.plotly_chart(fig, width="stretch")

                # 13. AQI Category Reference
                st.subheader("AQI Category Reference")

                category_reference = pd.DataFrame({
                    "AQI Range": [
                        "0–50",
                        "51–100",
                        "101–200",
                        "201–300",
                        "301–400",
                        "401–500"
                    ],
                    "Category": [
                        "Good",
                        "Satisfactory",
                        "Moderate",
                        "Poor",
                        "Very Poor",
                        "Severe"
                    ]
                })

                st.dataframe(
                    category_reference,
                    width="stretch"
                )

                # 14. AI Weekly Report
                st.header("🤖 AI Weekly Air Quality Report")

                city_options = sorted(df["city"].unique())

                week_options = sorted(
                    df["week"].unique(),
                    key=lambda week: int(week.split()[1])
                )

                report_city = st.selectbox(
                    "Choose a city for the AI report",
                    city_options,
                    key="report_city"
                )

                report_week = st.selectbox(
                    "Choose a week",
                    week_options,
                    key="report_week"
                )

                selected_data = df[
                    (df["city"] == report_city)
                    & (df["week"] == report_week)
                ].copy()

                if not selected_data.empty:

                    weekly_aqi = round(
                        selected_data["aqi"].mean(),
                        2
                    )

                    official_category = get_aqi_category(
                        weekly_aqi
                    )

                    st.write("Selected city:", report_city)
                    st.write("Selected week:", report_week)
                    st.metric("Weekly Average AQI", weekly_aqi)

                    st.write(
                        "Official AQI Category:",
                        official_category
                    )

                    if st.button("Generate AI Weekly Report"):

                        try:
                            client = get_groq_client()

                            base_prompt = load_prompt(
                                "weekly_report.txt"
                            )

                            report_data = selected_data[
                                ["date", "pm25", "pm10", "no2", "aqi"]
                            ].copy()

                            report_data["date"] = (
                                report_data["date"]
                                .dt.strftime("%Y-%m-%d")
                            )

                            prompt = f"""
{base_prompt}

Return a JSON object with exactly these fields:
{{
  "aqi_category": "category name",
  "report": "approximately 150-word public-friendly report",
  "precautions": [
    "precaution 1",
    "precaution 2",
    "precaution 3"
  ]
}}

Project information:
City: {report_city}
Week: {report_week}
Weekly average AQI calculated by Pandas: {weekly_aqi}
Official AQI category calculated by Pandas: {official_category}

Daily records:
{report_data.to_dict(orient="records")}

Rules:
- The aqi_category field must exactly equal "{official_category}".
- Do not mention any different AQI category.
- Do not calculate or change statistics.
- Do not invent measurements or facts.
- Give exactly three general health precautions.
- Do not give diagnoses or treatment advice.
- Mention that the dataset may be synthetic.
- Return valid JSON only.
"""

                            with st.spinner(
                                "Generating AI weekly report..."
                            ):
                                ai_result = generate_ai_json(
                                    client,
                                    prompt,
                                    max_tokens=2000
                                )

                            ai_category = ai_result.get("aqi_category")
                            ai_report = ai_result.get("report")
                            precautions = ai_result.get("precautions")

                            # Verify category using Pandas result
                            if ai_category != official_category:
                                st.error(
                                    "AI report rejected! The AQI category "
                                    "does not match the category calculated "
                                    "by Pandas."
                                )

                            elif (
                                not isinstance(ai_report, str)
                                or not ai_report.strip()
                            ):
                                st.error(
                                    "AI returned an empty or invalid report."
                                )

                            elif (
                                not isinstance(precautions, list)
                                or len(precautions) != 3
                                or not all(
                                    isinstance(item, str) and item.strip()
                                    for item in precautions
                                )
                            ):
                                st.error(
                                    "AI report rejected! It must contain "
                                    "exactly three valid precautions."
                                )

                            else:
                                st.success(
                                    "AI AQI category verified by Pandas!"
                                )

                                st.subheader("Generated AI Report")

                                st.write(
                                    "Pandas Verified AQI Category:",
                                    official_category
                                )

                                st.write(ai_report)

                                st.subheader("Health Precautions")

                                for number, precaution in enumerate(
                                    precautions,
                                    start=1
                                ):
                                    st.write(
                                        f"{number}. {precaution}"
                                    )

                                complete_report = (
                                    "WEEKLY AIR QUALITY REPORT\n\n"
                                    + ai_report
                                    + "\n\nAQI CATEGORY: "
                                    + ai_category
                                    + "\n\nHEALTH PRECAUTIONS\n"
                                    + "\n".join(
                                        f"{i}. {item}"
                                        for i, item in enumerate(
                                            precautions,
                                            start=1
                                        )
                                    )
                                )

                                st.download_button(
                                    "Download AI Report",
                                    data=complete_report,
                                    file_name="weekly_air_quality_report.txt",
                                    mime="text/plain"
                                )

                        except Exception as error:
                            st.error(f"Groq AI error: {error}")

                # 15. AI Two-City Comparison
                st.header("🏙️ AI Two-City Comparison")

                if len(city_options) < 2:
                    st.warning(
                        "At least two cities are required for comparison."
                    )

                else:
                    col1, col2 = st.columns(2)

                    with col1:
                        first_city = st.selectbox(
                            "Select the first city",
                            city_options,
                            index=0,
                            key="first_comparison_city"
                        )

                    second_city_options = [
                        city for city in city_options
                        if city != first_city
                    ]

                    with col2:
                        second_city = st.selectbox(
                            "Select the second city",
                            second_city_options,
                            key="second_comparison_city"
                        )

                    first_city_average = round(
                        df[df["city"] == first_city]["aqi"].mean(),
                        2
                    )

                    second_city_average = round(
                        df[df["city"] == second_city]["aqi"].mean(),
                        2
                    )

                    first_category = get_aqi_category(
                        first_city_average
                    )

                    second_category = get_aqi_category(
                        second_city_average
                    )

                    comparison_data = pd.DataFrame({
                        "City": [first_city, second_city],
                        "Average AQI": [
                            first_city_average,
                            second_city_average
                        ],
                        "Official AQI Category": [
                            first_category,
                            second_category
                        ]
                    })

                    st.subheader("Comparison Results")

                    st.dataframe(
                        comparison_data,
                        width="stretch"
                    )

                    if first_city_average < second_city_average:
                        st.info(
                            f"{first_city} has the lower average AQI "
                            f"than {second_city}."
                        )

                    elif second_city_average < first_city_average:
                        st.info(
                            f"{second_city} has the lower average AQI "
                            f"than {first_city}."
                        )

                    else:
                        st.info(
                            "Both cities have the same average AQI."
                        )

                    if st.button("Generate AI City Comparison"):

                        try:
                            client = get_groq_client()

                            base_comparison_prompt = load_prompt(
                                "city_comparison.txt"
                            )

                            comparison_prompt = f"""
{base_comparison_prompt}

Return a JSON object with exactly these fields:
{{
  "city1_category": "category name",
  "city2_category": "category name",
  "comparison": "one simple English paragraph"
}}

City 1: {first_city}
Pandas average AQI: {first_city_average}
Official AQI category: {first_category}

City 2: {second_city}
Pandas average AQI: {second_city_average}
Official AQI category: {second_category}

Rules:
- city1_category must exactly equal "{first_category}".
- city2_category must exactly equal "{second_category}".
- Do not mention any different AQI categories.
- Explain which city has the lower average AQI.
- Do not calculate or change the supplied values.
- Do not invent measurements or facts.
- Mention that the dataset may be synthetic.
- Return valid JSON only.
"""

                            with st.spinner(
                                "Groq AI is comparing the two cities..."
                            ):
                                comparison_result = generate_ai_json(
                                    client,
                                    comparison_prompt,
                                    max_tokens=1000
                                )

                            ai_first_category = comparison_result.get(
                                "city1_category"
                            )

                            ai_second_category = comparison_result.get(
                                "city2_category"
                            )

                            comparison_report = comparison_result.get(
                                "comparison"
                            )

                            # Verify both categories
                            if (
                                ai_first_category != first_category
                                or ai_second_category != second_category
                            ):
                                st.error(
                                    "AI comparison rejected! One or both "
                                    "AQI categories do not match the "
                                    "categories calculated by Pandas."
                                )

                            elif (
                                not isinstance(comparison_report, str)
                                or not comparison_report.strip()
                            ):
                                st.error(
                                    "AI returned an empty or invalid "
                                    "comparison."
                                )

                            else:
                                st.success(
                                    "Both city AQI categories verified "
                                    "by Pandas!"
                                )

                                st.subheader("AI City Comparison")
                                st.write(comparison_report)

                                st.download_button(
                                    "Download City Comparison",
                                    data=(
                                        f"{first_city}: "
                                        f"{first_city_average} "
                                        f"({ai_first_category})\n\n"
                                        f"{second_city}: "
                                        f"{second_city_average} "
                                        f"({ai_second_category})\n\n"
                                        f"{comparison_report}"
                                    ),
                                    file_name="city_comparison.txt",
                                    mime="text/plain"
                                )

                        except Exception as error:
                            st.error(
                                f"Groq comparison error: {error}"
                            )

    except Exception as error:
        st.error(
            f"Unable to process the CSV file: {error}"
        )
