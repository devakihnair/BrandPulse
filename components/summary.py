import streamlit as st

def show_summary(df, brand):

    positive = len(df[df["sentiment"] == "Positive"])
    neutral = len(df[df["sentiment"] == "Neutral"])
    negative = len(df[df["sentiment"] == "Negative"])

    total = len(df)

    if positive > negative:
        mood = "positive"
    elif negative > positive:
        mood = "negative"
    else:
        mood = "neutral"

    summary = f"""
{brand} received {total} news mentions.

Overall sentiment is {mood}.

Positive articles: {positive}
Neutral articles: {neutral}
Negative articles: {negative}

Brand reputation should continue to be monitored.
"""

    st.subheader("📝 Brand Summary")
    st.info(summary)

    return summary

