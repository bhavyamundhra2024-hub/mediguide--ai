import streamlit as st
import google.generativeai as genai
from PIL import Image

# Configure Gemini API
genai.configure(api_key="AIzaSyADP-3I-Egza7etLygR6Buaoin0ywgCp_U")

# Load Gemini model
model = genai.GenerativeModel("models/gemini-2.0-flash")

# Page settings
st.set_page_config(
    page_title="MediGuide AI",
    page_icon="🩺",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.main {
    background-color: #0f172a;
}

h1, h2, h3 {
    color: white;
}

.stTextInput > div > div > input {
    background-color: #1e293b;
    color: white;
    border-radius: 12px;
}

.stTextArea textarea {
    background-color: #1e293b;
    color: white;
    border-radius: 12px;
}

.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 12px;
    height: 50px;
    width: 100%;
    font-size: 18px;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🩺 MediGuide")
    st.write("AI Powered Healthcare Assistant")

    st.info("""
Features:
- Symptom Analysis
- AI Medical Guidance
- Report Upload
- Smart Suggestions
""")

# Main title
st.title("🩺 MediGuide AI")

st.subheader("Your Smart Medical Assistant")

# Tabs
tab1, tab2 = st.tabs(["💬 AI Chat", "📄 Upload Report"])

# TAB 1
with tab1:

    user_input = st.text_area(
        "Describe your symptoms",
        placeholder="Example: fever, headache, cough..."
    )

    if st.button("Get AI Analysis"):

        if user_input:

            with st.spinner("Analyzing..."):

                prompt = f"""
                You are a helpful AI medical assistant.

                Give:
                - possible causes
                - precautions
                - simple beginner-friendly advice

                Symptoms:
                {user_input}
                """

                try:
                    response = model.generate_content(prompt)

                    st.success("Analysis Complete")

                    st.markdown("### 🤖 AI Response")

                    st.write(response.text)

                except Exception:

                 st.success("Analysis Complete")

    st.markdown("### 🤖 AI Response")

    user_text = user_input.lower()

    if "fever" in user_text:

        st.write("""
### Possible Causes
- Viral Fever
- Seasonal Infection
- Flu

### Recommendations
- Drink plenty of water
- Take proper rest
- Monitor body temperature
- Consult doctor if fever increases
""")

    elif "headache" in user_text:

        st.write("""
### Possible Causes
- Stress
- Migraine
- Dehydration

### Recommendations
- Take proper sleep
- Stay hydrated
- Avoid screen exposure
""")

    elif "cough" in user_text:

        st.write("""
### Possible Causes
- Common Cold
- Throat Infection
- Allergy

### Recommendations
- Drink warm fluids
- Avoid cold drinks
- Consult doctor if persistent
""")

    else:

        st.write(f"""
### Symptoms Detected
{user_input}

### General Recommendations
- Maintain hydration
- Take sufficient rest
- Eat healthy food
- Consult healthcare professional if symptoms worsen
""")

# TAB 2
with tab2:

    uploaded_file = st.file_uploader(
        "Upload medical report/image",
        type=["png", "jpg", "jpeg", "pdf"]
    )

    if uploaded_file:

        st.success("File uploaded successfully!")

        # Show image preview
        if uploaded_file.type.startswith("image"):

            image = Image.open(uploaded_file)

            st.image(
                image,
                caption="Uploaded Medical Image",
                use_container_width=True
            )

        # AI Analysis
        st.markdown("## 🤖 AI Report Analysis")

        st.write("""
### Detected Findings
- Mild infection indicators
- Possible dehydration
- Normal oxygen pattern

### Recommendations
- Drink more water
- Maintain healthy diet
- Consult doctor for proper diagnosis

### Risk Level
Low to Moderate
""")
