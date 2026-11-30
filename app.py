
import streamlit as st
import numpy as np
import plotly.graph_objects as go

# =====================================
# PAGE SETTINGS
# =====================================

st.set_page_config(
    page_title="Biomedical Sensor Laboratory",
    page_icon="🧬",
    layout="wide"
)

# =====================================
# DESIGN
# =====================================

st.markdown("""
<style>
.stApp {
    background: #0B1624;
    color: #EDF5FA;
}
[data-testid="stSidebar"] {
    background: #142538;
}
h1 {
    color: #36D6CF !important;
    font-weight: 800;
}
h2, h3 {
    color: #EDF5FA !important;
}
div[data-testid="stMetric"] {
    background: #142538;
    padding: 20px;
    border: 1px solid #31485C;
    border-radius: 14px;
}
div[data-testid="stMetricValue"] {
    color: #36D6CF;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# SENSOR MATHEMATICAL MODELS
# =====================================

RH = np.linspace(0, 100, 501)
T_REF = 25

def capacitive(rh, temp):
    return 100 * (1 + 0.012 * rh) * (
        1 + 0.0015 * (temp - T_REF)
    )

def impedance(rh, temp):
    return 10_000_000 * np.exp(-0.035 * rh) * np.exp(
        -0.012 * (temp - T_REF)
    )

def infrared(rh, temp):
    return 100 * (
        1 - np.exp(
            -0.018 * rh * (1 + 0.002 * (temp - T_REF))
        )
    )

# =====================================
# HEADER
# =====================================

st.markdown(
    "<h1 style='text-align:center;'>"
    "BIOMEDICAL SENSOR MONITORING</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:#91A8BB;'>"
    "CLINICAL SENSOR LABORATORY | HUMIDITY ANALYSIS SYSTEM"
    "</p>",
    unsafe_allow_html=True
)

st.markdown("---")

# =====================================
# SIDEBAR CONTROL
# =====================================

st.sidebar.markdown("# 🧬 BIO / TECH")
st.sidebar.markdown("### SENSOR CONTROL PANEL")

rh = st.sidebar.slider(
    "Namlik (%)",
    min_value=0,
    max_value=100,
    value=50
)

temp = st.sidebar.slider(
    "Harorat (°C)",
    min_value=0,
    max_value=50,
    value=25
)

st.sidebar.markdown("---")
st.sidebar.success("SYSTEM ACTIVE")
st.sidebar.caption("Biomedical Engineering Laboratory")

# =====================================
# CALCULATIONS
# =====================================

C = capacitive(rh, temp)
R = impedance(rh, temp) / 1e6
IR = infrared(rh, temp)

# =====================================
# RESULTS CARDS
# =====================================

st.subheader("LIVE SENSOR MEASUREMENTS")

c1, c2, c3 = st.columns(3)

c1.metric(
    "CAPACITIVE SENSOR",
    f"{C:.2f} pF"
)

c2.metric(
    "IMPEDANCE SENSOR",
    f"{R:.3f} MΩ"
)

c3.metric(
    "INFRARED ANALYZER",
    f"{IR:.2f} %"
)

st.markdown("---")

# =====================================
# GRAPH FUNCTION
# =====================================

def create_graph(x, y, color, title, ylabel, point_x, point_y):

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=x,
        y=y,
        mode="lines",
        line=dict(
            color=color,
            width=3
        ),
        name=title
    ))

    fig.add_trace(go.Scatter(
        x=[point_x],
        y=[point_y],
        mode="markers",
        marker=dict(
            color="#F5B96B",
            size=13,
            line=dict(
                color="white",
                width=2
            )
        ),
        name="Current measurement"
    ))

    fig.update_layout(
        title=dict(
            text=title,
            font=dict(size=17, color=color)
        ),
        xaxis_title="Humidity (%)",
        yaxis_title=ylabel,
        paper_bgcolor="#0B1624",
        plot_bgcolor="#142538",
        font=dict(color="#EDF5FA"),
        height=400,
        margin=dict(l=35, r=20, t=60, b=45),
        hovermode="x unified"
    )

    fig.update_xaxes(
        gridcolor="#31485C",
        range=[0, 100]
    )

    fig.update_yaxes(
        gridcolor="#31485C"
    )

    return fig

# =====================================
# THREE SENSOR GRAPHS
# =====================================

st.subheader("SENSOR RESPONSE ANALYSIS")

col1, col2, col3 = st.columns(3)

with col1:
    st.plotly_chart(
        create_graph(
            RH,
            capacitive(RH, temp),
            "#36D6CF",
            "Capacitive Sensor",
            "Capacitance (pF)",
            rh,
            C
        ),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        create_graph(
            RH,
            impedance(RH, temp) / 1e6,
            "#B39DDB",
            "Impedance Sensor",
            "Resistance (MΩ)",
            rh,
            R
        ),
        use_container_width=True
    )

with col3:
    st.plotly_chart(
        create_graph(
            RH,
            infrared(RH, temp),
            "#72D6A0",
            "Infrared Analyzer",
            "Absorption (%)",
            rh,
            IR
        ),
        use_container_width=True
    )

# =====================================
# MONITORING INFORMATION
# =====================================

st.markdown("---")

st.subheader("ENVIRONMENTAL MONITORING")

m1, m2 = st.columns(2)

with m1:
    st.info(f"Relative Humidity: {rh}%")

with m2:
    st.info(f"Temperature: {temp} °C")

st.markdown("---")

st.markdown(
    "<p style='text-align:center;color:#91A8BB;'>"
    "BIOMEDICAL ENGINEERING | SENSOR SIMULATION PROJECT"
    "</p>",
    unsafe_allow_html=True
)
