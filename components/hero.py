import streamlit as st


def show_hero():

    # Two columns: text left, image right
    col1, col2 = st.columns([1.2, 1])

    # LEFT SIDE
    with col1:

        st.markdown(
            """
            <div class='subtitle'>
            GROWTH INSIGHTS AND BUILDING BRANDS
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div class='main-title'>
            BrandPulse:<br>
            Unleashing<br>
            Potential
            </div>
            """,
            unsafe_allow_html=True
        )

        clicked = st.button(
            "Analyze Brand",
            key="hero_btn"
        )

    # RIGHT SIDE
    with col2:
        
        st.image(
         "assets/hero.png",
          width=500
        )
    return clicked
