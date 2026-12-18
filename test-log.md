# Ride-Hailing Trip Analyzer – Test Log

| Test No. | Test Case | Expected Result | Status |
|---|---|---|---|
| 1 | Upload a valid CSV file | Dataset uploads successfully | Pass |
| 2 | Preview uploaded dataset | All rows and columns are displayed | Pass |
| 3 | Check required columns | All required columns are detected | Pass |
| 4 | Upload CSV with missing columns | Missing columns are reported | pass |
| 5 | Detect zero-distance trips | Zero-distance trip is detected as an outlier | Pass |
| 6 | Calculate average fare per KM | Correct average is displayed | Pass |
| 7 | Calculate cancellation rate | Correct cancellation percentage is displayed | Pass |
| 8 | Display hourly demand chart | Hourly trip chart is displayed | Pass |
| 9 | Generate Groq AI Operations Brief | AI summary is generated | Pass |
| 10 | Download Markdown report | Report downloads successfully | Pass |
| 11 | AI follow-up zone accuracy | Lists all five tied zones correctly | Pass |
| 12 | Ask about unavailable weather information | AI states that information is unavailable without inventing facts | Pass |
| 13 | Ask about unavailable company profit | AI explains that profit cannot be determined from available data | Pass |
| 14 | Ask about future trip predictions | AI does not invent future trip counts | Pass |
| 15 | Ask about worst-performing driver | AI does not invent driver information | Pass |