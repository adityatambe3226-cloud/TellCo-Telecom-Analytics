
import os
import pandas as pd
import streamlit as st
import plotly.express as px

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="TellCo | Telecom Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. PROJECT PATHS
# ============================================================

BASE_DIR = r"C:\Users\adity\TellCo_Telecom_Analytics"

OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
REPORT_DIR = os.path.join(BASE_DIR, "reports")

COLORS = [
    "#2878B5",
    "#35A7A0",
    "#8E79B8",
    "#E6A15A",
    "#78A88B",
    "#D87575"
]

NAVY = "#142D4E"
TEAL = "#25A69A"

# ============================================================
# 3. PROFESSIONAL DASHBOARD DESIGN
# ============================================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
}

[data-testid="stSidebar"] {
    background-color: #142D4E;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

h1, h2, h3 {
    color: #142D4E;
    font-weight: 700;
}

.hero {
    background: linear-gradient(120deg, #142D4E, #2878B5);
    padding: 28px;
    border-radius: 15px;
    color: white;
    margin-bottom: 22px;
}

.hero h1 {
    color: white;
    font-size: 32px;
    margin-bottom: 5px;
}

.hero p {
    color: #E6F1FA;
    font-size: 15px;
}

.metric-card {
    background: white;
    border: 1px solid #E1E9F2;
    border-radius: 13px;
    padding: 18px;
    box-shadow: 0 3px 12px rgba(20,45,78,0.05);
    min-height: 105px;
}

.metric-label {
    color: #66788A;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #142D4E;
    font-size: 27px;
    font-weight: 700;
    margin-top: 7px;
}

.info-card {
    background: white;
    border-left: 4px solid #25A69A;
    padding: 17px;
    border-radius: 9px;
    margin-bottom: 12px;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# 4. DATA LOADING
# ============================================================

@st.cache_data
def load_csv(path):

    if os.path.exists(path):

        try:
            return pd.read_csv(path)

        except Exception as error:
            st.warning("Unable to load file: " + str(error))
            return None

    return None


engagement = load_csv(
    os.path.join(
        OUTPUT_DIR,
        "user_engagement_module_results.csv"
    )
)

experience = load_csv(
    os.path.join(
        OUTPUT_DIR,
        "user_experience_module_results.csv"
    )
)

satisfaction = load_csv(
    os.path.join(
        OUTPUT_DIR,
        "customer_satisfaction_module_results.csv"
    )
)

application_report = load_csv(
    os.path.join(
        REPORT_DIR,
        "application_usage_summary.csv"
    )
)

handset_report = load_csv(
    os.path.join(
        REPORT_DIR,
        "top_10_handsets.csv"
    )
)

manufacturer_report = load_csv(
    os.path.join(
        REPORT_DIR,
        "top_3_manufacturers.csv"
    )
)


# ============================================================
# 5. REUSABLE FUNCTIONS
# ============================================================

def metric_card(label, value):

    st.markdown(
        '<div class="metric-card">'
        '<div class="metric-label">' + str(label) + '</div>'
        '<div class="metric-value">' + str(value) + '</div>'
        '</div>',
        unsafe_allow_html=True
    )


def page_header(eyebrow, title, description):

    st.markdown(
        '<div class="hero">'
        '<p>' + eyebrow + '</p>'
        '<h1>' + title + '</h1>'
        '<p>' + description + '</p>'
        '</div>',
        unsafe_allow_html=True
    )


def show_chart(fig, height=400):

    fig.update_layout(
        height=height,
        template="plotly_white",
        font=dict(
            family="Arial",
            color="#263B53"
        ),
        title_font=dict(
            size=18,
            color=NAVY
        ),
        margin=dict(
            l=25,
            r=25,
            t=65,
            b=35
        ),
        paper_bgcolor="white",
        plot_bgcolor="white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


def safe_table(data, key, max_rows=30):

    if data is None or data.empty:

        st.info("No records are currently available.")
        return

    safe_data = data.drop(
        columns=[
            "MSISDN/Number",
            "MSISDN"
        ],
        errors="ignore"
    )

    if safe_data.empty:

        st.info("No displayable columns are available.")
        return

    limit = min(max_rows, len(safe_data))

    st.dataframe(
        safe_data.head(limit),
        use_container_width=True
    )


def numeric_columns(data):

    if data is None:
        return []

    return [
        column
        for column in data.select_dtypes(
            include="number"
        ).columns
        if column not in [
            "MSISDN/Number",
            "MSISDN"
        ]
    ]


def show_distribution(data, title, key):

    columns = numeric_columns(data)

    if not columns:

        st.info("No numerical data available.")
        return

    metric = st.selectbox(
        "Select a metric",
        columns,
        key=key
    )

    values = pd.to_numeric(
        data[metric],
        errors="coerce"
    ).dropna()

    if values.empty:

        st.warning("No valid values available.")
        return

    fig = px.histogram(
        values,
        nbins=30,
        title=title + " - " + metric,
        color_discrete_sequence=[TEAL]
    )

    show_chart(fig)

    c1, c2, c3 = st.columns(3)

    with c1:
        metric_card(
            "Average",
            round(values.mean(), 2)
        )

    with c2:
        metric_card(
            "Minimum",
            round(values.min(), 2)
        )

    with c3:
        metric_card(
            "Maximum",
            round(values.max(), 2)
        )


# ============================================================
# 6. SIDEBAR NAVIGATION
# ============================================================

with st.sidebar:

    st.markdown("# 📡 TellCo")

    st.caption("TELECOM INTELLIGENCE PLATFORM")

    st.markdown("---")

    section = st.radio(
        "MAIN NAVIGATION",
        [
            "Executive Overview",
            "User Overview",
            "User Engagement",
            "User Experience",
            "Customer Satisfaction"
        ]
    )

    st.markdown("---")

    st.markdown("### Project Information")

    st.caption("Telecom Data Analytics")
    st.caption("Customer Behaviour & Experience")
    st.caption("Created by Aditya Tambe")

    st.markdown("---")

    st.caption("Dashboard Version 2.0")


# ============================================================
# 7. EXECUTIVE OVERVIEW
# ============================================================

if section == "Executive Overview":

    page_header(
        "BUSINESS INTELLIGENCE",
        "Executive Overview",
        "A consolidated view of telecom customer engagement, "
        "experience and satisfaction."
    )

    st.subheader("Project Performance Indicators")

    total_engagement = (
        len(engagement)
        if engagement is not None else 0
    )

    total_experience = (
        len(experience)
        if experience is not None else 0
    )

    total_satisfaction = (
        len(satisfaction)
        if satisfaction is not None else 0
    )

    app_count = (
        len(application_report)
        if application_report is not None else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card(
            "Engagement Records",
            f"{total_engagement:,}"
        )

    with c2:
        metric_card(
            "Experience Records",
            f"{total_experience:,}"
        )

    with c3:
        metric_card(
            "Satisfaction Records",
            f"{total_satisfaction:,}"
        )

    with c4:
        metric_card(
            "Applications Analysed",
            f"{app_count:,}"
        )

    st.markdown("---")

    st.subheader("Analytical Areas")

    left, right = st.columns(2)

    with left:

        st.markdown("""
        <div class="info-card">
        <h3>👥 User Overview</h3>
        Understand customer devices, manufacturers
        and application usage patterns.
        </div>

        <div class="info-card">
        <h3>📈 User Engagement</h3>
        Analyse session frequency, duration
        and total data consumption.
        </div>
        """, unsafe_allow_html=True)

    with right:

        st.markdown("""
        <div class="info-card">
        <h3>📶 User Experience</h3>
        Evaluate network performance, throughput,
        latency and TCP retransmission.
        </div>

        <div class="info-card">
        <h3>⭐ Customer Satisfaction</h3>
        Explore analytical satisfaction scores
        and customer groups.
        </div>
        """, unsafe_allow_html=True)

    st.subheader("Data Availability")

    availability = pd.DataFrame({

        "Analysis Module": [
            "User Engagement",
            "User Experience",
            "Customer Satisfaction",
            "Application Usage",
            "Handset Analysis",
            "Manufacturer Analysis"
        ],

        "Status": [
            "Available" if engagement is not None else "Missing",
            "Available" if experience is not None else "Missing",
            "Available" if satisfaction is not None else "Missing",
            "Available" if application_report is not None else "Missing",
            "Available" if handset_report is not None else "Missing",
            "Available" if manufacturer_report is not None else "Missing"
        ]
    })

    st.dataframe(
        availability,
        use_container_width=True
    )


# ============================================================
# 8. USER OVERVIEW
# ============================================================

elif section == "User Overview":

    page_header(
        "CUSTOMER PROFILE ANALYSIS",
        "User Overview",
        "Explore mobile devices, manufacturers and application usage."
    )

    if application_report is not None:

        st.subheader("Application Usage Analysis")

        if (
            "Total_Usage_GB" in application_report.columns
            and "Application" in application_report.columns
        ):

            app_data = application_report.copy()

            app_data["Total_Usage_GB"] = pd.to_numeric(
                app_data["Total_Usage_GB"],
                errors="coerce"
            )

            app_data = app_data.dropna(
                subset=["Total_Usage_GB"]
            )

            fig = px.bar(
                app_data.sort_values(
                    "Total_Usage_GB",
                    ascending=True
                ),
                x="Total_Usage_GB",
                y="Application",
                orientation="h",
                color="Total_Usage_GB",
                color_continuous_scale=[
                    "#B8E1DD",
                    "#2878B5"
                ],
                title="Total Data Consumption by Application"
            )

            show_chart(fig)

            if not app_data.empty:

                st.metric(
                    "Total Application Traffic",
                    str(
                        round(
                            app_data["Total_Usage_GB"].sum(),
                            2
                        )
                    ) + " GB"
                )

        else:

            st.warning(
                "Application report does not contain the expected columns."
            )

    else:

        st.warning("Application usage report not found.")

    st.markdown("---")

    left, right = st.columns(2)

    with left:

        st.subheader("Top 10 Mobile Handsets")

        if handset_report is not None:

            handset_col = (
                "Handset"
                if "Handset" in handset_report.columns
                else "Handset Type"
            )

            count_col = (
                "User_Count"
                if "User_Count" in handset_report.columns
                else "Count"
            )

            if (
                handset_col in handset_report.columns
                and count_col in handset_report.columns
            ):

                fig = px.bar(
                    handset_report.sort_values(
                        count_col,
                        ascending=True
                    ),
                    x=count_col,
                    y=handset_col,
                    orientation="h",
                    title="Most Popular Handsets",
                    color_discrete_sequence=["#2878B5"]
                )

                show_chart(fig, 430)

            else:

                safe_table(
                    handset_report,
                    "handset_table"
                )

        else:

            st.info("Handset report not found.")

    with right:

        st.subheader("Top Manufacturers")

        if manufacturer_report is not None:

            manufacturer_col = (
                "Manufacturer"
                if "Manufacturer" in manufacturer_report.columns
                else "Handset Manufacturer"
            )

            count_col = (
                "User_Count"
                if "User_Count" in manufacturer_report.columns
                else "Count"
            )

            if (
                manufacturer_col in manufacturer_report.columns
                and count_col in manufacturer_report.columns
            ):

                fig = px.pie(
                    manufacturer_report,
                    names=manufacturer_col,
                    values=count_col,
                    hole=0.55,
                    title="Customer Distribution by Manufacturer",
                    color_discrete_sequence=COLORS
                )

                show_chart(fig, 430)

            else:

                safe_table(
                    manufacturer_report,
                    "manufacturer_table"
                )

        else:

            st.info("Manufacturer report not found.")


# ============================================================
# 9. USER ENGAGEMENT
# ============================================================

elif section == "User Engagement":

    page_header(
        "CUSTOMER BEHAVIOUR",
        "User Engagement",
        "Measure customer session frequency, duration "
        "and data consumption."
    )

    if engagement is None:

        st.warning(
            "User engagement data not found. "
            "Check outputs/user_engagement_module_results.csv"
        )

    else:

        c1, c2, c3 = st.columns(3)

        with c1:
            metric_card(
                "Customer Records",
                f"{len(engagement):,}"
            )

        with c2:
            metric_card(
                "Numeric Metrics",
                str(len(numeric_columns(engagement)))
            )

        with c3:
            metric_card(
                "Data Columns",
                str(len(engagement.columns))
            )

        st.markdown("---")

        st.subheader("Engagement Metric Distribution")

        show_distribution(
            engagement,
            "Customer Engagement Distribution",
            "engagement_metric"
        )

        st.markdown("---")

        st.subheader("Customer Engagement Records")

        safe_table(
            engagement,
            "engagement_table"
        )


# ============================================================
# 10. USER EXPERIENCE
# ============================================================

elif section == "User Experience":

    page_header(
        "NETWORK QUALITY ANALYSIS",
        "User Experience",
        "Evaluate network performance, throughput, "
        "latency and retransmission."
    )

    if experience is None:

        st.warning(
            "User experience data not found. "
            "Check outputs/user_experience_module_results.csv"
        )

    else:

        c1, c2, c3 = st.columns(3)

        with c1:
            metric_card(
                "Customer Records",
                f"{len(experience):,}"
            )

        with c2:
            metric_card(
                "Network Metrics",
                str(len(numeric_columns(experience)))
            )

        with c3:
            metric_card(
                "Data Columns",
                str(len(experience.columns))
            )

        st.markdown("---")

        st.subheader("Network Performance Distribution")

        show_distribution(
            experience,
            "Network Experience Distribution",
            "experience_metric"
        )

        st.markdown("---")

        st.subheader("Customer Experience Records")

        safe_table(
            experience,
            "experience_table"
        )


# ============================================================
# 11. CUSTOMER SATISFACTION
# ============================================================

elif section == "Customer Satisfaction":

    page_header(
        "CUSTOMER SENTIMENT ANALYSIS",
        "Customer Satisfaction",
        "Explore analytical satisfaction scores "
        "and customer groups."
    )

    if satisfaction is None:

        st.warning(
            "Customer satisfaction data not found. "
            "Check outputs/customer_satisfaction_module_results.csv"
        )

    else:

        if "Satisfaction_Score" in satisfaction.columns:

            score = pd.to_numeric(
                satisfaction["Satisfaction_Score"],
                errors="coerce"
            ).dropna()

            if not score.empty:

                st.subheader("Satisfaction Score Overview")

                c1, c2, c3 = st.columns(3)

                with c1:
                    metric_card(
                        "Average Satisfaction",
                        round(score.mean(), 3)
                    )

                with c2:
                    metric_card(
                        "Highest Score",
                        round(score.max(), 3)
                    )

                with c3:
                    metric_card(
                        "Lowest Score",
                        round(score.min(), 3)
                    )

                st.markdown("---")

                fig = px.histogram(
                    score,
                    nbins=30,
                    title="Distribution of Satisfaction Scores",
                    color_discrete_sequence=[TEAL]
                )

                show_chart(fig)

            else:

                st.warning(
                    "No valid satisfaction scores are available."
                )

        else:

            st.warning(
                "Satisfaction_Score column was not found."
            )

        if "Satisfaction_Group" in satisfaction.columns:

            st.subheader("Customer Satisfaction Groups")

            group_data = (
                satisfaction["Satisfaction_Group"]
                .value_counts()
                .reset_index()
            )

            group_data.columns = [
                "Satisfaction Group",
                "Customer Count"
            ]

            fig = px.pie(
                group_data,
                names="Satisfaction Group",
                values="Customer Count",
                hole=0.55,
                title="Customer Distribution by Satisfaction Group",
                color_discrete_sequence=COLORS
            )

            show_chart(fig)

        elif "Satisfaction_Cluster" in satisfaction.columns:

            st.subheader("Satisfaction Cluster Distribution")

            cluster_data = (
                satisfaction["Satisfaction_Cluster"]
                .value_counts()
                .reset_index()
            )

            cluster_data.columns = [
                "Cluster",
                "Customer Count"
            ]

            fig = px.bar(
                cluster_data,
                x="Cluster",
                y="Customer Count",
                color="Cluster",
                title="Customers by Satisfaction Cluster",
                color_discrete_sequence=COLORS
            )

            show_chart(fig)

        st.markdown("---")

        st.subheader("Customer Satisfaction Records")

        safe_table(
            satisfaction,
            "satisfaction_table"
        )

        st.info(
            "Important: Satisfaction scores are analytical estimates "
            "derived from engagement and experience metrics. "
            "They are not direct customer survey responses."
        )


# ============================================================
# 12. FOOTER
# ============================================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; padding:15px; color:#718096;">
        <b style="color:#142D4E;">TELLCO TELECOM ANALYTICS</b><br>
        Customer Intelligence | Data Analytics | Business Insights<br>
        Developed by Aditya Tambe
    </div>
    """,
    unsafe_allow_html=True
)
