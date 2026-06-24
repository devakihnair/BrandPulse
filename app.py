import streamlit as st
import pandas as pd

# Components
from components.hero import show_hero
from components.custom_cards import show_custom_cards
from components.charts import show_charts
from components.summary import show_summary
from components.recommendations import show_recommendations
from components.news_cards import show_news_cards
from components.pdf_report import generate_pdf

# Backend
from news_fetcher import get_news
from analyzer import analyze_articles


# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(
    page_title="BrandPulse",
    page_icon="📊",
    layout="wide"
)


# ---------------------------------------------------
# LOAD CSS
# ---------------------------------------------------
try:
    with open("styles.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )
except:
    pass


# ---------------------------------------------------
# SESSION STATE
# ---------------------------------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"


# ===================================================
# HOME PAGE
# ===================================================
if st.session_state.page == "home":

    clicked = show_hero()

    if clicked:
        st.session_state.page = "dashboard"
        st.rerun()


# ===================================================
# DASHBOARD PAGE
# ===================================================
elif st.session_state.page == "dashboard":

    st.title("📊 BrandPulse Dashboard")

    st.write(
        "Analyze recent news sentiment and monitor brand health."
    )

    brand = st.text_input(
        "Enter Brand Name",
        placeholder="Samsung, Apple, Tesla..."
    )

    analyze_clicked = st.button(
        "Analyze",
        key="analyze_button"
    )

    if analyze_clicked:

        if brand.strip() == "":

            st.warning(
                "Please enter a brand name."
            )

        else:

            with st.spinner("Analyzing sentiment..."):

                # Fetch news
                articles = get_news(brand)

                # Analyze sentiment
                results = analyze_articles(articles)

                # Create dataframe
                df = pd.DataFrame(results)

                if len(df) == 0:

                    st.error("No articles found.")

                else:

                    # =====================================
                    # KPI CARDS
                    # =====================================
                    show_custom_cards(df)

                    st.divider()

                    # =====================================
                    # BRAND SUMMARY
                    # =====================================
                    summary = show_summary(
                        df,
                        brand
                    )

                    st.divider()

                    # =====================================
                    # CHARTS
                    # =====================================
                    show_charts(df)

                    st.divider()

                    # =====================================
                    # AI RECOMMENDATIONS
                    # =====================================
                    recommendation = show_recommendations(df)

                    st.divider()

                    # =====================================
                    # NEWS CARDS
                    # =====================================
                    show_news_cards(df)

                    st.divider()

                    # =====================================
                    # PDF REPORT
                    # =====================================
    
                    pdf_file = generate_pdf(
                        brand,
                        summary,
                        recommendation,
                        df
                    )

                    with open(pdf_file, "rb") as file:

                        st.download_button(
                            label="📄 Download PDF Report",
                            data=file,
                            file_name="BrandPulse_Report.pdf",
                            mime="application/pdf"
                        )

    st.divider()

    if st.button(
        "← Home",
        key="home_button"
    ):

        st.session_state.page = "home"

        st.rerun()
