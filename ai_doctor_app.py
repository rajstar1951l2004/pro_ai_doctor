import streamlit as st
import os
import requests
from datetime import datetime
import google.generativeai as genai
import pyrebase
import speech_recognition as sr
from openai import OpenAI
import random
import datetime

# ==============================================================================
# --- IMPORTS FROM LOCAL FILES ---
# ==============================================================================
# These imports have been corrected to match the data contained in each file.
from blood_tests_data import DISEASE_BLOOD_TESTS
from data_exercise import BMI_CATEGORY_EXERCISES
from doctor_suggestions import CRITICAL_DISEASES, DOCTOR_RECOMMENDATIONS
from emergency_firstaid_data import FIRST_AID_GUIDELINES
from emergency_guidelines import EMERGENCY_GUIDELINES
from food_suggestions import DISEASE_FOOD
from medicine_data import DISEASE_MEDICINE
from medical_database import SYMPTOM_DISEASE_MAP, DISEASE_DESCRIPTIONS, DISEASE_RISK_FACTORS

# The functions below are moved to the main app file to simplify the structure.
# from diagnosis_engine import get_best_matching_disease, get_diagnosis_summary


# ==============================================================================
# --- API KEYS & CONFIGURATION ---
# ==============================================================================
# NOTE: Replace these with your own keys for a production application.
GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY", "YOUR_GEMINI_API_KEY")
SEARCH_API_KEY = os.getenv("SEARCH_API_KEY", "YOUR_GOOGLE_SEARCH_API_KEY")
SEARCH_ENGINE_ID = os.getenv("SEARCH_ENGINE_ID", "YOUR_SEARCH_ENGINE_ID")
GOOGLE_MAPS_API_KEY = "YOUR_GOOGLE_MAPS_API_KEY"
OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"

genai.configure(api_key=GEMINI_API_KEY)
client = OpenAI(api_key=OPENAI_API_KEY)


# ==============================================================================
# --- FIREBASE CONFIGURATION ---
# ==============================================================================
firebase_config = {
    "apiKey": "AIzaSyCtJfZ3NP0QAzvxuMy5g8OaoRvbAp38h7g",
    "authDomain": "coffee-spark-sample-app-6e3c3.firebaseapp.com",
    "projectId": "coffee-spark-sample-app-6e3c3",
    "storageBucket": "coffee-spark-sample-app-6e3c3.appspot.com",
    "messagingSenderId": "390421433463",
    "appId": "1:390421433463:web:d385b421e981ef85eb0a72",
    "databaseURL": ""
}
try:
    firebase = pyrebase.initialize_app(firebase_config)
    auth = firebase.auth()
except Exception as e:
    st.error(f"Firebase initialization error: {e}")
    auth = None


# ==============================================================================
# --- SESSION STATE MANAGEMENT ---
# ==============================================================================
if "ai_doctor_history" not in st.session_state: st.session_state.ai_doctor_history = []
if "consent_given" not in st.session_state: st.session_state.consent_given = False
if "user" not in st.session_state: st.session_state.user = None
if "email" not in st.session_state: st.session_state.email = ""
if "password" not in st.session_state: st.session_state.password = ""
if "diagnosis_history" not in st.session_state: st.session_state.diagnosis_history = {}
if "voice_symptoms" not in st.session_state: st.session_state.voice_symptoms = []
if "chat_history" not in st.session_state: st.session_state.chat_history = []
if "bmi_data" not in st.session_state: st.session_state.bmi_data = {"weight": None, "height": None, "bmi": None, "category": None}


# ==============================================================================
# --- HELPER FUNCTIONS ---
# ==============================================================================
def safe_rerun():
    """Forces Streamlit to rerun the script."""
    if hasattr(st, "rerun"):
        st.rerun()
    else:
        st.experimental_rerun()

def google_search(query, num_results=5):
    """Performs a Google Custom Search via API."""
    url = "https://www.googleapis.com/customsearch/v1"
    params = {"key": SEARCH_API_KEY, "cx": SEARCH_ENGINE_ID, "q": query}
    try:
        res = requests.get(url, params=params)
        res.raise_for_status()
        results = res.json().get("items", [])
        return [f"{item['title']}: {item['snippet']} ({item['link']})" for item in results[:num_results]]
    except Exception as e:
        return [f"❌ Search error: {e}"]

def get_gemini_diagnosis(symptoms, model="gemini-2.0-flash-001"):
    """Gets a diagnosis from the Gemini API with web search results."""
    try:
        prompt = (
            f"User symptoms: {symptoms}\n\n"
            f"Based on these symptoms, suggest possible medical conditions, basic medicines, "
            "and recommended lab/blood tests. Keep answers concise."
        )
        model_instance = genai.GenerativeModel(model)
        response = model_instance.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"❌ Gemini service error: {e}"

def recognize_symptoms_by_voice():
    """Recognizes speech input for symptoms."""
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    with mic as source:
        st.info("🎙️ Listening... Please speak your symptoms (e.g., fever, cough)...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        st.success(f"🗣️ You said: {text}")
        return text.lower()
    except sr.UnknownValueError:
        st.error("❌ Could not understand audio.")
    except sr.RequestError as e:
        st.error(f"Speech API error: {e}")
    return ""

def calculate_bmi(weight, height_cm):
    """Calculates BMI from weight in kg and height in cm."""
    if height_cm <= 0:
        return 0
    height_m = height_cm / 100
    return round(weight / (height_m ** 2), 2)

def get_real_doctors(query="doctor", location="kolkata"):
    """Finds doctors using Google Maps API."""
    if GOOGLE_MAPS_API_KEY == "YOUR_GOOGLE_MAPS_API_KEY":
        st.warning("Google Maps API Key not set. Doctor search will not work.")
        return []
    try:
        url = "https://maps.googleapis.com/maps/api/place/textsearch/json"
        params = {
            "query": f"{query} in {location}",
            "key": GOOGLE_MAPS_API_KEY
        }
        response = requests.get(url, params=params)
        if response.status_code == 200:
            results = response.json().get("results", [])
            return [
                {
                    "name": r.get("name"),
                    "address": r.get("formatted_address"),
                    "rating": r.get("rating", "N/A")
                }
                for r in results[:5]
            ]
        else:
            return []
    except Exception as e:
        st.error(f"Error fetching doctor data: {e}")
        return []

def get_nearest_hospitals(city):
    """Finds nearest hospitals using Google Maps API."""
    return get_real_doctors("hospital", city)

def get_best_matching_disease(symptoms):
    """
    Finds the most likely disease based on the number of matching symptoms.
    Uses the SYMPTOM_DISEASE_MAP imported from medical_database.py.
    """
    if not symptoms:
        return None

    disease_symptom_map = {}
    for symptom, diseases in SYMPTOM_DISEASE_MAP.items():
        for disease in diseases:
            disease_symptom_map.setdefault(disease, []).append(symptom)

    scores = {
        disease: sum(1 for symptom in symptoms if symptom.lower() in [s.lower() for s in ds])
        for disease, ds in disease_symptom_map.items()
    }
    
    return max(scores, key=scores.get) if scores else None

def get_diagnosis_summary(disease):
    """Gets a full summary for a given disease."""
    if not disease:
        return {"disease": None}

    return {
        "disease": disease,
        "tests": DISEASE_BLOOD_TESTS.get(disease, []),
        "medicines": DISEASE_MEDICINE.get(disease, []),
        "foods": DISEASE_FOOD.get(disease, [])
    }

def show_random_health_tip():
    """Displays a random health tip in the sidebar."""
    HEALTH_TIPS = [
        "Drink at least 8 glasses of water every day.",
        "Get at least 7–8 hours of sleep each night.",
        "Wash your hands regularly to prevent infections.",
        "Take a 10-minute walk after meals to improve digestion.",
        "Include fruits and vegetables in your diet every day.",
        "Avoid using mobile phones before bed for better sleep.",
        "Do regular stretching to prevent stiffness.",
        "Limit sugar intake to maintain stable energy levels.",
        "Do not skip breakfast — it's the most important meal of the day.",
        "Practice deep breathing or meditation to reduce stress."
    ]
    tip = random.choice(HEALTH_TIPS)
    st.sidebar.markdown(f"🩺 **Health Tip:** _{tip}_")

# ==============================================================================
# --- CONSENT POPUP ---
# ==============================================================================
if not st.session_state.consent_given:
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    left, center, right = st.columns([1, 2, 1])
    with center:
        st.markdown(
            """
            <div style="
                background: white;
                padding: 26px;
                border-radius: 12px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.12);
                max-width: 720px;
                margin: 0 auto;
            ">
                <h2 style="margin-top:0">⚠️ Privacy Notice</h2>
                <p style="margin-bottom:8px">Please do not share highly sensitive personal information.</p>
                <p style="margin-bottom:8px">This app may ask for your basic details (age, gender, location) to provide suggestions.</p>
                <p style="margin-bottom:0">All data is used only for diagnosis purposes and is not stored permanently.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")
        if st.button("I Understand & Continue", key="privacy_ack"):
            st.session_state.consent_given = True
            safe_rerun()
    st.stop()

# ==============================================================================
# --- MAIN APPLICATION UI ---
# ==============================================================================
st.set_page_config(page_title="AI Doctor", layout="centered")
st.title("AI Doctor")
st.sidebar.title("🩺 AI Doctor")
st.sidebar.markdown("Built with ❤️ by Raj Mallick")
st.sidebar.markdown("This app helps you:")
st.sidebar.markdown("- Diagnose illness\n- Suggest medicines\n- Recommend blood tests\n- Recommend food\n- Emergency survival tips\n- Find real doctors\n- Calculate BMI & show alerts\n- Ask chatbot Mr. Doctor")
st.sidebar.info("⚠️ For educational/hackathon use only. Not real medical advice.")
show_random_health_tip()

# Sidebar login/logout section
st.sidebar.title("🔐 User Login")
if st.session_state.user:
    st.sidebar.success(f"👋 Logged in as: {st.session_state.user['email']}")
    if st.sidebar.button("🚪 Logout"):
        del st.session_state["user"]
        st.session_state.email = ""
        st.session_state.password = ""
        safe_rerun()
else:
    st.sidebar.text_input("📧 Email", key="email")
    st.sidebar.text_input("🔑 Password", type="password", key="password")
    col1, col2 = st.sidebar.columns(2)
    if col1.button("🔓 Login"):
        if auth:
            try:
                user = auth.sign_in_with_email_and_password(st.session_state.email, st.session_state.password)
                st.session_state.user = user
                st.session_state.email = ""
                st.session_state.password = ""
                st.success("✅ Login successful!")
                safe_rerun()
            except Exception as e:
                st.error(f"❌ Login failed: {e}")
    if col2.button("📝 Sign Up"):
        if auth:
            try:
                user = auth.create_user_with_email_and_password(st.session_state.email, st.session_state.password)
                st.session_state.user = user
                st.session_state.email = ""
                st.session_state.password = ""
                st.success("✅ Account created and logged in!")
                safe_rerun()
            except Exception as e:
                st.error(f"❌ Error creating account: {e}")

# ==============================================================================
# --- TAB DEFINITIONS ---
# ==============================================================================
ai_tab, tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "🤖 Gemini Doctor", "🏥 Smart Diagnosis", "🆘 Emergency", "🌍 Find Doctors",
    "🚑 Emergency Help", "💬 Mr. Doctor", "📜 History", "ℹ️ About"
])


# --- TAB 1: GEMINI DOCTOR ---
with ai_tab:
    st.header("🤖 Gemini Doctor — AI Diagnosis")
    st.write("Enter symptoms or use voice input to get a diagnosis from the Gemini AI model.")
    ai_symptoms = st.text_area("📝 Enter your symptoms:", key="ai_symptoms_input")
    
    col_ai_1, col_ai_2 = st.columns(2)
    with col_ai_1:
        if st.button("🎤 Speak Symptoms", key="ai_voice_button"):
            spoken_text = recognize_symptoms_by_voice()
            if spoken_text:
                st.session_state.ai_symptoms_input = spoken_text
                
    with col_ai_2:
        if st.button("🔍 Get AI Diagnosis", key="ai_diagnosis_button"):
            if st.session_state.ai_symptoms_input.strip():
                with st.spinner("Searching online for latest info..."):
                    search_results = google_search(st.session_state.ai_symptoms_input)
                    search_text = "\n".join(search_results)
                with st.spinner("Analyzing symptoms with Gemini..."):
                    full_prompt = (
                        f"User symptoms: {st.session_state.ai_symptoms_input}\n\n"
                        f"Latest web search results:\n{search_text}\n\n"
                        "Based on the symptoms and search results, "
                        "suggest possible conditions, medicines, and recommended lab/blood tests. "
                        "Keep answers concise and clear."
                    )
                    diagnosis_result = get_gemini_diagnosis(full_prompt)
                    st.subheader("📋 AI Diagnosis Result")
                    st.write(diagnosis_result)
                    st.session_state.ai_doctor_history.append({
                        "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
                        "symptoms": st.session_state.ai_symptoms_input,
                        "result": diagnosis_result
                    })
            else:
                st.warning("Please enter your symptoms first.")

    if st.session_state.ai_doctor_history:
        st.subheader("🗂 Past AI Diagnoses")
        for record in reversed(st.session_state.ai_doctor_history):
            st.markdown(f"**Date:** {record['date']}")
            st.markdown(f"**Symptoms:** {record['symptoms']}")
            st.markdown(f"**Result:** {record['result']}")
            st.write("---")

# --- TAB 2: SMART DIAGNOSIS ---
with tab1:
    st.header("🏥 Smart Diagnosis")
    with st.form("diagnosis_form"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Name")
            age = st.number_input("Age", min_value=1, max_value=120)
            weight = st.number_input("Weight (kg)", min_value=1.0, max_value=200.0)
        with col2:
            gender = st.radio("Gender", ["Male", "Female", "Other"])
            height = st.number_input("Height (cm)", min_value=30.0, max_value=250.0)
            all_symptoms = sorted(list(SYMPTOM_DISEASE_MAP.keys()))
            selected_symptoms = st.multiselect(
                "Select your symptoms:",
                all_symptoms,
                default=st.session_state.get("voice_symptoms", [])
            )
        submitted = st.form_submit_button("🔍 Diagnose")

    if st.button("🎙️ Speak Symptoms Instead", key="diagnosis_voice_button"):
        spoken_text = recognize_symptoms_by_voice()
        detected = [sym for sym in all_symptoms if sym.lower() in spoken_text]
        if detected:
            st.success(f"✅ Detected Symptoms: {', '.join(detected)}")
            st.session_state.voice_symptoms = detected
            safe_rerun()
        else:
            st.warning("⚠️ No recognizable symptoms found.")

    if submitted:
        st.markdown("---")
        st.markdown(f"### 👤 Patient Info: **{name or 'Unknown'}**")
        st.markdown(f"- **Age:** {age} | **Gender:** {gender} | **Weight:** {weight}kg | **Height:** {height}cm")
        bmi = calculate_bmi(weight, height)
        st.markdown(f"- **BMI:** {bmi}")
        
        bmi_category = None
        if bmi < 18.5:
            st.warning("⚠️ Underweight BMI. Consider consulting a nutritionist.")
            bmi_category = "Underweight"
        elif 18.5 <= bmi < 25:
            st.success("✅ Healthy Weight BMI.")
            bmi_category = "Healthy Weight"
        elif 25 <= bmi < 30:
            st.warning("⚠️ Overweight BMI. Consider consulting a nutritionist.")
            bmi_category = "Overweight"
        else:
            st.warning("⚠️ High BMI. Risk of obesity-related complications.")
            bmi_category = "Obese"

        st.session_state.bmi_data = {"bmi": bmi, "category": bmi_category}

        st.markdown(f"- **Symptoms:** {', '.join(selected_symptoms) if selected_symptoms else 'None selected'}")
        st.markdown("---")

        if not selected_symptoms:
            st.warning("Please select at least one symptom.")
        else:
            best_disease = get_best_matching_disease(selected_symptoms)
            if best_disease:
                st.success(f"🌟 Most Likely Diagnosis: **{best_disease}**")
                
                if 15 <= age <= 60:
                    st.markdown("**📊 Recommended Tests:**")
                    for test in DISEASE_BLOOD_TESTS.get(best_disease, []):
                        st.write(f"- {test}")
                    st.markdown("**💊 Medicines:**")
                    for med in DISEASE_MEDICINE.get(best_disease, []):
                        st.write(f"- {med}")
                    st.markdown("**🥗 Food Suggestions:**")
                    for food in DISEASE_FOOD.get(best_disease, []):
                        st.write(f"- {food}")
                else:
                    st.warning("👶🧓 Based on age, we recommend consulting a doctor instead of self-medicating.")
                
                if best_disease in CRITICAL_DISEASES:
                    st.warning("⚠️ This may be a critical condition. Please consult a doctor immediately.")
                    st.markdown("### 🧑‍⚕️ Offline Doctor Recommendations:")
                    for doc in DOCTOR_RECOMMENDATIONS.get(best_disease, []):
                        st.write(f"- **{doc['name']}** ({doc['specialty']}) — 📞 {doc['contact']}")
                
                if "user" in st.session_state and st.session_state["user"]:
                    user_email = st.session_state["user"]["email"]
                    st.session_state["diagnosis_history"].setdefault(user_email, []).append({
                        "name": name,
                        "age": age,
                        "gender": gender,
                        "symptoms": selected_symptoms,
                        "disease": best_disease,
                        "datetime": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    })
                    st.success("📜 Diagnosis saved to your history!")
                else:
                    st.warning("🔐 Please log in to save diagnosis to history.")
            else:
                st.error("No disease match found.")

    # Display Exercise and Nutrition Suggestions based on BMI
    if st.session_state.bmi_data['category']:
        st.markdown("---")
        st.subheader("💡 Exercise & Nutrition Suggestions:")
        
        bmi_category = st.session_state.bmi_data['category']
        st.markdown(f"**Based on your BMI of {st.session_state.bmi_data['bmi']}, here are some recommendations for a {bmi_category} category:**")
        
        # Exercise
        st.markdown("### 🏋️ Exercise Recommendations")
        exercises = BMI_CATEGORY_EXERCISES.get(bmi_category)
        if exercises:
            for ex in exercises:
                st.write(f"- **{ex['name']}**\n  - Duration: {ex['duration']}\n  - Benefits: {ex['benefits']}")
        
        # Nutrition
        st.markdown("### 🥦 Nutrition Suggestions")
        if bmi_category == "Underweight":
            st.markdown("- Focus on nutrient-dense foods like avocados, nuts, and healthy fats.")
            st.markdown("- Include protein and healthy carbohydrates in every meal.")
        elif bmi_category == "Healthy Weight":
            st.markdown("- Maintain a balanced diet with a mix of fruits, vegetables, lean proteins, and whole grains.")
        elif bmi_category == "Overweight" or bmi_category == "Obese":
            st.markdown("- Emphasize portion control and a diet rich in fiber and vegetables.")
            st.markdown("- Reduce intake of processed foods, sugary drinks, and saturated fats.")
        

# --- TAB 3: EMERGENCY ASSISTANT ---
with tab2:
    st.header("🆘 Emergency Survival Assistant")
    em_type = st.radio("Choose emergency type:", ["Medical Emergency", "Natural Disaster"])
    if em_type == "Medical Emergency":
        em_list = list(FIRST_AID_GUIDELINES.keys())
        selected_em = st.selectbox("Select condition:", em_list)
        if selected_em:
            st.subheader(f"📋 First Aid: {selected_em}")
            for step in FIRST_AID_GUIDELINES[selected_em]:
                st.write(f"✅ {step}")
    elif em_type == "Natural Disaster":
        disasters = list(EMERGENCY_GUIDELINES.keys())
        selected = st.selectbox("Select disaster:", disasters)
        if selected:
            st.subheader(f"📋 Safety Tips: {selected}")
            for tip in EMERGENCY_GUIDELINES[selected]:
                st.write(f"✅ {tip}")

# --- TAB 4: FIND DOCTORS ---
with tab3:
    st.header("🌍 Find Doctors Near You")
    doc_type = st.selectbox("What kind of doctor do you need?", [
        "General Physician", "Dermatologist", "Cardiologist", "Gynecologist",
        "Dentist", "ENT Specialist", "Pediatrician", "Neurologist", "Orthopedic", "Urologist"])
    city = st.text_input("Enter your city (e.g., Kolkata):")
    if st.button("🔍 Search Doctors"):
        if city:
            with st.spinner("Searching doctors near you..."):
                doctor_results = get_real_doctors(doc_type + " doctor", city)
                if doctor_results:
                    st.markdown(f"### Top {doc_type}s in {city}:")
                    for d in doctor_results:
                        st.write(f"**{d['name']}**\n� {d['address']}\n⭐ Rating: {d['rating']}")
                else:
                    st.error("No doctors found. Try a different city.")
        else:
            st.warning("Please enter a city name.")

# --- TAB 5: EMERGENCY HELP ---
with tab4:
    st.header("🚑 Emergency Hospital & Ambulance")
    city = st.text_input("Enter your city for emergency help:", key="emergency_city")
    if st.button("🚨 Find Nearby Hospitals"):
        if city:
            with st.spinner("Searching hospitals near you..."):
                hospitals = get_nearest_hospitals(city)
                if hospitals:
                    st.markdown(f"### 🏥 Hospitals in {city}:")
                    for h in hospitals:
                        st.write(f"**{h['name']}**\n📍 {h['address']}\n⭐ Rating: {h['rating']}")
                else:
                    st.error("No hospitals found.")
        else:
            st.warning("Please enter a city.")
    st.markdown("---")
    st.markdown("### 📞 Emergency Ambulance Numbers (India)")
    st.markdown("- **102** — Govt. Ambulance\n- **108** — Emergency Helpline\n- **112** — Universal emergency number")

# --- TAB 6: CHATBOT ---
with tab5:
    st.header("💬 Chat with Mr. Doctor")
    st.markdown("🤖 Ask anything about health, medicines, food, or emergencies!")
    for msg in st.session_state.chat_history:
        st.chat_message(msg["role"]).markdown(msg["content"])
    if prompt := st.chat_input("What is your question?"):
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        st.chat_message("user").markdown(prompt)
        with st.spinner("Mr. Doctor is typing..."):
            try:
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=st.session_state.chat_history
                )
                reply = response.choices[0].message.content
                st.session_state.chat_history.append({"role": "assistant", "content": reply})
                st.chat_message("assistant").markdown(reply)
            except Exception as e:
                reply = f"❌ Error: {e}"
                st.session_state.chat_history.append({"role": "assistant", "content": reply})
                st.chat_message("assistant").markdown(reply)

# --- TAB 7: HISTORY ---
with tab6:
    st.header("📜 My Diagnosis History")
    if "user" in st.session_state and st.session_state["user"]:
        user_email = st.session_state["user"]["email"]
        history = st.session_state["diagnosis_history"].get(user_email, [])
        if history:
            for entry in history:
                st.markdown(f"**🗓 {entry['datetime']}** — **{entry['disease']}**")
                st.markdown(f"- **Name:** {entry['name']}")
                st.markdown(f"- **Age:** {entry['age']} | **Gender:** {entry['gender']}")
                st.markdown(f"- **Symptoms:** {', '.join(entry['symptoms'])}")
                st.markdown("---")
        else:
            st.info("No diagnosis history found.")
        if st.button("🗑️ Clear My History"):
            st.session_state["diagnosis_history"][user_email] = []
            st.success("✅ Your diagnosis history has been cleared.")
    else:
        st.warning("🔐 Please log in to view your history.")

# --- TAB 8: ABOUT ---
with tab7:
    st.header("ℹ️ About AI Doctor")
    st.markdown("""
    AI Doctor is a virtual health assistant developed for learning and hackathons. It helps users:
    - Diagnose illnesses based on symptoms
    - Recommend medicines, tests, and food (only for ages 15–60)
    - Survive emergency situations
    - Locate real doctors using Google Maps
    - Estimate your health via BMI alerts
    - 🚑 Find emergency hospitals and ambulance helpline
    - 💬 Ask chatbot Mr. Doctor for help
    **Developer:** Raj Mallick
    **Tech Stack:** Python + Streamlit + OpenAI + Google Maps API
    """)
    st.markdown("---")
    st.subheader("📣 We'd love your feedback!")
    with st.expander("📝 Give Feedback via Google Form"):
        st.markdown("Please fill out the form below to help us improve:")
        st.components.v1.iframe(
            src="https://docs.google.com/forms/d/e/1FAIpQLSeAhlSlqyiCIvA_25h-Fa2TFj5UuIFh7j-0U2ZJ2nIwX_KJWw/viewform?usp=dialog",
            height=600
        )
