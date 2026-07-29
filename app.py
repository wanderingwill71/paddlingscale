import streamlit as st

# Configure the web page layout
st.set_page_config(page_title="OC-1 330m Predictor", page_icon="🛶", layout="centered")

st.title("🛶 OC-1 330m Time Trial Predictor")
st.write("High-Performance Canadian Paddling Analytics Engine — Specialized for 330m Sprint Metrics")
st.markdown("---")

# Organized Input Layout split into sections
st.markdown("### 👤 Athlete Profile")
col1, col2, col3, col4 = st.columns(4)
with col1:
    sex = st.selectbox("Biological Sex", ["Male", "Female"])
with col2:
    age = st.number_input("Age", min_value=12, max_value=80, value=24, step=1)
with col3:
    weight = st.number_input("Weight (kg)", min_value=40.0, max_value=140.0, value=75.0, step=0.5)
with col4:
    height = st.number_input("Height (cm)", min_value=130.0, max_value=220.0, value=178.0, step=0.5)

st.markdown("### 🏋️‍♂️ Dry-Land Strength Metrics (3-Rep Max)")
col5, col6, col7 = st.columns(3)
with col5:
    bench_press = st.number_input("3RM Bench Press (lbs)", min_value=45, max_value=400, value=135)
with col6:
    bench_row = st.number_input("3RM Bench Row (lbs)", min_value=45, max_value=400, value=145)
with col7:
    tech = st.selectbox("Water Technique Level", ["Elite (National)", "Intermediate (Club)", "Novice"])

st.markdown("### 🚣‍♂️ Paddle Ergometer (PERG) Specific Capacity")
col8, col9 = st.columns(2)
with col8:
    perg_2min = st.number_input("2-Minute PERG Distance (meters)", min_value=200, max_value=700, value=510)
with col9:
    perg_4min = st.number_input("4-Minute PERG Distance (meters)", min_value=400, max_value=1300, value=980)

# The Predictive Analytics Button
if st.button("🚀 Calculate Estimated 330m Time", type="primary"):
    
    # 🧠 COACH'S ENGINE BIOMECHANICAL COEFFICIENTS
    # Power-to-weight calculation
    strength_to_weight = (bench_press + bench_row) / weight
    
    # Calculate BMI to evaluate leverage and hull drag (Height in meters)
    height_m = height / 100.0
    bmi = weight / (height_m ** 2)
    
    # Anaerobic decay profile (2min vs 4min work comparison)
    decay_rate = perg_4min / (perg_2min * 2)
    
    # Sex-adjusted baseline scales expanded for 330 meters (estimating roughly 10-15 seconds longer than 300m)
    if sex == "Male":
        base_seconds = 104.5
        strength_modifier = strength_to_weight * 3.8
        # Leverage bonus: Taller paddlers get a stroke-length discount if their weight is well distributed
        leverage_modifier = (height - 180) * 0.08 
    else:
        base_seconds = 118.8
        strength_modifier = strength_to_weight * 4.1
        leverage_modifier = (height - 168) * 0.10

    # Erg engine translation to water displacement
    erg_modifier = (perg_2min / 10) * 0.45
    
    # Structural execution adjustment based on technical efficiency penalties
    tech_penalty = 1.0 if tech == "Elite (National)" else (1.07 if tech == "Intermediate (Club)" else 1.20)
    
    # Final Formula Assembly incorporating height and 330m scaling factors
    final_estimated_time = (base_seconds - strength_modifier - erg_modifier - leverage_modifier) * tech_penalty
    
    # Convert absolute seconds cleanly into clock format (MM:SS.hh)
    minutes = int(final_estimated_time // 60)
    seconds = final_estimated_time % 60
    
    # Present data cards to user
    st.markdown("---")
    st.subheader("Target Performance Projections")
    
    col_res1, col_res2, col_res3 = st.columns(3)
    with col_res1:
        st.metric(label="Estimated 330m Time", value=f"{minutes:02d}:{seconds:05.2f}")
    with col_res2:
        st.metric(label="Strength-to-Weight", value=f"{strength_to_weight:.2f}x")
    with col_res3:
        st.metric(label="Paddler BMI Profile", value=f"{bmi:.1f}")
        
    st.info(f"**Coaching Staff Note:** Taller lever arms ({height:.1f} cm) change target catch mechanics. Calculated Anaerobic Decay Rate is **{decay_rate:.2%}**.")
