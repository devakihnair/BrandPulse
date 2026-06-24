import streamlit as st
import plotly.graph_objects as go

def show_gauge(score):

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,

            title={"text": "Brand Health"},

            gauge={
                "axis": {"range": [0, 100]},

                "steps": [
                    {"range": [0, 40], "color": "red"},
                    {"range": [40, 70], "color": "yellow"},
                    {"range": [70, 100], "color": "green"}
                ]
            }
        )
    )

    st.plotly_chart(fig, use_container_width=True)
    