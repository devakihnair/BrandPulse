import streamlit as st

def show_custom_cards(df):

    positive = len(df[df["sentiment"] == "Positive"])
    neutral = len(df[df["sentiment"] == "Neutral"])
    negative = len(df[df["sentiment"] == "Negative"])

    total = len(df)

    health = 0
    if total > 0:
        health = round((positive / total) * 100)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("😊 Positive", positive)

    with c2:
        st.metric("😐 Neutral", neutral)

    with c3:
        st.metric("😡 Negative", negative)

    with c4:
        st.metric("💙 Health", f"{health}%")

    return health

