import streamlit as st
import plotly.express as px

def show_charts(df):

    counts = df["sentiment"].value_counts()

    col1, col2 = st.columns(2)

    with col1:

        pie = px.pie(
            values=counts.values,
            names=counts.index,
            hole=0.5,
            title="Sentiment Distribution"
        )

        st.plotly_chart(
            pie,
            use_container_width=True
        )

    with col2:

        bar = px.bar(
            x=counts.index,
            y=counts.values,
            title="Sentiment Counts"
        )

        st.plotly_chart(
            bar,
            use_container_width=True
        )
        