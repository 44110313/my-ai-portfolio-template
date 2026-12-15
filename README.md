# Household Energy Usage Advisor ⚡

## Project Overview
The Household Energy Usage Advisor is an AI-powered application that helps users understand their household electricity consumption. It analyzes energy usage data, identifies usage patterns, estimates electricity bills, and provides practical energy-saving suggestions.
Live Demo [Click here to use the Household Energy Usage Advisor] (https://household-energy-advisor-pappxmxf7zcu87px3ajvvkz.streamlit.app/)
## Features
- Upload household energy usage data through a CSV file.
- Validate and preview uploaded data.
- Analyze daily, weekly, and monthly electricity consumption.
- Identify peak energy usage days.
- Visualize energy consumption using interactive charts.
- Estimate electricity bills using a predefined slab tariff.
- AI-powered energy usage analysis and personalized saving tips.
- What-If Simulator to estimate potential energy and bill savings.

## Technologies Used
- Python
- Streamlit
- Pandas
- Plotly
- Groq API
- Generative AI

## Project Structure
```text
household-energy-advisor/
├── app.py
├── requirements.txt
├── README.md
├── test-log.md
├── .env.example
├── data/
│   └── energy_usage.csv
└── prompts/
    ├── energy_analysis_prompt.txt
    └── what_if_prompt.txt
```

## How to Run the Project

1. Clone or download the repository.
2. Install the required dependencies:

   `pip install -r requirements.txt`

3. Create a `.env` file and add your Groq API key:

   `GROQ_API_KEY=your_groq_api_key_here`

4. Run the application:

   `streamlit run app.py`

5. Open the local URL displayed in the terminal.
6. Live Demo [Click here to use the Household Energy Usage Advisor] (https://household-energy-advisor-pappxmxf7zcu87px3ajvvkz.streamlit.app/)

## AI Integration
The Groq API is used to analyze household energy usage patterns and generate practical energy-saving recommendations.

The AI estimates a possible usage reduction percentage for the What-If Simulator. Electricity bill calculations are performed by Python using the predefined tariff function.

## Responsible AI
- AI recommendations are estimates and may not guarantee actual savings.
- Electricity bill calculations are handled by code, not AI.
- API keys are stored securely in environment variables.
- The application avoids sending unnecessary data to the AI model.

## Future Improvements
- Integration with real-time smart meter data.
- Support for official electricity tariff rates.
- More detailed appliance-level energy analysis.
- Improved personalized recommendations.

## Conclusion
The Household Energy Usage Advisor combines data analytics and Generative AI to help users understand electricity usage and make informed energy-saving decisions.
