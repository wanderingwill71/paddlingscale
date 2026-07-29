import streamlit as st

# Configure the web page layout
st.set_page_config(page_title="OC-1 Time Trial Predictor", page_icon="🛶", layout="centered")

st.title("🛶 Custom Distance OC-1 Time Trial Predictor")
st.write("High-Performance Canadian Paddling Analytics Engine — Scalable from 100m to 500m")
st.markdown("---")

# Section 1: Custom Event Selection
st.markdown("### 🎯 Race Parameters")
distance = st.slider("Select OC-1 Time Trial Distance (meters)", min_value=100, max_value=500, value=330, step=10)

# Section 2: Organized Athlete Input Layout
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

# The Predictive Analytics Engine Button
if st.button("🚀 Calculate Estimated Performance", type="primary"):
    
    # 🧠 COACH'S ENGINE BIOMECHANICAL COEFFICIENTS
    # Power-to-weight calculation
    strength_to_weight = (bench_press + bench_row) / weight
    
    # Calculate BMI to evaluate leverage and hull drag
    height_m = height / 100.0
    bmi = weight / (height_m ** 2)
    
    # Anaerobic decay profile (2min vs 4min work comparison)
    decay_rate = perg_4min / (perg_2min * 2)
    
    # ⏱️ DYNAMIC DISTANCE PACING FRAMEWORK
    # Establish a dynamic base time per meter that increments slightly for fatigue as distance stretches
    fatigue_curve_factor = 1.0 + ((distance - 100) / 400) * 0.05
    
    if sex == "Male":
        base_seconds_per_meter = (104.5 / 330.0) * fatigue_curve_factor
        strength_modifier = (strength_to_weight * 3.8) * (distance / 330.0)
        leverage_modifier = ((height - 180) * 0.08) * (distance / 330.0)
    else:
        base_seconds_per_meter = (118.8 / 330.0) * fatigue_curve_factor
        strength_modifier = (strength_to_weight * 4.1) * (distance / 330.0)
        leverage_modifier = ((height - 168) * 0.10) * (distance / 330.0)

    # Base calculated seconds scaled accurately to the user's distance selection
    base_seconds = base_seconds_per_meter * distance

    # Erg capacity conversion: 100m sprint values favor the 2min erg, 500m tilts heavier onto 4min endurance stability
    endurance_blend = (distance - 100) / 400.0  # 0.0 at 100m, 1.0 at 500m
    erg_performance = (perg_2min * (1.0 - endurance_blend)) + ((perg_4min / 2.0) * endurance_blend)
    erg_modifier = (erg_performance / 10) * 0.45 * (distance / 330.0)
    
    # Technical stroke execution adjustments
    tech_penalty = 1.0 if tech == "Elite (National)" else (1.07 if tech == "Intermediate (Club)" else 1.20)
    
    # Final Formula Assembly
    final_estimated_time = (base_seconds - strength_modifier - erg_modifier - leverage_modifier) * tech_penalty
    
    # Guard against impossible math outcomes for elite metrics
    if final_estimated_time < (distance * 0.15): 
        final_estimated_time = distance * 0.15
        
    # Convert absolute seconds cleanly into clock format (MM:SS.hh)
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
        
    st.info(f"**Coaching Staff Note:** Distance set to **{distance}m**. Sprints under 200m emphasize raw explosive power-to-weight ({strength_to_weight:.2f}x). Distances over 300m depend heavily on the pacing profile and Anaerobic Decay Rate (**{decay_rate:.2%}**).")
