import streamlit as st

# Configure the web page look
st.set_page_config(page_title="OC-1 330m Predictor", page_icon="🛶", layout="centered")

st.title("🛶 OC-1 330m Time Trial Predictor")
st.write("High-Performance Canadian Paddling Analytics Engine")
st.markdown("---")

# Organized Input Layout using columns
col1, col2, col3 = st.columns(3)
with col1:
    sex = st.selectbox("Biological Sex", ["Male", "Female"])
    age = list(range(15, 75))
    selected_age = st.selectbox("Age", age, index=15)
with col2:
    weight = st.number_input("Weight (kg)", min_value=40.0, max_value=140.0, value=75.0, step=0.5)
    tech = st.selectbox("OC-1 Boat Control", ["Elite (National)", "Intermediate (Club)", "Novice"])
with col3:
    bench_press = st.number_input("3RM Bench Press (lbs)", min_value=45, max_value=400, value=135)
    bench_row = st.number_input("3RM Bench Row (lbs)", min_value=45, max_value=400, value=145)

st.markdown("### 🚣‍♂️ Paddle Ergometer (PERG) Metrics")
col4, col5 = st.columns(2)
with col4:
    perg_2min = st.number_input("2-Minute PERG Distance (meters)", min_value=200, max_value=700, value=510)
with col5:
    perg_4min = st.number_input("4-Minute PERG Distance (meters)", min_value=400, max_value=1300, value=980)

# The Predictive Analytics Button
if st.button("🚀 Calculate Estimated 330m Time", type="primary"):
    
    # 🧠 COACH'S ENGINE: Baseline calculations & power-to-weight transformations
    strength_to_weight = (bench_press + bench_row) / weight
    decay_rate = perg_4min / (perg_2min * 2)  # Gauges aerobic vs anaerobic capacity
    
    # Sex-adjusted baseline calculations
    if sex == "Male":
        base_seconds = 95.0
        strength_modifier = strength_to_weight * 3.5
    else:
        base_seconds = 108.0
        strength_modifier = strength_to_weight * 3.8
        
    # Erg performance modifier
    erg_modifier = (perg_2min / 10) * 0.4
    
    # Technical efficiency penalty on the water
    tech_penalty = 1.0 if tech == "Elite (National)" else (1.08 if tech == "Intermediate (Club)" else 1.22)
    
    # Final Formula Assembly
    final_estimated_time = (base_seconds - strength_modifier - erg_modifier) * tech_penalty
    
    # Convert seconds cleanly into an absolute track time (MM:SS.hh)
    minutes = int(final_estimated_time // 60)
    seconds = final_estimated_time % 60
    
    # Output the calculations cleanly onto the screen
    st.markdown("---")
    st.subheader("🎯 Predicted Performance Results")
    st.metric(label="Estimated 330m Time", value=f"{minutes:02d}:{seconds:05.2f}")
    st.info(f"**Paddler Analytics Summary:** Strength-to-Weight Factor is **{strength_to_weight:.2f}**, and the calculated Anaerobic Decay Rate is **{decay_rate:.2%}**.")
