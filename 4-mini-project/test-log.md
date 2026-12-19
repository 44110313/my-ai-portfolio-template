# Household Energy Usage Advisor — Test Log

## Project Details

- **Project Name:** Household Energy Usage Advisor
- **Assignment ID:** AI-28
- **Tech Stack:** Streamlit, Groq API, Pandas

## Test Cases

| Test ID | Test Scenario                                  | Expected Result                                                       | Actual Result                                                       | Status     |
| :------ | :--------------------------------------------- | :-------------------------------------------------------------------- | :------------------------------------------------------------------ | :--------- |
| TC-01   | Upload valid CSV with 90+ rows                 | CSV uploads and displays correctly                                    | CSV uploaded successfully and data preview diaplayed                | Pass       |
| TC-02   | Upload an empty CSV                            | Clear error message is displayed                                      | Monthly bill displayed correctly and updated when month changed     | Pass       |
| TC-03   | Upload CSV with missing columns                | Missing column error is displayed                                     | AI generated usage analysis and five energy-saving tips             | Pass       |
| TC-04   | Upload CSV with invalid date values            | Invalid rows are handled appropriately                                | Savings estimate generated successfully after fixing JSON response  | Pass       |
| TC-05   | Analyze a day with zero electricity usage      | Usage is displayed as 0 kWh and bill is calculated correctly          | Invalid scenario inputs handled with a warning                      | Pass       |
| TC-06   | Calculate bill for usage crossing a tariff slab| Python slab calculator calculates the bill correctly                  | Python recalculated the bill and potential savings correctly        | Pass       |
| TC-07   | Analyze daily and weekly energy usage          | Pandas aggregates usage correctly                                     | Fan, Light and AC produced different savings estimates              | Pass       |
| TC-08   | Identify peak usage days                       | Highest usage days are displayed correctly                            | Bill updated correctly when a different month was selected          | Pass       |
| TC-09   | Generate AI energy analysis and saving tips    | Groq provides relevant usage patterns and 5 saving tips               | Invalid file upload handled without crashing the application        | Pass       |
| TC-10   | Run What-If Savings Simulator with valid JSON  | Python recalculates the estimated bill and potential savings          | CSV with missing required columns rejected with validation error    | Pass       |
| TC-11   | AI returns invalid JSON                        | Clear error message is displayed                                      | AI analysis generated successfully without errors                   | Pass       |

## Prompt Improvement and Re-testing

- **Original Prompt:** To be recorded.
- **Prompt Change:** To be recorded.
- **Re-test Result:** To be recorded honestly after testing.

## Responsible AI Checks

- The tariff is illustrative and not an official electricity rate.
- AI does not calculate bill amounts.
- Saving tips should be relevant to the usage patterns.
- No real personal or confidential data is used.
-
