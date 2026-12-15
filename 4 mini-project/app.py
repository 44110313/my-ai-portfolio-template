import streamlit as st
import pandas as pd
import plotly.express as px
import json
import math
import os
import re
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

if groq_api_key:
    client = Groq(api_key=groq_api_key)
else:
    client = None

# Page Configuration
st.set_page_config(
    page_title="Household Energy Usage Advisor",
    page_icon="⚡",
    layout="wide"
)

st.markdown("""
<style>
    :root {
        --cream: #F5F1E8;
        --sage: #A3B18A;
        --forest: #344E41;
        --ivory: #FFFDF7;
        --charcoal: #2F3A34;
        --muted: #68766D;
        --border: #DDE1D4;
    }

    .stApp {
        background: var(--cream);
        color: var(--charcoal);
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stSidebar"] {
        background: #EBE7DA;
        border-right: 1px solid var(--border);
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: var(--charcoal);
    }

    .block-container {
        max-width: 1180px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3 {
        color: var(--forest) !important;
        letter-spacing: 0;
    }

    h1 {
        font-weight: 700;
    }

    h2 {
        margin-top: 0.6rem !important;
        margin-bottom: 0.8rem !important;
        font-size: 1.55rem !important;
    }

    h3 {
        font-size: 1.15rem !important;
    }

    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li {
        color: var(--charcoal);
    }

    [data-testid="stMetric"] {
        background: var(--ivory);
        border: 1px solid var(--border);
        border-radius: 8px;
        padding: 18px 20px;
        box-shadow: 0 4px 14px rgba(52, 78, 65, 0.06);
    }

    [data-testid="stMetricLabel"] {
        color: var(--muted);
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: var(--forest);
    }

    [data-testid="stFileUploader"] section {
        background: var(--ivory);
        border: 1px dashed #9DAA91;
        border-radius: 8px;
    }

    [data-testid="stFileUploader"] section:hover {
        border-color: var(--forest);
        background: #FAF8F1;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid var(--border);
        border-radius: 8px;
        overflow: hidden;
        background: var(--ivory);
        box-shadow: 0 3px 12px rgba(52, 78, 65, 0.05);
    }

    .stButton > button,
    [data-testid="stFormSubmitButton"] > button {
        background: var(--sage);
        color: var(--forest);
        border: 1px solid #8F9D78;
        border-radius: 7px;
        padding: 0.55rem 1rem;
        font-weight: 650;
        box-shadow: 0 2px 7px rgba(52, 78, 65, 0.08);
        transition: background 160ms ease, border-color 160ms ease, transform 160ms ease;
    }

    .stButton > button:hover,
    [data-testid="stFormSubmitButton"] > button:hover {
        background: #94A47A;
        color: #24372C;
        border-color: var(--forest);
        transform: translateY(-1px);
    }

    .stButton > button:active,
    [data-testid="stFormSubmitButton"] > button:active {
        transform: translateY(0);
    }

    .stTextInput input,
    .stSelectbox > div > div,
    [data-testid="stTextInput"] input {
        background: var(--ivory);
        color: var(--charcoal);
        border: 1px solid var(--border);
        border-radius: 7px;
    }

    .stTextInput input:focus,
    [data-testid="stTextInput"] input:focus {
        border-color: var(--sage);
        box-shadow: 0 0 0 1px var(--sage);
    }

    [data-testid="stAlert"] {
        background: var(--ivory);
        border: 1px solid var(--border);
        border-radius: 8px;
    }

    [data-testid="stPlotlyChart"] {
        background: var(--ivory);
        border: 1px solid var(--border);
        border-radius: 8px;
        padding: 8px;
        box-shadow: 0 4px 14px rgba(52, 78, 65, 0.05);
    }

    hr {
        border-color: var(--border);
    }

    [data-testid="stCaptionContainer"] {
        color: var(--muted);
    }

    @media (max-width: 768px) {
        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        [data-testid="stMetric"] {
            padding: 14px;
        }

        h1 {
            font-size: 1.8rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# Title
st.title("⚡ Household Energy Usage Advisor")
st.write("Analyze electricity usage and discover ways to save energy.")

st.divider()

# Sidebar
st.sidebar.title("Navigation")
st.sidebar.info("Upload your electricity usage data.")

# CSV Upload
st.header("📂 Upload Energy Usage Data")

uploaded_file = st.file_uploader(
    "Upload your energy_usage.csv file",
    type=["csv"]
)

required_columns = [
    "date",
    "house_id",
    "kwh_used",
    "ac_hours",
    "occupants",
    "avg_temp_c"
]

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        if df.empty:
            st.error("The uploaded CSV is empty.")

        elif not all(col in df.columns for col in required_columns):
            st.error("Invalid CSV. Required columns are missing.")

        else:
            df["date"] = pd.to_datetime(df["date"], errors="coerce")
            df["kwh_used"] = pd.to_numeric(
                df["kwh_used"], errors="coerce"
            )

            df = df.dropna(subset=["date", "kwh_used"])

            if df.empty:
                st.error("No valid date or usage values found.")

            else:
                st.success("CSV uploaded successfully!")

                # Dataset Preview
                st.subheader("📊 Dataset Preview")
                st.dataframe(df, use_container_width=True)

                # Metrics
                total_usage = df["kwh_used"].sum()
                avg_usage = df["kwh_used"].mean()
                peak_usage = df["kwh_used"].max()

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Total Energy Usage",
                    f"{total_usage:.2f} kWh"
                )

                col2.metric(
                    "Average Daily Usage",
                    f"{avg_usage:.2f} kWh"
                )

                col3.metric(
                    "Peak Usage",
                    f"{peak_usage:.2f} kWh"
                )

                st.divider()

                # Daily Usage Chart
                st.subheader("📈 Daily Energy Usage")

                daily_usage = (
                    df.groupby("date")["kwh_used"]
                    .sum()
                    .reset_index()
                )

                daily_chart = px.line(
                    daily_usage,
                    x="date",
                    y="kwh_used",
                    markers=True,
                    title="Daily Electricity Consumption",
                    color_discrete_sequence=["#588157"],
                    template="plotly_white",
                    labels={
                        "date": "Date",
                        "kwh_used": "Energy Usage (kWh)"
                    }
                )
                daily_chart.update_layout(
                    paper_bgcolor="#FFFDF7",
                    plot_bgcolor="#FFFDF7",
                    font={"color": "#344E41"}
                )

                st.plotly_chart(
                    daily_chart,
                    use_container_width=True
                )

                # Peak Usage Days
                st.subheader("🔥 Peak Usage Days")

                peak_days = daily_usage.nlargest(
                    5, "kwh_used"
                )

                st.dataframe(
                    peak_days,
                    use_container_width=True
                )

                # Weekly Usage
                st.subheader("📅 Weekly Energy Usage")

                df["week"] = (
                    df["date"].dt.to_period("W").astype(str)
                )

                weekly_usage = (
                    df.groupby("week")["kwh_used"]
                    .sum()
                    .reset_index()
                )

                weekly_chart = px.bar(
                    weekly_usage,
                    x="week",
                    y="kwh_used",
                    title="Weekly Electricity Consumption",
                    color_discrete_sequence=["#A3B18A"],
                    template="plotly_white",
                    labels={
                        "week": "Week",
                        "kwh_used": "Energy Usage (kWh)"
                    }
                )
                weekly_chart.update_layout(
                    paper_bgcolor="#FFFDF7",
                    plot_bgcolor="#FFFDF7",
                    font={"color": "#344E41"}
                )

                st.plotly_chart(
                    weekly_chart,
                    use_container_width=True
                )

                # Temperature Analysis
                st.subheader("🌡️ Temperature vs Energy Usage")

                temp_chart = px.scatter(
                    df,
                    x="avg_temp_c",
                    y="kwh_used",
                    color="ac_hours",
                    title="Impact of Temperature on Electricity Usage",
                    color_continuous_scale=["#DDE1D4", "#A3B18A", "#588157", "#344E41"],
                    template="plotly_white",
                    labels={
                        "avg_temp_c": "Temperature (°C)",
                        "kwh_used": "Energy Usage (kWh)",
                        "ac_hours": "AC Hours"
                    }
                )
                temp_chart.update_layout(
                    paper_bgcolor="#FFFDF7",
                    plot_bgcolor="#FFFDF7",
                    font={"color": "#344E41"}
                )

                st.plotly_chart(
                    temp_chart,
                    use_container_width=True
                )
                # Electricity Bill Calculator
                st.divider()
                st.subheader("💡 Electricity Bill Calculator")

                def calculate_bill(units):
                    bill = 0

                    if units <= 100:
                        bill = units * 1.50

                    elif units <= 300:
                        bill = (100 * 1.50) + ((units - 100) * 2.50)

                    elif units <= 700:
                        bill = (100 * 1.50) + (200 * 2.50) + ((units - 300) * 4.00)

                    else:
                        bill = (100 * 1.50) + (200 * 2.50) + (400 * 4.00) + ((units - 700) * 6.00)

                    return bill

                def parse_what_if_json(ai_response):
                    """Extract a short explanation from an AI JSON response."""
                    if not isinstance(ai_response, str):
                        raise ValueError("AI returned no text response")

                    cleaned = ai_response.strip()

                    if "```" in cleaned:
                        fence_lines = []
                        inside_fence = False
                        for line in cleaned.splitlines():
                            stripped_line = line.strip()
                            if stripped_line.startswith("```"):
                                inside_fence = not inside_fence
                                continue
                            if inside_fence:
                                fence_lines.append(line)

                        if fence_lines:
                            cleaned = "\n".join(fence_lines).strip()

                    try:
                        result = json.loads(cleaned)
                    except json.JSONDecodeError:
                        first_brace = cleaned.find("{")
                        last_brace = cleaned.rfind("}")
                        if first_brace == -1 or last_brace == -1:
                            raise
                        result = json.loads(cleaned[first_brace:last_brace + 1])

                    if not isinstance(result, dict):
                        raise ValueError("AI response must be a JSON object")

                    reason = result.get("reason", "")
                    if not isinstance(reason, str):
                        reason = str(reason)
                    reason = reason.strip()

                    return {
                        "reason": reason or "No explanation was provided by the AI."
                    }

                df["month"] = df["date"].dt.strftime("%B %Y")

                monthly_usage = (
                    df.groupby("month")["kwh_used"]
                    .sum()
                    .reset_index()
                )

                selected_month = st.selectbox(
                    "Select Month",
                    monthly_usage["month"]
                )

                month_units = monthly_usage[
                    monthly_usage["month"] == selected_month
                ]["kwh_used"].iloc[0]

                estimated_bill = calculate_bill(month_units)

                col1, col2 = st.columns(2)

                col1.metric(
                    "Monthly Energy Usage",
                    f"{month_units:.2f} kWh"
                )

                col2.metric(
                    "Estimated Electricity Bill",
                    f"₹{estimated_bill:.2f}"
                )

                st.caption(
                    "Note: This is an illustrative tariff calculation, "
                    "not an official electricity bill."
                )
                # AI Energy Advisor
                st.divider()
                st.subheader("🤖 AI Energy Advisor")

                if st.button("✨ Analyze My Energy Usage"):

                    if client is None:
                        st.error("Groq API key not found. Check your .env file.")

                    else:
                        with st.spinner("AI is analyzing your energy usage..."):

                            try:
                                total_units = df["kwh_used"].sum()
                                average_units = df["kwh_used"].mean()
                                max_units = df["kwh_used"].max()
                                average_temperature = df["avg_temp_c"].mean()
                                average_ac_hours = df["ac_hours"].mean()

                                prompt = f"""
                                You are a friendly Household Energy Usage Advisor.

                                Analyze the following household electricity data.

                                Total energy usage: {total_units:.2f} kWh
                                Average daily usage: {average_units:.2f} kWh
                                Maximum daily usage: {max_units:.2f} kWh
                                Average temperature: {average_temperature:.2f} °C
                                Average AC usage: {average_ac_hours:.2f} hours

                                Explain:
                                1. The household's energy usage pattern.
                                2. Possible reasons for high electricity usage.
                                3. Five practical energy-saving tips.

                                Use simple language and clear headings.
                                Do not invent facts or calculate electricity bills.
                                """

                                response = client.chat.completions.create(
                                    model="openai/gpt-oss-20b",
                                    messages=[
                                        {
                                            "role": "user",
                                            "content": prompt
                                        }
                                    ],
                                    max_completion_tokens=1000
                                )

                                ai_response = response.choices[0].message.content

                                st.markdown(ai_response)

                            except Exception as e:
                                st.error(f"AI analysis failed: {e}")
                # What-If Savings Simulator
                st.divider()
                st.subheader("💸 What-If Savings Simulator")

                scenario = st.text_input(
                    "What would you like to change?",
                    placeholder="Example: Reduce AC usage by 2 hours daily"
                )

                def is_meaningful_energy_scenario(text):
                    cleaned = text.strip().lower()

                    if not cleaned:
                        return False

                    if not re.search(r"[a-z]", cleaned):
                        return False

                    action_keywords = (
                        "reduce", "save", "switch off", "turn off",
                        "unplug", "replace", "upgrade", "use less",
                        "lower", "decrease", "avoid", "set", "use",
                        "install", "shut down", "efficient"
                    )
                    energy_keywords = (
                        "ac", "air conditioner", "fan", "light", "lights",
                        "bulb", "bulbs", "led", "appliance", "appliances",
                        "heater", "heating", "cooling",
                        "fridge", "refrigerator", "freezer", "washing machine",
                        "washer", "dryer", "tv", "television", "computer",
                        "laptop", "standby", "energy", "electricity",
                        "power", "usage", "consumption"
                    )

                    has_action = any(
                        re.search(rf"\b{re.escape(keyword)}\b", cleaned)
                        for keyword in action_keywords
                    )
                    has_energy_target = any(
                        re.search(rf"\b{re.escape(keyword)}\b", cleaned)
                        for keyword in energy_keywords
                    )

                    return has_action and has_energy_target

                def identify_appliance(text):
                    cleaned = text.lower()
                    appliance_assumptions = {
                        "air conditioner": (1500, "AC"),
                        "ac": (1500, "AC"),
                        "fan": (70, "fan"),
                        "led bulb": (10, "LED bulb"),
                        "led light": (10, "LED bulb"),
                        "bulb": (10, "LED bulb"),
                        "light": (10, "LED light"),
                        "heater": (2000, "heater"),
                        "fridge": (150, "refrigerator"),
                        "refrigerator": (150, "refrigerator"),
                        "washing machine": (500, "washing machine"),
                        "washer": (500, "washing machine"),
                        "tv": (100, "television"),
                        "television": (100, "television"),
                        "computer": (200, "computer")
                    }

                    for keyword, assumption in appliance_assumptions.items():
                        if re.search(rf"\b{re.escape(keyword)}\b", cleaned):
                            return assumption

                    return (100, "general appliance")

                def extract_reduced_hours(text):
                    match = re.search(
                        r"(?:by\s*)?(\d+(?:\.\d+)?)\s*(?:hour|hr)s?(?:\s+per\s+day|\s+daily)?",
                        text.lower()
                    )
                    if match:
                        return max(0.0, float(match.group(1)))
                    return None

                if st.button("Calculate Potential Savings"):

                    if client is None:
                        st.error("Groq API key not found.")

                    elif not is_meaningful_energy_scenario(scenario):
                        st.warning("Please enter a meaningful energy-saving action.")

                    else:
                        try:
                            with st.spinner("Analyzing your scenario..."):

                                prompt = f"""
                                User scenario: {scenario}

                                Return only one valid JSON object:
                                {{
                                    "reason": "Short reason"
                                }}

                                reason must be 15 words or fewer.
                                Do not use Markdown code fences.
                                Do not calculate bills, kWh savings, or percentages.
                                """

                                response = client.chat.completions.create(
                                    model="openai/gpt-oss-20b",
                                    messages=[
                                        {
                                            "role": "user",
                                            "content": prompt
                                        }
                                    ],
                                    max_completion_tokens=600,
                                    response_format={"type": "json_object"}
                                )

                                ai_json = response.choices[0].message.content

                                result = parse_what_if_json(ai_json)

                                wattage, appliance_name = identify_appliance(scenario)
                                reduced_hours = extract_reduced_hours(scenario)

                                if reduced_hours is None:
                                    reduced_hours = {
                                        "AC": 1.0,
                                        "fan": 2.0,
                                        "LED light": 2.0,
                                        "LED bulb": 2.0,
                                        "heater": 1.0,
                                        "refrigerator": 1.0,
                                        "washing machine": 1.0,
                                        "television": 2.0,
                                        "computer": 2.0,
                                        "general appliance": 1.0
                                    }.get(appliance_name, 1.0)

                                monthly_kwh_savings = (
                                    wattage * reduced_hours * 30 / 1000
                                )
                                reduced_units = max(
                                    0.0,
                                    month_units - monthly_kwh_savings
                                )

                                original_bill = calculate_bill(month_units)

                                new_bill = calculate_bill(reduced_units)

                                savings = original_bill - new_bill

                                st.success("What-If Analysis Completed!")

                                st.write(
                                    "AI Explanation:",
                                    result["reason"]
                                )

                                col1, col2, col3 = st.columns(3)

                                col1.metric(
                                    "Original Bill",
                                    f"₹{original_bill:.2f}"
                                )

                                col2.metric(
                                    "Estimated New Bill",
                                    f"₹{new_bill:.2f}"
                                )

                                col3.metric(
                                    "Potential Savings",
                                    f"₹{savings:.2f}"
                                )

                                st.caption(
                                    f"Assumption: {appliance_name.title()} power is "
                                    f"approximately {wattage}W. This is an estimate because "
                                    "the CSV does not contain appliance-level consumption."
                                )
                                st.write(
                                    f"Estimated monthly kWh savings: "
                                    f"{monthly_kwh_savings:.2f} kWh "
                                    f"({reduced_hours:.1f} hours reduced per day)"
                                )

                        except json.JSONDecodeError:
                            st.error(
                                "AI returned invalid JSON. Please try again."
                            )

                        except ValueError as e:
                            st.error(
                                f"Invalid AI response: {e}. Please try again."
                            )

                        except Exception as e:
                            st.error(
                                f"What-If analysis failed: {e}"
                            )

    except Exception as e:
        st.error(f"An error occurred: {e}")

else:
    st.info("Please upload a CSV file to begin analysis.")
