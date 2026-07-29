import streamlit as st

# Configure the web page layout
st.set_page_config(page_title="OC-1 Time Trial Predictor", page_icon="🛶", layout="centered")

st.title("🛶 Calibrated OC-1 Time Trial Predictor")
st.write("High-Performance Canadian Paddling Analytics Engine — Calibrated for Masters & Senior Metrics")
st.markdown("---")

# Section 1: Custom Event Selection
st.markdown("### 🎯 Race Parameters")
distance = st.slider("Select OC-1 Time Trial Distance (meters)", min_value=100, max_value=500, value=150, step=10)

# Section 2: Organized Athlete Input Layout
st.markdown("### 👤 Athlete Profile")
col1, col2, col3, col4 = st.columns(4)
with col1:
    sex = st.selectbox("Biological Sex", ["Male", "Female"])
with col2:
    age = st.number_input("Age", min_value=12, max_value=80, value=55, step=1)
with col3:
    weight = st.number_input("Weight (kg)", min_value=40.0, max_value=140.0, value=101.0, step=0.5)
with col4:
    height = st.number_input("Height (cm)", min_value=130.0, max_value=220.0, value=170.0, step=0.5)

st.markdown("### 🏋️‍♂️ Dry-Land Strength Metrics (3-Rep Max)")
col5, col6, col7 = st.columns(3)
with col5:
    bench_press = st.number_input("3RM Bench Press (lbs)", min_value=45, max_value=500, value=235)
with col6:
    bench_row = st.number_input("3RM Bench Row (lbs)", min_value=45, max_value=500, value=215)
with col7:
    tech = st.selectbox("Water Technique Level", ["Elite (National)", "Intermediate (Club)", "Novice"], index=1)

st.markdown("### 🚣‍♂️ Paddle Ergometer (PERG) Specific Capacity")
col8, col9 = st.columns(2)
with col8:
    perg_2min = st.number_input("2-Minute PERG Distance (meters)", min_value=200, max_value=700, value=480)
with col9:
    perg_4min = st.number_input("4-Minute PERG Distance (meters)", min_value=400, max_value=1300, value=910)

# The Predictive Analytics Engine Button
if st.button("🚀 Calculate Estimated Performance", type="primary"):
    
    # 🧠 COACH'S ENGINE: BIOMECHANICAL FACTORING
    strength_to_weight = (bench_press + bench_row) / weight
    
    # Calculate BMI to evaluate height-to-weight hull drag displacement
    height_m = height / 100.0
    bmi = weight / (height_m ** 2)
    
    # Anaerobic decay profile
    decay_rate = perg_4min / (perg_2min * 2)
    
    # ⏱️ VELOCITY ENGINE & DRAG SCALING
    # Base velocity pacing per meter (re-calibrated to realistic senior/open elite thresholds)
    base_pace_per_meter = 0.232 if sex == "Male" else 0.264
    theoretical_clean_time = base_pace_per_meter * distance
    
    # ⚖️ HULL DISPLACEMENT DRAG PENALTY
    # If BMI exceeds 27.5, the boat sits deeper in the water, increasing surface drag.
    if bmi > 27.5:
        drag_penalty = (bmi - 27.5) * 0.11 * (distance / 150.0)
    else:
        drag_penalty = 0.0

    # 👴 MASTERS AGE ATTENUATION MODIFIER
    # Fast-twitch decline penalizes acceleration curves over short sprint distances
    if age > 35:
        age_penalty = (age - 35) * 0.12 * (1.5 - (distance / 500.0))
    else:
        age_penalty = 0.0

    # 💪 STRENGTH AND LEVERAGE CREDITS (Scaled down to prevent over-favoring)
    strength_discount = (strength_to_weight * 0.95) * (distance / 150.0)
    
    # Height reach adjustments
    if sex == "Male":
        leverage_modifier = ((height - 180) * 0.04) * (distance / 150.0)
    else:
        leverage_modifier = ((height - 168) * 0.05) * (distance / 150.0)

    # 🚣‍♂️ ERG PERFORMANCE TRANSLATION
    endurance_blend = (distance - 100) / 400.0
    erg_performance = (perg_2min * (1.0 - endurance_blend)) + ((perg_4min / 2.0) * endurance_blend)
    erg_discount = (erg_performance / 100) * 0.35 * (distance / 150.0)
    
    # Assemble raw physical timeline before technical skills apply
    subtotal_seconds = theoretical_clean_time + drag_penalty + age_penalty - strength_discount - leverage_modifier - erg_discount
    
    # Technical stroke adjustments
    tech_penalty = 1.0 if tech == "Elite (National)" else (1.09 if tech == "Intermediate (Club)" else 1.24)
    final_estimated_time = subtotal_seconds * tech_penalty
    
    # Hard absolute floor safety cap for sprint baselines
    if final_estimated_time < (distance * 0.20): 
        final_estimated_time = distance * 0.20
        
    # Convert absolute seconds into clean racetrack timing layout (MM:SS.hh)
    minutes = int(final_estimated_time // 60)
    seconds = final_estimated_time % 60
    
    # Present data cards to user
    st.markdown("---")
    st.subheader(f"🎯 Target Performance Projections ({distance}m)")
    
    col_res1, col_res2, col_res3 = st.columns(3)
    with col_res1:
        st.metric(label=f"Estimated {distance}m Time", value=f"{minutes:02d}:{seconds:05.2f}")
    with col_res2:
        st.metric(label="Strength-to-Weight", value=f"{strength_to_weight:.2f}x")
    with col_res3:
        st.metric(label="Paddler BMI Profile", value=f"{bmi:.1f}")
        
    st.info(f"**Coaching Staff Note:** Model calibrated using real-world testing baselines. Hull Drag Penalty factored at **+{drag_penalty:.1f}s** due to displacement volume, and Masters Age Attenuation accounted at **+{age_penalty:.1f}s**.")
