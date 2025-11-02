import altair as alt
import pandas as pd
import streamlit as st
import json

# import pytrends
from pytrends.request import TrendReq
import serpapi
# from serpapi import GoogleSearch
from trendspy import Trends

tr = Trends()
trends = tr.trending_now(geo='IN')

# Python Trend Objects
trend_kw = [trend.keyword for trend in trends]
normalized_trend_kw = [trend.normalized_keyword for trend in trends]
trend_topics_names = [trend.topic_names for trend in trends]
trend_topics_id = [trend.topics for trend in trends]
trend_started_tmstmp = [trend.started_timestamp for trend in trends]
trend_ended_tmstmp = [trend.ended_timestamp for trend in trends]
trend_volume = [trend.volume for trend in trends]
trend_volume_growth_pct = [trend.volume_growth_pct for trend in trends]
trend_is_finished = [trend.is_trend_finished for trend in trends]
trend_geo = [trend.geo for trend in trends]

final_data = list(zip(trend_kw,normalized_trend_kw,trend_topics_names,trend_topics_id,trend_started_tmstmp,trend_ended_tmstmp,trend_volume,trend_volume_growth_pct,trend_is_finished,trend_geo))
final_columns = ["Keyword","Normalized Keyword","Topic Name","Topic ID","Started Timestamp","Ended Timestamp","Volume","Volume Growth %","Is Finished","Geography"]
trending_df = pd.DataFrame(final_data, columns=final_columns)
trending_df["Start Time"] = pd.to_datetime(trending_df['Started Timestamp'].map(lambda x: x[0]).astype(int), unit='s')
trending_df["End Time"] = pd.to_datetime(trending_df['Started Timestamp'].map(lambda x: x[0] if x != None else x).astype(int), unit='s')
trending_df.to_csv("data/trending_df.csv")
params = {
  "engine": "google",
  "q": "Fresh Bagels",
  "location": "Seattle-Tacoma, WA, Washington, United States",
  "hl": "en",
  "gl": "us",
  "google_domain": "google.com",
  "num": "10",
  "start": "10",
  "safe": "active",
  "api_key": "ea2e946b193fa6215050854e36332aafec1a42a48eff8f95d71b2aab8040fa14"
}

# serpapi_client = serpapi.Client(api_key="ea2e946b193fa6215050854e36332aafec1a42a48eff8f95d71b2aab8040fa14")
# s = serpapi_client.search(engine = 'google_trends_trending_now',geo = 'IN')


# Show the page title and description.
st.set_page_config(page_title="Google Trend Insights", page_icon="📈")
st.title("🎬 Google Trend Insights")
st.write(
    """
    This app visualizes data from Google Trend Analysis (https://trends.google.com/trends/).
    It shows which keywords are trending and latest news movie genre performed best at the box office over the years. Just 
    click on the widgets below to explore!
    """
)
st.dataframe(trending_df)

# Load the data from a CSV. We're caching this so it doesn't reload every time the app
# reruns (e.g. if the user interacts with the widgets).
@st.cache_data
def load_data():
    df = pd.read_csv("data/movies_genres_summary.csv")
    return df


df = load_data()



# Show a multiselect widget with the genres using `st.multiselect`.
# genres = st.multiselect(
#     "Genres",
#     df.genre.unique(),
#     ["Action", "Adventure", "Biography", "Comedy", "Drama", "Horror"],
# )

# # Show a slider widget with the years using `st.slider`.
# years = st.slider("Years", 1986, 2006, (2000, 2016))

# # Filter the dataframe based on the widget input and reshape it.
# df_filtered = df[(df["genre"].isin(genres)) & (df["year"].between(years[0], years[1]))]
# df_reshaped = df_filtered.pivot_table(
#     index="year", columns="genre", values="gross", aggfunc="sum", fill_value=0
# )
# df_reshaped = df_reshaped.sort_values(by="year", ascending=False)


# # Display the data as a table using `st.dataframe`.
# st.dataframe(
#     df_reshaped,
#     use_container_width=True,
#     column_config={"year": st.column_config.TextColumn("Year")},
# )

# # Display the data as an Altair chart using `st.altair_chart`.
# df_chart = pd.melt(
#     df_reshaped.reset_index(), id_vars="year", var_name="genre", value_name="gross"
# )
# chart = (
#     alt.Chart(df_chart)
#     .mark_line()
#     .encode(
#         x=alt.X("year:N", title="Year"),
#         y=alt.Y("gross:Q", title="Gross earnings ($)"),
#         color="genre:N",
#     )
#     .properties(height=320)
# )
# st.altair_chart(chart, use_container_width=True)
