# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import joblib

# # -----------------------
# # PAGE CONFIG
# # -----------------------

# st.set_page_config(
#     page_title="Fleet Optimization System",
#     layout="wide"
# )

# # -----------------------
# # LOAD DATASET
# # -----------------------

# df = pd.read_csv("fleet_data.csv")

# # -----------------------
# # LOAD ML MODELS
# # -----------------------

# fuel_model = joblib.load("models/fuel_model.pkl")
# maintenance_model = joblib.load("models/maintenance_model.pkl")

# # -----------------------
# # TITLE
# # -----------------------

# st.title("ML-Driven Predictive Fleet Optimization")
# st.subheader("Retail Supply Chain Transportation & Maintenance Intelligence")

# # -----------------------
# # SIDEBAR INPUTS
# # -----------------------

# st.sidebar.header("Vehicle Input Parameters")

# vehicle_age = st.sidebar.slider(
#     "Vehicle Age",
#     1,
#     15,
#     5
# )

# engine_size = st.sidebar.slider(
#     "Engine Size",
#     1.0,
#     6.0,
#     3.0
# )

# avg_distance = st.sidebar.slider(
#     "Average Daily Distance",
#     50,
#     500,
#     200
# )

# trips_per_day = st.sidebar.slider(
#     "Trips Per Day",
#     1,
#     15,
#     6
# )

# avg_load = st.sidebar.slider(
#     "Average Load Weight",
#     500,
#     5000,
#     2000
# )

# avg_speed = st.sidebar.slider(
#     "Average Speed",
#     20,
#     120,
#     50
# )

# idle_time = st.sidebar.slider(
#     "Idle Time Hours",
#     0.0,
#     8.0,
#     2.0
# )

# utilization = st.sidebar.slider(
#     "Vehicle Utilization %",
#     40,
#     100,
#     80
# )

# odometer = st.sidebar.slider(
#     "Odometer Reading",
#     10000,
#     200000,
#     60000
# )

# service_days = st.sidebar.slider(
#     "Days Since Last Service",
#     1,
#     180,
#     60
# )

# breakdowns = st.sidebar.slider(
#     "Breakdowns Last Year",
#     0,
#     10,
#     2
# )

# downtime = st.sidebar.slider(
#     "Downtime Hours",
#     0,
#     50,
#     10
# )

# engine_temp = st.sidebar.slider(
#     "Engine Temperature",
#     70,
#     130,
#     95
# )

# # -----------------------
# # PREDICTIONS
# # -----------------------

# fuel_input = np.array([[
#     vehicle_age,
#     engine_size,
#     avg_distance,
#     trips_per_day,
#     avg_load,
#     avg_speed,
#     idle_time,
#     utilization
# ]])

# fuel_prediction = fuel_model.predict(fuel_input)[0]

# maint_input = np.array([[
#     vehicle_age,
#     odometer,
#     service_days,
#     breakdowns,
#     downtime,
#     engine_temp
# ]])

# maintenance_prediction = maintenance_model.predict(maint_input)[0]

# # -----------------------
# # STRESS SCORE
# # -----------------------

# stress_score = (avg_load * trips_per_day) / 1000

# # -----------------------
# # KPI METRICS
# # -----------------------

# col1, col2, col3 = st.columns(3)

# with col1:
#     st.metric(
#         "Predicted Fuel Consumption",
#         f"{fuel_prediction:.2f} L/day"
#     )

# with col2:
#     st.metric(
#         "Predicted Maintenance Cost",
#         f"₹ {maintenance_prediction:.0f}"
#     )

# with col3:
#     st.metric(
#         "Fleet Stress Score",
#         f"{stress_score:.1f}"
#     )

# # -----------------------
# # STRESS LEVEL
# # -----------------------

# st.subheader("Vehicle Stress Analysis")

# if stress_score < 10:
#     st.success("Low Stress Vehicle")

# elif stress_score < 20:
#     st.warning("Medium Stress Vehicle")

# else:
#     st.error("High Stress Vehicle")

# # -----------------------
# # FUEL ANALYSIS CHART
# # -----------------------

# st.subheader("Fuel Consumption Analysis")

# fig, ax = plt.subplots(figsize=(6, 4))

# vehicles = ["Current Vehicle"]
# fuel_values = [fuel_prediction]

# ax.bar(vehicles, fuel_values)

# ax.set_ylabel("Fuel Consumption")
# ax.set_title("Predicted Fuel Usage")

# st.pyplot(fig)

# # -----------------------
# # MAINTENANCE ANALYSIS
# # -----------------------

# st.subheader("Maintenance Intelligence")

# if maintenance_prediction < 15000:
#     st.success("Low Maintenance Burden")

# elif maintenance_prediction < 35000:
#     st.warning("Moderate Maintenance Burden")

# else:
#     st.error("High Maintenance Burden")

# # -----------------------
# # DATASET VIEW
# # -----------------------

# st.subheader("Fleet Dataset")

# st.dataframe(df)

# # -----------------------
# # AI RECOMMENDATIONS
# # -----------------------

# st.subheader("AI Recommendations")

# recommendations = []

# if fuel_prediction > 35:
#     recommendations.append(
#         "Reduce vehicle load to optimize fuel efficiency"
#     )

# if maintenance_prediction > 40000:
#     recommendations.append(
#         "Schedule preventive maintenance immediately"
#     )

# if idle_time > 4:
#     recommendations.append(
#         "Reduce idle time to decrease fuel wastage"
#     )

# if utilization > 90:
#     recommendations.append(
#         "Vehicle is over-utilized. Consider fleet rotation"
#     )

# if len(recommendations) == 0:
#     recommendations.append(
#         "Vehicle operating efficiently"
#     )

# for rec in recommendations:
#     st.write(f"✅ {rec}")


import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import joblib

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Fleet Optimization Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# LOAD DATA
# =====================================================

df = pd.read_csv("fleet_management_dataset.csv")

fuel_model = joblib.load("models/fuel_model.pkl")
maintenance_model = joblib.load("models/maintenance_model.pkl")

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.main {
    background-color: #f5f7fa;
}

.block-container {
    padding-top: 2rem;
}

h1, h2, h3 {
    color: #1f2937;
}

.metric-card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# HEADER
# =====================================================

st.markdown("""
<h1 style='
    font-size:37px;
    color:#1f2937;
    margin-bottom:0px;
'>
ML-Driven Fleet Optimization System
</h1>
""", unsafe_allow_html=True)
st.markdown("""
Predictive Transportation Intelligence for Retail Supply Chains
""")

# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("📌 Navigation")

page = st.sidebar.radio(
    "Go To",
    [
        "Vehicle Input",
        "Prediction Dashboard"
    ]
)

# =====================================================
# SESSION STATE
# =====================================================

if "predicted" not in st.session_state:
    st.session_state.predicted = False

# =====================================================
# VEHICLE INPUT PAGE
# =====================================================

if page == "Vehicle Input":

    st.markdown("""
    <h2 style='
        font-size:28px;
        color:#1f2937;
        margin-bottom:10px;
    '>
    Vehicle Input Form
    </h2>
    """, unsafe_allow_html=True)

    with st.form("prediction_form"):

        col1, col2 = st.columns(2)

        with col1:

            vehicle_age = st.slider(
                "Vehicle Age",
                1,
                15,
                5
            )

            engine_size = st.slider(
                "Engine Size",
                1.0,
                6.0,
                3.0
            )

            avg_distance = st.slider(
                "Average Daily Distance",
                50,
                500,
                200
            )

            trips_per_day = st.slider(
                "Trips Per Day",
                1,
                15,
                6
            )

            avg_load = st.slider(
                "Average Load Weight",
                500,
                5000,
                2000
            )

        with col2:

            avg_speed = st.slider(
                "Average Speed",
                20,
                120,
                50
            )

            idle_time = st.slider(
                "Idle Time Hours",
                0.0,
                8.0,
                2.0
            )

            utilization = st.slider(
                "Vehicle Utilization %",
                40,
                100,
                80
            )

            odometer = st.slider(
                "Odometer Reading",
                10000,
                200000,
                60000
            )

            service_days = st.slider(
                "Days Since Last Service",
                1,
                180,
                60
            )

        breakdowns = st.slider(
            "Breakdowns Last Year",
            0,
            10,
            2
        )

        downtime = st.slider(
            "Downtime Hours",
            0,
            50,
            10
        )

        engine_temp = st.slider(
            "Engine Temperature",
            70,
            130,
            95
        )

        submitted = st.form_submit_button("Predict")

        if submitted:

            # ============================================
            # MODEL INPUTS
            # ============================================

            fuel_input = np.array([[
                vehicle_age,
                engine_size,
                avg_distance,
                trips_per_day,
                avg_load,
                avg_speed,
                idle_time,
                utilization
            ]])

            maint_input = np.array([[
                vehicle_age,
                odometer,
                service_days,
                breakdowns,
                downtime,
                engine_temp
            ]])

            # ============================================
            # PREDICTIONS
            # ============================================

            fuel_prediction = fuel_model.predict(fuel_input)[0]

            maintenance_prediction = maintenance_model.predict(
                maint_input
            )[0]

            stress_score = (
                avg_load * trips_per_day
            ) / 1000

            # ============================================
            # SAVE SESSION
            # ============================================

            st.session_state.predicted = True

            st.session_state.fuel_prediction = fuel_prediction

            st.session_state.maintenance_prediction = (
                maintenance_prediction
            )

            st.session_state.stress_score = stress_score

            st.session_state.idle_time = idle_time

            st.session_state.utilization = utilization

            st.success(
                "Prediction completed successfully!"
            )
     # =====================================================
# PREDICTION DASHBOARD
# =====================================================

elif page == "Prediction Dashboard":
    st.subheader("📊 Fleet Prediction Dashboard")
    if st.session_state.predicted:

        fuel_prediction = st.session_state.fuel_prediction
        maintenance_prediction = (
            st.session_state.maintenance_prediction
        )
        stress_score = st.session_state.stress_score

        # =================================================
        # TOP KPI CARDS
        # =======================s==========================

        col1, col2, col3 = st.columns(3)
        st.markdown("""
        <style>
        /* Metric value size */
        div[data-testid="stMetricValue"] {
            font-size: 25px !important;
        }

        /* Metric label size */
        div[data-testid="stMetricLabel"] {
            font-size: 20px !important;
        }
        </style>
        """, unsafe_allow_html=True)

        with col1:
            st.metric(
                "⛽ Fuel Usage",
                f"{fuel_prediction:.2f} L/day"
            )

        with col2:
            st.metric(
                "🛠 Maintenance Cost",
                f"₹ {maintenance_prediction:.0f}"
            )

        with col3:
            st.metric(
                "🚨 Stress Score",
                f"{stress_score:.1f}"
            )

        st.divider()

        # =================================================
        # TABS
        # =================================================

        tab1, tab2, tab3 = st.tabs([
            "📈 Health Indicators",
            "📊 Analytics",
            "🤖 AI Insights"
        ])

        # =================================================
        # TAB 1 - HEALTH
        # =================================================

        with tab1:

            st.subheader("Fleet Health Indicators")

            fuel_percent = min(
                int((fuel_prediction / 50) * 100),
                100
            )

            maintenance_percent = min(
                int((maintenance_prediction / 50000) * 100),
                100
            )

            stress_percent = min(
                int((stress_score / 30) * 100),
                100
            )

            col1, col2, col3 = st.columns(3)
            with col1:

                st.markdown("""
                <div style="
                    font-size:20px;
                    font-weight:600;
                    color:#374151;
                    margin-bottom:10px;
                ">
                    ⛽ Fuel Usage
                </div>
                """, unsafe_allow_html=True)

                st.progress(fuel_percent)

                st.write(f"{fuel_percent}%")

                if fuel_percent > 70:
                    st.error("High Fuel Consumption")
                else:
                    st.success("Fuel Usage Normal")


            with col2:

                st.markdown("""
                <div style="
                    font-size:20px;
                    font-weight:600;
                    color:#374151;
                    margin-bottom:10px;
                ">
                    🛠 Maintenance
                </div>
                """, unsafe_allow_html=True)

                st.progress(maintenance_percent)

                st.write(f"{maintenance_percent}%")

                if maintenance_percent > 70:
                    st.error("High Maintenance Risk")
                else:
                    st.success("Maintenance Stable")


            with col3:

                st.markdown("""
                <div style="
                    font-size:20px;
                    font-weight:600;
                    color:#374151;
                    margin-bottom:10px;
                ">
                    🚨 Stress Level
                </div>
                """, unsafe_allow_html=True)

                st.progress(stress_percent)

                st.write(f"{stress_percent}%")

                if stress_percent > 70:
                    st.error("High Operational Stress")
                else:
                    st.success("Stress Under Control")

        # =================================================
        # TAB 2 - ANALYTICS
        # =================================================

        with tab2:

            col1, col2 = st.columns(2)

            # ---------------------------------------------
            # BAR CHART
            # ---------------------------------------------

            with col1:

                st.subheader("Operational Metrics")

                fig, ax = plt.subplots(figsize=(6, 4))

                metrics = [
                    "Fuel",
                    "Maintenance",
                    "Stress"
                ]

                values = [
                    fuel_prediction,
                    maintenance_prediction / 1000,
                    stress_score
                ]

                bars = ax.bar(metrics, values)

                ax.set_title("Fleet Performance")

                st.pyplot(fig)

            # ---------------------------------------------
            # LINE CHART
            # ---------------------------------------------

            with col2:

                st.subheader("Performance Trend")

                trend_data = pd.DataFrame({
                    "Stage": [
                        "Fuel",
                        "Maintenance",
                        "Stress"
                    ],
                    "Value": [
                        fuel_prediction,
                        maintenance_prediction / 1000,
                        stress_score
                    ]
                })

                st.line_chart(
                    trend_data.set_index("Stage")
                )

            st.divider()

            # ---------------------------------------------
            # AREA CHART
            # ---------------------------------------------

            st.subheader("Fleet Efficiency Overview")

            chart_df = pd.DataFrame({
                "Metrics": [
                    "Efficiency",
                    "Risk"
                ],
                "Values": [
                    max(100 - stress_percent, 10),
                    stress_percent
                ]
            })

            st.area_chart(
                chart_df.set_index("Metrics")
            )

        # =================================================
        # TAB 3 - AI INSIGHTS
        # =================================================

        with tab3:

            st.subheader("🤖 AI Fleet Intelligence")

            if stress_score > 20:

                st.error(
                    """
                    High operational stress detected.
                    
                    AI Suggestion:
                    - Reduce trip frequency
                    - Balance vehicle load
                    - Rotate fleet assignments
                    """
                )

            elif stress_score > 10:

                st.warning(
                    """
                    Moderate stress detected.
                    
                    AI Suggestion:
                    - Monitor utilization
                    - Improve route efficiency
                    """
                )

            else:

                st.success(
                    """
                    Vehicle operating efficiently.
                    
                    AI Suggestion:
                    - Continue current operations
                    - Maintain preventive servicing
                    """
                )

            # ---------------------------------------------
            # FUEL INSIGHT
            # ---------------------------------------------

            if fuel_prediction > 35:

                st.warning(
                    """
                    Fuel efficiency below optimal range.
                    
                    Recommended:
                    - Reduce idle time
                    - Optimize routes
                    - Avoid overloading
                    """
                )

            # ---------------------------------------------
            # MAINTENANCE INSIGHT
            # ---------------------------------------------

            if maintenance_prediction > 40000:

                st.error(
                    """
                    High maintenance burden predicted.
                    
                    Recommended:
                    - Immediate inspection
                    - Preventive servicing
                    - Engine diagnostics
                    """
                )

    else:

        st.warning(
            "Please generate predictions first."
        )