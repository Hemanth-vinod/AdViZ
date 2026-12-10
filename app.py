
import os
import json
import html
import streamlit as st
import streamlit.components.v1 as components
import plotly.express as px
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AdViz | AI Marketing Intelligence",
    page_icon="📢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #090e1c 0%, #10182b 55%, #11152b 100%);
    color: #f8fafc;
}

.block-container {
    max-width: 1250px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

section[data-testid="stSidebar"] {
    background: #080d19;
    border-right: 1px solid #25314a;
}

section[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

h1, h2, h3 {
    color: #f8fafc !important;
    font-weight: 700 !important;
}

p, label {
    color: #cbd5e1;
}

.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    background-color: #18243a !important;
    color: #ffffff !important;
    border: 1px solid #34445f !important;
    border-radius: 10px !important;
}

.stTextInput input:focus,
.stNumberInput input:focus {
    border: 1px solid #8b5cf6 !important;
    box-shadow: 0 0 0 1px #8b5cf6 !important;
}

.stButton > button {
    background: linear-gradient(90deg, #6366f1, #9333ea);
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 0.75rem 1.2rem;
    font-weight: 700;
    transition: 0.2s;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #4f46e5, #7e22ce);
    transform: translateY(-2px);
    border: none;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, #17233a, #111b2e);
    border: 1px solid #2c3b57;
    border-radius: 15px;
    padding: 14px;
}

div[data-testid="stMetric"] {
    background: #17233a;
    border: 1px solid #2c3b57;
    padding: 18px;
    border-radius: 13px;
}

div[data-testid="stMetricValue"] {
    color: #c4b5fd;
}

hr {
    border-color: #293752 !important;
}

.stCaption {
    color: #94a3b8 !important;
}

div[data-testid="stAlert"] {
    border-radius: 10px;
}

.stProgress > div > div > div {
    background: linear-gradient(90deg, #6366f1, #a855f7);
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown(
        """
        <div style="padding: 10px 0 18px 0;">
            <div style="font-size:32px; font-weight:800;">
                📢 Ad<span style="color:#a78bfa;">Viz</span>
            </div>
            <div style="
                color:#94a3b8;
                font-size:11px;
                letter-spacing:2px;
                margin-top:5px;">
                AI MARKETING INTELLIGENCE
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### 🧭 Workspace")
    st.markdown("🏠  Campaign Dashboard")
    st.markdown("🎯  AI Recommendations")
    st.markdown("📊  Budget Analytics")

    st.divider()

    st.markdown("### 💡 About AdViz")

    st.write(
        "An AI-powered advertising assistant that helps "
        "businesses discover suitable advertising platforms "
        "based on their campaign requirements."
    )

    st.divider()

    st.markdown("### ⚙️ Technology")
    st.caption("Python")
    st.caption("Streamlit")
    st.caption("Groq AI")
    st.caption("Plotly")

    st.divider()

    st.caption("AdViz • AI Marketing Assistant")


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.caption("✦ AI MARKETING INTELLIGENCE")

st.markdown(
    """
    <h1 style="
        font-size:38px;
        margin-bottom:5px;
        letter-spacing:-1px;">
        Advertisement Platform Recommender
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style="
        color:#94a3b8;
        font-size:16px;
        margin-bottom:25px;">
        Make smarter advertising decisions with AI-powered
        platform recommendations and campaign insights.
    </p>
    """,
    unsafe_allow_html=True
)

hero1, hero2, hero3 = st.columns(3)

with hero1:
    st.markdown(
        """
        <div style="
            background:linear-gradient(135deg,#202b50,#17233a);
            border:1px solid #37446c;
            border-radius:12px;
            padding:16px;">
            <div style="font-size:23px;">🤖</div>
            <div style="font-size:15px;font-weight:700;color:#fff;">
                AI-Powered
            </div>
            <div style="font-size:12px;color:#94a3b8;">
                Intelligent campaign analysis
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with hero2:
    st.markdown(
        """
        <div style="
            background:linear-gradient(135deg,#28234e,#17233a);
            border:1px solid #494078;
            border-radius:12px;
            padding:16px;">
            <div style="font-size:23px;">🎯</div>
            <div style="font-size:15px;font-weight:700;color:#fff;">
                Smart Recommendations
            </div>
            <div style="font-size:12px;color:#94a3b8;">
                Platform selection based on your goals
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with hero3:
    st.markdown(
        """
        <div style="
            background:linear-gradient(135deg,#173b49,#17233a);
            border:1px solid #28566a;
            border-radius:12px;
            padding:16px;">
            <div style="font-size:23px;">📊</div>
            <div style="font-size:15px;font-weight:700;color:#fff;">
                Budget Analytics
            </div>
            <div style="font-size:12px;color:#94a3b8;">
                Visual campaign budget allocation
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("<br>", unsafe_allow_html=True)
st.divider()


# --------------------------------------------------
# CAMPAIGN INPUT SECTION
# --------------------------------------------------

st.markdown("## 📝 Create Your Campaign")

st.markdown(
    """
    <p style="color:#94a3b8;">
        Enter your campaign information to receive personalized
        advertising platform recommendations.
    </p>
    """,
    unsafe_allow_html=True
)

with st.container(border=True):

    col1, col2 = st.columns(2)

    with col1:

        product = st.text_input(
            "Product or Service Name",
            placeholder="Example: Sports Shoes"
        )

        category = st.selectbox(
            "Product Category",
            [
                "Fashion",
                "Technology",
                "Food and Beverages",
                "Education",
                "Healthcare",
                "Beauty and Personal Care",
                "Travel",
                "Other"
            ]
        )

        audience = st.text_input(
            "Target Audience",
            placeholder="Example: Young adults aged 18-30"
        )

    with col2:

        budget = st.number_input(
            "Advertising Budget (₹)",
            min_value=100,
            max_value=10000000,
            value=10000,
            step=500
        )

        goal = st.selectbox(
            "Advertisement Goal",
            [
                "Brand Awareness",
                "Product Sales",
                "Website Traffic",
                "Lead Generation",
                "App Downloads"
            ]
        )

        st.markdown(
            f"""
            <div style="
                background:#111d32;
                border:1px solid #354461;
                border-radius:10px;
                padding:12px;
                margin-top:10px;">
                <div style="font-size:12px;color:#94a3b8;">
                    YOUR CAMPAIGN BUDGET
                </div>
                <div style="
                    font-size:27px;
                    font-weight:800;
                    color:#c4b5fd;">
                    ₹{budget:,.0f}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    generate = st.button(
        "🚀 Generate AI Recommendations",
        use_container_width=True
    )


# --------------------------------------------------
# GENERATE AI RECOMMENDATIONS
# --------------------------------------------------

if generate:

    if not product.strip() or not audience.strip():

        st.warning(
            "Please enter your product name and target audience."
        )

    else:

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:

            st.error(
                "API key not found. Please check your .env file."
            )

        else:

            try:

                client = Groq(api_key=api_key)

                prompt = f"""
                You are an expert digital marketing consultant.

                Analyze this advertising campaign:

                Product: {product}
                Category: {category}
                Target Audience: {audience}
                Advertising Budget: ₹{budget}
                Campaign Goal: {goal}

                Recommend exactly 3 suitable advertising platforms.

                Consider Instagram, Facebook, Google Ads,
                YouTube, LinkedIn and Pinterest.

                Return ONLY valid JSON.
                Do not include markdown code blocks.

                Use this JSON structure:

                {{
                    "campaign_overview": "Brief campaign summary",
                    "platforms": [
                        {{
                            "name": "Platform name",
                            "rank": 1,
                            "reason": "Why this platform is suitable",
                            "ad_formats": ["Format 1", "Format 2"],
                            "budget": 4000
                        }}
                    ],
                    "additional_tips": [
                        "Practical marketing tip 1",
                        "Practical marketing tip 2"
                    ]
                }}

                IMPORTANT:
                - Recommend exactly 3 platforms.
                - Rank platforms from 1 to 3.
                - Budget amounts must be whole numbers.
                - Total platform budgets must equal ₹{budget}.
                - Match recommendations to the campaign.
                """

                with st.spinner(
                    "🤖 Analyzing your campaign and generating recommendations..."
                ):

                    response = client.chat.completions.create(
                        model="openai/gpt-oss-20b",
                        messages=[
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        temperature=0.2,
                        max_tokens=1500,
                        response_format={"type": "json_object"}
                    )

                    recommendation = json.loads(
                        response.choices[0].message.content
                    )

                # Validate AI Response

                platforms = recommendation["platforms"]

                if len(platforms) != 3:
                    raise ValueError(
                        "AI did not return exactly 3 platforms."
                    )

                for platform in platforms:

                    if type(platform["budget"]) is not int:
                        raise ValueError(
                            "Invalid budget value received."
                        )

                    if platform["budget"] < 0:
                        raise ValueError(
                            "Negative budget allocation received."
                        )

                # Correct Budget Allocation

                total_budget = sum(
                    p["budget"] for p in platforms
                )

                if total_budget <= 0:
                    raise ValueError(
                        "AI returned an invalid budget allocation."
                    )

                if total_budget != budget:

                    exact = [
                        p["budget"] * budget / total_budget
                        for p in platforms
                    ]

                    allocations = [
                        int(value) for value in exact
                    ]

                    difference = int(budget) - sum(allocations)

                    remainder_order = sorted(
                        range(len(exact)),
                        key=lambda i: exact[i] - allocations[i],
                        reverse=True
                    )

                    for i in range(difference):
                        allocations[remainder_order[i]] += 1

                    for platform, allocation in zip(
                        platforms, allocations
                    ):
                        platform["budget"] = allocation

                # Save Results

                st.session_state["adviz_recommendation"] = recommendation

                st.session_state["adviz_campaign"] = {
                    "product": product,
                    "category": category,
                    "audience": audience,
                    "budget": int(budget),
                    "goal": goal
                }

                # Tell the results section to scroll once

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

    platforms = recommendation["platforms"]
    budget = campaign["budget"]

    # Results destination anchor

    st.markdown(
        '<div id="adviz-results"></div>',
        unsafe_allow_html=True
    )

    # Scroll only after a fresh successful generation.
    # The anchor is created BEFORE this script runs.

    if st.session_state.get("adviz_scroll_to_results", False):

        components.html(
            """
            <script>
            function scrollToAdVizResults() {
                try {
                    const parentWindow = window.parent;
                    const target = parentWindow.document.getElementById(
                        "adviz-results"
                    );

                    if (target) {
                        target.scrollIntoView({
                            behavior: "smooth",
                            block: "start"
                        });
                    }
                } catch (error) {
                    console.log("AdViz automatic scrolling:", error);
                }
            }

            setTimeout(scrollToAdVizResults, 300);
            setTimeout(scrollToAdVizResults, 800);
            </script>
            """,
            height=0
        )

        st.session_state["adviz_scroll_to_results"] = False

    st.divider()

    st.markdown("## 🎯 Your AI Marketing Strategy")

    st.caption(
        f"Recommendations for {campaign['product']} • "
        f"{campaign['category']} • {campaign['goal']}"
    )

    # Campaign Overview

    st.markdown("### 📋 Campaign Overview")

    with st.container(border=True):

        st.write(recommendation["campaign_overview"])

        overview1, overview2, overview3 = st.columns(3)

        with overview1:
            st.caption("PRODUCT")
            st.markdown(f"**{campaign['product']}**")

        with overview2:
            st.caption("TARGET AUDIENCE")
            st.markdown(f"**{campaign['audience']}**")

        with overview3:
            st.caption("CAMPAIGN GOAL")
            st.markdown(f"**{campaign['goal']}**")

    st.markdown("<br>", unsafe_allow_html=True)

    # Platform Recommendations

    st.markdown("### 🏆 Recommended Advertising Platforms")

    platform_icons = {
        "instagram": "📸",
        "facebook": "📘",
        "google": "🔍",
        "youtube": "▶️",
        "linkedin": "💼",
        "pinterest": "📌",
        "tiktok": "🎵"
    }

    for platform in sorted(platforms, key=lambda x: x["rank"]):

        percentage = platform["budget"] / budget * 100

        icon = "📢"

        for key, value in platform_icons.items():
            if key in platform["name"].lower():
                icon = value
                break

        with st.container(border=True):

            heading_col, rank_col = st.columns([4, 1])

            with heading_col:
                st.markdown(
                    f"### {icon} {platform['name']}"
                )

            with rank_col:
                st.markdown(
                    f"""
                    <div style="
                        text-align:right;
                        color:#a78bfa;
                        font-weight:700;
                        padding-top:12px;">
                        RANK #{platform['rank']}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.write(platform["reason"])

            st.markdown("**Recommended Advertisement Formats**")

            formats = platform["ad_formats"]

            format_cols = st.columns(max(1, min(len(formats), 3)))

            for i, ad_format in enumerate(formats):

                with format_cols[i % len(format_cols)]:

                    st.markdown(
                        f"""
                        <div style="
                            background:#202d47;
                            border:1px solid #354766;
                            border-radius:8px;
                            padding:9px;
                            text-align:center;
                            color:#cbd5e1;
                            font-size:13px;">
                            {html.escape(str(ad_format))}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

            st.markdown("<br>", unsafe_allow_html=True)

            st.progress(
                min(percentage / 100, 1.0)
            )

            metric1, metric2 = st.columns(2)

            with metric1:
                st.metric(
                    "Suggested Budget",
                    f"₹{platform['budget']:,}"
                )

            with metric2:
                st.metric(
                    "Budget Allocation",
                    f"{percentage:.1f}%"
                )

    # Budget Analytics

    st.divider()

    st.markdown("## 📊 Campaign Analytics")

    total_budget = sum(
        p["budget"] for p in platforms
    )

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric(
            "Total Campaign Budget",
            f"₹{budget:,}"
        )

    with metric2:
        st.metric(
            "Allocated Budget",
            f"₹{total_budget:,}"
        )

    with metric3:
        st.metric(
            "Recommended Platforms",
            len(platforms)
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Budget Chart

    st.markdown("### 💰 Budget Distribution")

    chart_data = {
        "Platform": [
            p["name"] for p in platforms
        ],
        "Budget": [
            p["budget"] for p in platforms
        ]
    }

    fig = px.pie(
        chart_data,
        names="Platform",
        values="Budget",
        hole=0.58,
        title="Platform-wise Advertising Budget"
    )

    fig.update_traces(
        textposition="inside",
        textinfo="label+percent",
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Budget: ₹%{value:,.0f}<br>"
            "Share: %{percent}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        height=430,
        paper_bgcolor="#111b2e",
        plot_bgcolor="#111b2e",
        font=dict(color="#f1f5f9"),
        title_font=dict(color="#f1f5f9", size=18),
        legend=dict(font=dict(color="#cbd5e1")),
        margin=dict(t=60, b=30, l=20, r=20)
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.success(
        "The complete campaign budget has been allocated."
    )

    # Additional AI Tips

    st.divider()

    st.markdown("## 💡 AI Marketing Insights")

    with st.container(border=True):

        for tip in recommendation["additional_tips"]:
            st.markdown(f"- {tip}")

    st.caption(
        "Note: These are AI-generated suggestions. Actual advertising "
        "costs, reach and campaign results may vary."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <div style="text-align:center;padding:15px;">
        <div style="font-size:19px;font-weight:800;color:#c4b5fd;">
            📢 AdViz
        </div>
        <p style="color:#64748b;font-size:12px;">
            AI-Based Advertisement Platform Recommender
        </p>
        <p style="color:#475569;font-size:11px;">
            Powered by Python • Streamlit • Groq AI • Plotly
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
