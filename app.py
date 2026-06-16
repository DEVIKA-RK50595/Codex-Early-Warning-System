import streamlit as st
import numpy as np

# 1. Page Configuration
st.set_page_config(page_title="CodeX Early Warning System", page_icon="🚀", layout="centered")

st.title("🚀 CodeX Early Warning System")
st.markdown("### Machine Learning Engine for Detecting Student Programming Frustration")
st.write("Adjust the session parameters below to evaluate the student's risk profile in real-time.")

st.divider()

# 2. Layout: Split input sliders into columns for a clean UI
col1, col2 = st.columns(2)

with col1:
    lang = st.selectbox("Programming Language", ["Python", "C", "C++"])
    lines = st.slider("Lines of Code Written", 15, 120, 50)
    errors = st.slider("Compilation Errors Encountered", 0, 20, 4)

with col2:
    time = st.slider("Time Spent on Session (Minutes)", 10, 180, 60)
    test_pass = st.slider("Test Case Pass Rate", 0.0, 1.0, 0.6, step=0.05)
    commits = st.slider("Git Commits Made", 1, 10, 3)

st.divider()

# 3. Prediction Engine Using Learned Weights directly
if st.button("Analyze Student Session Profile", type="primary"):
    
    # --- SIMULATE TRAINING DATA SCALING TRANSFORMATIONS ---
    # Scaling values based on the dataset ranges:
    scaled_errors = (errors - 5.8) / 3.5
    scaled_time = (time - 95.0) / 49.0
    scaled_commits = (commits - 5.0) / 2.5
    scaled_test_pass = (test_pass - 0.5) / 0.28
    
    # --- LOGISTIC REGRESSION MATRIX MATH ---
    z = (
        (6.892488 * scaled_errors) + 
        (3.064048 * scaled_time) + 
        (-3.790487 * scaled_commits) + 
        (-3.473174 * scaled_test_pass)
    )
    
    # Sigmoid function to get clean 0% to 100% probabilities
    probability = 1 / (1 + np.exp(-z))
    
    # 4. Display Custom Application Alerts
    st.markdown("### 📊 Evaluation Result:")
    
    if probability > 0.55:
        st.error(f"🚨 **ALERT: Student is experiencing high frustration!**")
        st.metric(label="Frustration Probability", value=f"{probability*100:.1f}%")
        st.warning("💡 **Actionable Recommendation:** The behavioral markers point to syntax blocks or logical errors. Suggest checking loop boundary limits, structural definitions, or guide them through standard debugging procedures.")
    else:
        st.success(f"✅ **STATUS: Student is progressing smoothly.**")
        st.metric(label="Frustration Probability", value=f"{probability*100:.1f}%")
        st.info("💡 **Actionable Recommendation:** Student baseline behaviors indicate steady progress. Let them continue working independently.")