
import html
import streamlit as st
import streamlit.components.v1 as components
import plotly.express as px


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

def render_sidebar():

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

def render_header():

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

def render_campaign_form():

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

    if generate:

        if not product.strip() or not audience.strip():

            st.warning(
                "Please enter your product name and target audience."
            )

            return None

        return {
            "product": product,
            "category": category,
            "audience": audience,
            "budget": int(budget),
            "goal": goal
        }

    return None


# --------------------------------------------------
# DISPLAY AI RESULTS
# --------------------------------------------------

def render_results(recommendation, campaign):

    platforms = recommendation["platforms"]
    budget = campaign["budget"]

    # Results destination anchor

    st.markdown(
        '<div id="adviz-results"></div>',
        unsafe_allow_html=True
    )

    # Scroll only after a fresh successful generation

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

            format_cols = st.columns(
                max(1, min(len(formats), 3))
            )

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

def render_footer():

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
