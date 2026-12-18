Ride-Hailing Trip Analyzer – AI-50

1. Project Overview

The Ride-Hailing Trip Analyzer is a Python-based application designed to analyze ride-hailing trip data and generate useful operational insights using AI.

The application uses Streamlit for the user interface, Pandas for data analysis, Plotly for visualization, and Groq AI for generating summaries and answering questions.

2. Technologies Used

* Python
* Streamlit
* Pandas
* Plotly
* Groq AI
* VS Code

3. Main Features

* Upload CSV trip datasets.
* Preview uploaded datasets.
* Validate required columns.
* Detect zero-distance and high fare-per-kilometer outliers.
* Analyze trips by hour and pickup zone.
* Calculate average fare per kilometer.
* Calculate cancellation rate.
* Calculate low-rating share.
* Display interactive charts and heatmaps.
* Generate AI-based operational summaries.
* Ask AI follow-up questions.
* Download analysis reports in Markdown format.

4. AI Workflow

The application uses the Groq API with the model openai/gpt-oss-120b.

The AI receives computed trip-analysis information and generates operational insights.

The AI follow-up feature answers questions using the supplied trip-analysis data.

5. Responsible AI

The project includes instructions to:

* Avoid inventing facts or numbers.
* Use only the supplied trip-analysis data.
* Clearly identify unavailable information.
* Avoid unsupported future predictions.
* Use pickup-zone names exactly as provided in the dataset.

6. Testing

The application has been tested for:

* CSV upload and validation.
* Missing-column detection.
* Outlier detection.
* Manual calculation verification.
* Chart generation.
* AI operations brief generation.
* AI follow-up questions.
* Markdown report download.
* Responsible AI behaviour.

A separate test-log.md file records the test cases and their results.

7. How to Run the Project

1. Install Python.
2. Install the required libraries.
3. Configure the Groq API key in .streamlit/secrets.toml.
4. Open the project folder in the terminal.
5. Run:

python -m streamlit run app.py

8. Dataset

The application accepts CSV files containing trip information such as pickup zone, drop zone, start time, distance, fare, rating, and cancellation status.

Add the original dataset source here before publishing the project.

9. Future Improvements

* Use a larger real-world trip dataset.
* Improve AI-generated operational recommendations.
* Add more data visualizations.
* Deploy the application online.

10. Project Status

Development and testing are in progress.
## Live Demo

Streamlit App: https://ride-hailing-trip-analyzer-dfcbbodaldntr22977u59z.streamlit.app/

## Deployment

The project is deployed using Streamlit Community Cloud.

## Dataset

The project uses a 300-row sample dataset for demonstration and testing. The rows are repeated synthetic sample records, not 300 independent real-world trips.
