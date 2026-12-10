
import streamlit as st
from dotenv import load_dotenv

from styles import load_styles

from ui_components import (
    render_sidebar,
    render_header,
    render_campaign_form,
    render_results,
    render_footer
)

from ai_recommender import generate_recommendations


# --------------------------------------------------
# INITIAL CONFIGURATION
# --------------------------------------------------

load_dotenv()

st.set_page_config(
    page_title="AdViz | AI Marketing Intelligence",
    page_icon="📢",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# LOAD STYLING
# --------------------------------------------------

load_styles()


# --------------------------------------------------
# SIDEBAR AND HEADER
# --------------------------------------------------

render_sidebar()

render_header()


# --------------------------------------------------
# CAMPAIGN INPUT
# --------------------------------------------------

campaign = render_campaign_form()


# --------------------------------------------------
# GENERATE AI RECOMMENDATIONS
# --------------------------------------------------

if campaign is not None:

    try:

        with st.spinner(
            "🤖 Analyzing your campaign and generating recommendations..."
        ):

            recommendation = generate_recommendations(campaign)

        # Save results in session state

        st.session_state["adviz_recommendation"] = recommendation

        st.session_state["adviz_campaign"] = campaign

        # Trigger automatic scrolling

        st.session_state["adviz_scroll_to_results"] = True

        st.success(
            "Your campaign recommendations are ready!"
        )

    except Exception as e:

        st.error(f"Something went wrong: {e}")


# --------------------------------------------------
# DISPLAY AI RESULTS
# --------------------------------------------------

if "adviz_recommendation" in st.session_state:

    recommendation = st.session_state["adviz_recommendation"]

    campaign = st.session_state["adviz_campaign"]

    render_results(recommendation, campaign)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

render_footer()
