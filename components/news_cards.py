import streamlit as st

def show_news_cards(df):

    st.subheader("📰 Recent News")

    for _, row in df.iterrows():

        if row["sentiment"] == "Positive":
            icon = "🟢"

        elif row["sentiment"] == "Negative":
            icon = "🔴"

        else:
            icon = "🟡"

        with st.expander(f"{icon} {row['title']}"):

            st.write("Sentiment:", row["sentiment"])
            st.write("Score:", round(row["score"], 3))
            