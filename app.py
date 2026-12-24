import streamlit as st
import pandas as pd
import plotly.express as px
import groq

st.title("Ride-Hailing Trip Analyzer")

st.write("Welcome to my Ride-Hailing Trip Analyzer project!")

st.success("All libraries are connected successfully!")

uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(data) 
    st.subheader("Dataset Validation")

    required_columns = [

        "trip_id",

        "pickup_zone",

        "drop_zone",

        "start_time",

        "distance_km",

        "fare",

        "rating",

        "cancelled"

    ]

    missing_columns = [

        column for column in required_columns

        if column not in data.columns

    ]

    if len(missing_columns) == 0:

        st.success("All required columns are present!")

    else:

        st.error("Some required columns are missing:")

        st.write(missing_columns)
        st.stop()
    st.subheader("Outlier Detection")

    data["fare_per_km"] = data["fare"] / data["distance_km"].replace(0, pd.NA)

    median_fare_per_km = data["fare_per_km"].median()

    data["outlier"] = (
        (data["distance_km"] == 0) |
        (data["fare_per_km"] > 3 * median_fare_per_km)
    )

    outlier_count = data["outlier"].sum()

    st.write("Number of unusual trips:", outlier_count)

    st.dataframe(data[data["outlier"]])
    clean_data = data[~data["outlier"]].copy()
    data = clean_data.copy()

    st.subheader("Trip Analysis")

    data["start_time"] = pd.to_datetime(data["start_time"])
    data["hour"] = data["start_time"].dt.hour

    st.write("### Trips by Hour")
    trips_by_hour = data.groupby("hour").size().reset_index(name="trips")
    st.dataframe(trips_by_hour)

    st.write("### Trips by Pickup Zone")
    trips_by_zone = data.groupby("pickup_zone").size().reset_index(name="trips")
    st.dataframe(trips_by_zone)
    st.subheader("Driver Allocation Suggestions")

    max_demand = trips_by_zone["trips"].max()

    busiest_zones = trips_by_zone[
    trips_by_zone["trips"] == max_demand
    ]["pickup_zone"].tolist()

    st.write("Prioritize driver availability near:", ", ".join(busiest_zones))

    st.caption("Suggestions are based on historical pickup demand, not actual driver availability.")

    st.write("### Average Fare per KM")
    average_fare_per_km = data["fare_per_km"].mean()
    st.write(f"₹{average_fare_per_km:.2f}")

    st.write("### Cancellation Rate")
    cancellation_rate = (data["cancelled"].str.lower() == "yes").mean() * 100
    st.write(f"{cancellation_rate:.2f}%")

    st.write("### Low Rating Share")
    low_rating_share = (data["rating"] <= 2).mean() * 100
    st.write(f"{low_rating_share:.2f}%")
    st.subheader("Trip Demand by Hour")

    hourly_chart = px.bar(
        trips_by_hour,
        x="hour",
        y="trips",
        title="Number of Trips by Hour",
        labels={"hour": "Hour of Day", "trips": "Number of Trips"}
    )

    st.plotly_chart(hourly_chart, use_container_width=True)
    st.subheader("Fare per Kilometre Chart")

    fare_chart = px.bar(
        data[data["distance_km"] > 0],
        x="trip_id",
        y="fare_per_km",
        title="Fare per Kilometre for Each Trip",
        labels={
            "trip_id": "Trip ID",
            "fare_per_km": "Fare per KM (₹)"
        }
    )

    st.plotly_chart(fare_chart, use_container_width=True)
    st.subheader("Hour × Zone Demand Heatmap")

    heatmap_data = data.pivot_table(
        index="pickup_zone",
        columns="hour",
        values="trip_id",
        aggfunc="count",
        fill_value=0
    )

    heatmap_chart = px.imshow(
        heatmap_data,
        labels={
            "x": "Hour of Day",
            "y": "Pickup Zone",
            "color": "Number of Trips"
        },
        title="Trip Demand by Hour and Pickup Zone",
        aspect="auto",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(heatmap_chart, use_container_width=True)
    st.subheader("AI Operations Brief")

    st.write("Generate an AI-based summary of the trip analysis.")

    if st.button("Generate Operations Brief"):
        try:
            client = groq.Groq(
                api_key=st.secrets["GROQ_API_KEY"]
            )

            analysis_data = f"""
            Trips by hour:
            {trips_by_hour.to_string(index=False)}

            Trips by pickup zone:
            {trips_by_zone.to_string(index=False)}

            Average fare per KM: ₹{average_fare_per_km:.2f}
            Cancellation rate: {cancellation_rate:.2f}%
            Low rating share: {low_rating_share:.2f}%
            Outlier trips: {outlier_count}
            """

            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a ride-hailing operations analyst. "
                            "Use only the supplied analysis data. "
                            "Do not invent numbers or facts. "
                            "Give a simple operations brief with "
                            "key findings and suggestions."
                        )
                    },
                    {
                        "role": "user",
                        "content": analysis_data
                    }
                ],
                temperature=0.3
            )

            st.success("AI Operations Brief Generated!")
            st.write(response.choices[0].message.content)

        except Exception as e:
            st.error(f"Groq AI Error: {e}")
    st.subheader("AI Follow-up Questions")

    st.write("Ask questions about your trip analysis.")

    user_question = st.text_input(
        "Enter your question:"
    )

    if st.button("Ask AI"):
        if user_question:
            try:
                followup_client = groq.Groq(
                    api_key=st.secrets["GROQ_API_KEY"]
                )

                followup_data = f"""
                Trips by hour:
                {trips_by_hour.to_string(index=False)}

                Trips by pickup zone:
                {trips_by_zone.to_string(index=False)}

                Average fare per KM: ₹{average_fare_per_km:.2f}
                Cancellation rate: {cancellation_rate:.2f}%
                Low rating share: {low_rating_share:.2f}%
                Outlier trips: {outlier_count}
                Total trips: {len(data)}
                """

                followup_response = followup_client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "Answer the user's question using only "
                                "the supplied trip analysis data. "
                                "Do not invent facts or numbers. "
                                "If the data cannot answer the question, "
                                "clearly say that the information is unavailable."
                                "Use pickup-zone names exactly as shown in the supplied data. Never invent or rename zones. If counts are tied, list all tied zones."
                                "Do not predict future trips or assume historical trip counts will continue. If asked about future trips, clearly state that the available data cannot determine the future."
                            )
                        },
                        {
                            "role": "user",
                            "content": (
                                f"Trip analysis data:\n{followup_data}\n"
                                f"Question: {user_question}"
                            )
                        }
                    ],
                    temperature=0.2
                )

                st.write("### AI Answer")
                st.write(
                    followup_response.choices[0].message.content
                )

            except Exception as e:
                st.error(f"Groq AI Error: {e}")
        else:
            st.warning("Please enter a question first.")
            import streamlit as st
import pandas as pd
import plotly.express as px
import groq

st.title("Ride-Hailing Trip Analyzer")

st.write("Welcome to my Ride-Hailing Trip Analyzer project!")

st.success("All libraries are connected successfully!")

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"],
    key="trip_csv_uploader_2"
)

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(data) 
    st.subheader("Dataset Validation")

    required_columns = [

        "trip_id",

        "pickup_zone",

        "drop_zone",

        "start_time",

        "distance_km",

        "fare",

        "rating",

        "cancelled"

    ]

    missing_columns = [

        column for column in required_columns

        if column not in data.columns

    ]

    if len(missing_columns) == 0:

        st.success("All required columns are present!")

    else:

        st.error("Some required columns are missing:")

        st.write(missing_columns)
        st.stop()
    st.subheader("Outlier Detection")

    data["fare_per_km"] = data["fare"] / data["distance_km"].replace(0, pd.NA)

    median_fare_per_km = data["fare_per_km"].median()

    data["outlier"] = (
        (data["distance_km"] == 0) |
        (data["fare_per_km"] > 3 * median_fare_per_km)
    )

    outlier_count = data["outlier"].sum()

    st.write("Number of unusual trips:", outlier_count)

    st.dataframe(data[data["outlier"]])
    clean_data = data[~data["outlier"]].copy()
    data = clean_data.copy()

    st.subheader("Trip Analysis")

    data["start_time"] = pd.to_datetime(data["start_time"])
    data["hour"] = data["start_time"].dt.hour

    st.write("### Trips by Hour")
    trips_by_hour = data.groupby("hour").size().reset_index(name="trips")
    st.dataframe(trips_by_hour)

    st.write("### Trips by Pickup Zone")
    trips_by_zone = data.groupby("pickup_zone").size().reset_index(name="trips")
    st.dataframe(trips_by_zone)
    st.subheader("Driver Allocation Suggestions")

    max_demand = trips_by_zone["trips"].max()

    busiest_zones = trips_by_zone[
    trips_by_zone["trips"] == max_demand
    ]["pickup_zone"].tolist()

    st.write("Prioritize driver availability near:", ", ".join(busiest_zones))

    st.caption("Suggestions are based on historical pickup demand, not actual driver availability.")

    st.write("### Average Fare per KM")
    average_fare_per_km = data["fare_per_km"].mean()
    st.write(f"₹{average_fare_per_km:.2f}")

    st.write("### Cancellation Rate")
    cancellation_rate = (data["cancelled"].str.lower() == "yes").mean() * 100
    st.write(f"{cancellation_rate:.2f}%")

    st.write("### Low Rating Share")
    low_rating_share = (data["rating"] <= 2).mean() * 100
    st.write(f"{low_rating_share:.2f}%")
    st.subheader("Trip Demand by Hour")

    hourly_chart = px.bar(
        trips_by_hour,
        x="hour",
        y="trips",
        title="Number of Trips by Hour",
        labels={"hour": "Hour of Day", "trips": "Number of Trips"}
    )

    st.plotly_chart(hourly_chart, use_container_width=True)
    st.subheader("Fare per Kilometre Chart")

    fare_chart = px.bar(
        data[data["distance_km"] > 0],
        x="trip_id",
        y="fare_per_km",
        title="Fare per Kilometre for Each Trip",
        labels={
            "trip_id": "Trip ID",
            "fare_per_km": "Fare per KM (₹)"
        }
    )

    st.plotly_chart(fare_chart, use_container_width=True)
    st.subheader("Hour × Zone Demand Heatmap")

    heatmap_data = data.pivot_table(
        index="pickup_zone",
        columns="hour",
        values="trip_id",
        aggfunc="count",
        fill_value=0
    )

    heatmap_chart = px.imshow(
        heatmap_data,
        labels={
            "x": "Hour of Day",
            "y": "Pickup Zone",
            "color": "Number of Trips"
        },
        title="Trip Demand by Hour and Pickup Zone",
        aspect="auto",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(heatmap_chart, use_container_width=True)
    st.subheader("AI Operations Brief")

    st.write("Generate an AI-based summary of the trip analysis.")

    if st.button("Generate Operations Brief"):
        try:
            client = groq.Groq(
                api_key=st.secrets["GROQ_API_KEY"]
            )

            analysis_data = f"""
            Trips by hour:
            {trips_by_hour.to_string(index=False)}

            Trips by pickup zone:
            {trips_by_zone.to_string(index=False)}

            Average fare per KM: ₹{average_fare_per_km:.2f}
            Cancellation rate: {cancellation_rate:.2f}%
            Low rating share: {low_rating_share:.2f}%
            Outlier trips: {outlier_count}
            """

            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a ride-hailing operations analyst. "
                            "Use only the supplied analysis data. "
                            "Do not invent numbers or facts. "
                            "Give a simple operations brief with "
                            "key findings and suggestions."
                        )
                    },
                    {
                        "role": "user",
                        "content": analysis_data
                    }
                ],
                temperature=0.3
            )

            st.success("AI Operations Brief Generated!")
            st.write(response.choices[0].message.content)

        except Exception as e:
            st.error(f"Groq AI Error: {e}")
    st.subheader("AI Follow-up Questions")

    st.write("Ask questions about your trip analysis.")

    user_question = st.text_input(
        "Enter your question:"
    )

    if st.button("Ask AI"):
        if user_question:
            try:
                followup_client = groq.Groq(
                    api_key=st.secrets["GROQ_API_KEY"]
                )

                followup_data = f"""
                Trips by hour:
                {trips_by_hour.to_string(index=False)}

                Trips by pickup zone:
                {trips_by_zone.to_string(index=False)}

                Average fare per KM: ₹{average_fare_per_km:.2f}
                Cancellation rate: {cancellation_rate:.2f}%
                Low rating share: {low_rating_share:.2f}%
                Outlier trips: {outlier_count}
                Total trips: {len(data)}
                """

                followup_response = followup_client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "Answer the user's question using only "
                                "the supplied trip analysis data. "
                                "Do not invent facts or numbers. "
                                "If the data cannot answer the question, "
                                "clearly say that the information is unavailable."
                                "Use pickup-zone names exactly as shown in the supplied data. Never invent or rename zones. If counts are tied, list all tied zones."
                                "Do not predict future trips or assume historical trip counts will continue. If asked about future trips, clearly state that the available data cannot determine the future."
                            )
                        },
                        {
                            "role": "user",
                            "content": (
                                f"Trip analysis data:\n{followup_data}\n"
                                f"Question: {user_question}"
                            )
                        }
                    ],
                    temperature=0.2
                )

                st.write("### AI Answer")
                st.write(
                    followup_response.choices[0].message.content
                )

            except Exception as e:
                st.error(f"Groq AI Error: {e}")
        else:
            st.warning("Please enter a question first.")
            st.subheader("Download Trip Analysis Report")
      report = f"""
# Ride-Hailing Trip Analyzer Report

## Dataset Summary
- Total Trips: {len(data)}
- Outlier Trips: {outlier_count}

## Trip Analysis
- Average Fare per KM: ₹{average_fare_per_km:.2f}
- Cancellation Rate: {cancellation_rate:.2f}%
- Low Rating Share: {low_rating_share:.2f}%

## Trips by Hour
{trips_by_hour.to_string(index=False)}

## Trips by Pickup Zone
{trips_by_zone.to_string(index=False)}
"""

  st.download_button(
          label="Download Markdown Report",
          data=report,
          file_name="ride_analysis_report.md",
          mime="text/markdown"
      )
         
