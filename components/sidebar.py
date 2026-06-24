import streamlit as st

def show_sidebar():

    with st.sidebar:

        st.title("📊 BrandPulse")

        page = st.radio(

            "Navigation",

            [
                "Dashboard",
                "Insights",
                "Reports"
            ]
        )

    return page
