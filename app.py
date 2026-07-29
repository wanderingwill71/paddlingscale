import streamlit as st
import pandas as pd
from datetime import datetime

# Initialize permanent session storage for paddler history if it doesn't exist yet
if "paddler_history" not in st.session_state:
    st.session_state.paddler_history = []

# --- PAGE 1: THE DATA INPUT & CALCULATION ENGINE ---
def run_calculator_page():
    st.title("🛶 Calibrated OC-1 Time Trial Predictor")
    st.write("High-Performance Canadian Paddling Analytics Engine — Calibrated for Masters & Senior Metrics")
    st.markdown("---")

    # Section 1: Custom Event Selection
    st.markdown("### 🎯 Race Parameters")
    distance = st.slider("Select OC-1 Time Trial Distance (meters)", min_value=100, max_value=500, value=150, step=10)

    # Section 2: Organized Athlete Input Layout
    st.markdown("### 👤 Athlete Profile")
    paddler_name = st.text_input("Paddler Name", value="John Doe", placeholder="Enter athlete's name...")
    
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
    if st.button("🚀 Calculate & Log Performance", type="primary"):
        
        # 🧠 COACH'S ENGINE: BIOMECHANICAL FACTORING
        strength_to_weight = (bench_press + bench_row) / weight
        height_m = height / 100.0
        bmi = weight / (height_m ** 2)
        decay_rate = perg_4min / (perg_2min * 2)
        
        # ⏱️ VELOCITY ENGINE & DRAG SCALING
        base_pace_per_meter = 0.232 if sex == "Male" else 0.264
        theoretical_clean_time = base_pace_per_meter * distance
        
        # ⚖️ HULL DISPLACEMENT DRAG PENALTY
        if bmi > 27.5:
            drag_penalty = (bmi - 27.5) * 0.11 * (distance / 150.0)
        else:
            drag_penalty = 0.0

        # 👴 MASTERS AGE ATTENUATION MODIFIER
        if age > 35:
            age_penalty = (age - 35) * 0.12 * (1.5 - (distance / 500.0))
        else:
            age_penalty = 0.0

        # 💪 STRENGTH AND LEVERAGE CREDITS
        strength_discount = (strength_to_weight * 0.95) * (distance / 150.0)
        
        if sex == "Male":
            leverage_modifier = ((height - 180) * 0.04) * (distance / 150.0)
        else:
            leverage_modifier = ((height - 168) * 0.05) * (distance / 150.0)

        # 🚣‍♂️ ERG PERFORMANCE TRANSLATION
        endurance_blend = (distance - 100) / 400.0
        erg_performance = (perg_2min * (1.0 - endurance_blend)) + ((perg_4min / 2.0) * endurance_blend)
        erg_discount = (erg_performance / 100) * 0.35 * (distance / 150.0)
        
        # Assemble timeline
        subtotal_seconds = theoretical_clean_time + drag_penalty + age_penalty - strength_discount - leverage_modifier - erg_discount
        tech_penalty = 1.0 if tech == "Elite (National)" else (1.09 if tech == "Intermediate (Club)" else 1.24)
        final_estimated_time = subtotal_seconds * tech_penalty
        
        if final_estimated_time < (distance * 0.20): 
            final_estimated_time = distance * 0.20
            
        minutes = int(final_estimated_time // 60)
        seconds = final_estimated_time % 60
        time_string = f"{minutes:02d}:{seconds:05.2f}"
        
        # Present data cards to user
        st.markdown("---")
        st.subheader(f"🎯 Target Projections for {paddler_name} ({distance}m)")
        
        col_res1, col_res2, col_res3 = st.columns(3)
        with col_res1:
            st.metric(label=f"Estimated {distance}m Time", value=time_string)
        with col_res2:
            st.metric(label="Strength-to-Weight", value=f"{strength_to_weight:.2f}x")
        with col_res3:
            st.metric(label="Paddler BMI Profile", value=f"{bmi:.1f}")
            
        st.info(f"Hull Drag Penalty: **+{drag_penalty:.1f}s** | Masters Age Decay: **+{age_penalty:.1f}s**.")
        
        # 💾 SAVE DATA TO HISTORY LOG
        new_record = {
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Name": paddler_name,
            "Distance (m)": distance,
            "Predicted Time": time_string,
            "Age": age,
            "Sex": sex,
            "Weight (kg)": weight,
            "Height (cm)": height,
            "S/W Ratio": round(strength_to_weight, 2),
            "PERG Decay": f"{decay_rate:.1%}"
        }
        st.session_state.paddler_history.append(new_record)
        st.toast(f"✅ Record saved for {paddler_name}!", icon="💾")


# --- PAGE 2: THE HISTORICAL REVIEW REVIEW TAB ---
def run_review_page():
    st.title("📊 Coaching Log & Athlete Review")
    st.write("Review logged predictions, sort athlete metrics, and export data spreadsheets.")
    st.markdown("---")
    
    if not st.session_state.paddler_history:
        st.warning("⚠️ No paddler profiles have been evaluated or logged yet. Go back to the calculator to store records.")
    else:
        # Convert the history session array cleanly into a structured pandas DataFrame
        df = pd.DataFrame(st.session_state.paddler_history)
        
        # Display aggregate analytics summary boxes
        st.markdown("### 📈 Team Breakdown")
        box1, box2, box3 = st.columns(3)
        with box1:
            st.metric(label="Total Profiles Evaluated", value=len(df))
        with box2:
            st.metric(label="Unique Athletes", value=df["Name"].nunique())
        with box3:
            # Show the strongest athlete currently in the system
            max_sw = df["S/W Ratio"].max()
            st.metric(label="Peak Strength-to-Weight", value=f"{max_sw:.2f}x")
            
        st.markdown("### 📋 Saved Trial Database")
        # Interactive data frame table allowing user-based sorting, filtering, and sizing
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        # 📥 DATA EXPORT WORKFLOW
        st.markdown("---")
        st.markdown("### 📥 Export Dashboard")
        csv_data = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Log Database as CSV Spreadsheet",
            data=csv_data,
            file_name=f"Canadian_Paddler_OC1_Log_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            type="secondary"
        )
        
        # Clear database function
        if st.button("🗑️ Clear Log Database", type="secondary"):
            st.session_state.paddler_history = []
            st.rerun()


# --- STREAMLIT MULTI-PAGE NAVIGATION CONFIGURATION ---
calculator_page = st.Page(run_calculator_page, title="OC-1 Calculator", icon="🛶")
review_page = st.Page(run_review_page, title="Review Database", icon="📊")

pg = st.navigation([calculator_page, review_page])
pg.run()
