import streamlit as st


def show_recommendations(df):

    positive = len(df[df["sentiment"] == "Positive"])
    negative = len(df[df["sentiment"] == "Negative"])

    st.subheader("💡 AI Recommendations")

    if positive > negative:

        recommendation = """
Maintain current marketing strategy.

Continue emphasizing innovation and product quality.

Capitalize on positive sentiment.

Monitor customer feedback regularly.
"""

        st.success(recommendation)

    elif negative > positive:

        recommendation = """
Address customer complaints promptly.

Investigate negative media coverage.

Improve customer engagement.

Focus on reputation management.
"""

        st.warning(recommendation)

    else:

        recommendation = """
Public sentiment is balanced.

Increase promotional activities.

Continue monitoring market perception.
"""

        st.info(recommendation)

    return recommendation
