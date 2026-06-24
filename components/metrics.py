import streamlit as st

def show_metrics(df):

    positive = len(df[df["sentiment"] == "Positive"])
    neutral = len(df[df["sentiment"] == "Neutral"])
    negative = len(df[df["sentiment"] == "Negative"])

    total = len(df)

    if total == 0:
        health_score = 0
    else:
        health_score = round((positive / total) * 100)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("😊 Positive", positive)
    c2.metric("😐 Neutral", neutral)
    c3.metric("😡 Negative", negative)
    c4.metric("💙 Health", f"{health_score}%")

    return health_score
