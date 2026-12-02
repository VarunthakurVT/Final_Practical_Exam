 I am a student. act as a study Instructor. So i have one question and help me to solve                                                              Question Title

P6-Q18: Delhi Air-Quality Forecast via Open-Meteo Air Quality API

Concepts tested: REST API · Pandas (datetime, groupby hour) · pd.cut (AQI bands) · Matplotlib & Exceptions

Real-world scenario: A school in Delhi wants to find hours over the next two days with cleaner air for scheduling outdoor activities.

Part A — Programming Tasks

Task 1 — API Call

Endpoint: https://air-quality-api.open-meteo.com/v1/air-quality
Parameters:
latitude=28.61
longitude=77.21
hourly=pm2_5,pm10
forecast_days=2
timezone=Asia/Kolkata
Must handle timeouts and HTTP errors

Task 2 — Build DataFrame & AQI Bands

Create a DataFrame with a datetime index
Use pd.cut to band PM2.5 into AQI categories:
Band	PM2.5 Range
Good	0–30
Satisfactory	31–60
Moderate	61–90
Poor	91–120
Very Poor	>120

Task 3 — Analysis

Find hours between 08:00 and 17:00 suitable for outdoor play, defined as PM2.5 ≤ 60
Compute the PM2.5/PM10 ratio for each hour

Task 4 — Plotting

Plot PM2.5 and PM10 on the same chart
Add shaded horizontal bands for the AQI categories using plt.axhspan
Fallback JSON (use only if the API/website is unreachable)
json
{
  "hourly": {
    "time": [
      "2026-11-28T06:00", "2026-11-28T09:00", "2026-11-28T12:00",
      "2026-11-28T15:00", "2026-11-28T18:00", "2026-11-28T21:00",
      "2026-11-29T09:00", "2026-11-29T15:00"
    ],
    "pm2_5": [142.0, 118.5, 74.2, 58.9, 96.3, 151.8, 110.4, 55.0],
    "pm10":  [210.0, 180.2, 121.5, 99.0, 150.6, 230.4, 170.0, 92.3]
  }
}
Critical Note

If the API/website cannot be reached during the exam:

Your code must catch requests.exceptions.RequestException
Print a clear message when this happens
Continue running using the fallback JSON data above
Inform the invigilator so your follow-up answers get evaluated against the fallback data instead of live data     


General Instructions
1.Use the data exactly as given, so results are verifiable
2.Use meaningful variable names and comments
3.Run the program and keep the output visible for the evaluator
4.Answer both follow-up questions using your program's actual results (not generic answers)
5.Internet use is restricted to only the URL(s) named in the question
6.Write a  Python 3.14.7 program ; 

then Part B — Follow-up Questions on Your Results

B1. Which daytime hours are suitable for outdoor activities? What are the maximum PM2.5 value and the hour it occurs?

Answer:

B2. Why is the air typically worse late at night and early morning in winter? What does a high PM2.5/PM10 ratio suggest about the pollution source?

Answer:

give me the  answer of this.

output style-
1.first give me the python program code(with suitable comments )  in (the code block with  ) 
  - Python code block — Python 3.14.7
   - One small function per task (4 functions: fetch_data, build_dataframe, analyze, plot).
   - Include a main() guarded by if __name__ == "__main__".
   - Catch requests.exceptions.RequestException AND json decode errors; fall back cleanly.
   - Comment each function's purpose in 1 line.
    - Plain-language explanation of each function (not line-by-line, just logic + why).
    | Band | PM2.5 Range |
|---|---|
| Good | 0–30 |
| Satisfactory | 31–60 |
| Moderate | 61–90 |
| Poor | 91–120 |
| Very Poor | >120 |

2.give me the explanation for the code
3.give me the follow-up question ( must quote the actual numbers your code printed, not generic reasoning.)
 and also give me the correct formatting