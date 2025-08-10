# diagnosis_engine.py

# A sample SYMPTOM_DISEASE_MAP is needed for the diagnosis engine to function.
SYMPTOM_DISEASE_MAP = {
    "fever": ["Typhoid", "COVID-19", "Dengue", "Chikungunya", "Flu"],
    "cough": ["COVID-19", "Tuberculosis", "Flu", "Common Cold"],
    "sore throat": ["COVID-19", "Common Cold", "Flu"],
    "headache": ["Typhoid", "Dengue", "Chikungunya", "Flu"],
    "body ache": ["Dengue", "Chikungunya", "Flu"],
    "vomiting": ["Typhoid", "Food Poisoning"],
    "nausea": ["Food Poisoning"],
    "fatigue": ["Anemia", "Tuberculosis", "COVID-19"],
    "shortness of breath": ["Asthma", "Heart Disease"],
    "chest pain": ["Heart Disease"],
    "weight loss": ["Tuberculosis"],
    "palpitations": ["Thyroid"],
    "joint pain": ["Chikungunya", "Dengue"]
}

# The following imports are needed for the functions below.
from blood_tests_data import DISEASE_BLOOD_TESTS
from medicine_data import DISEASE_MEDICINE
from food_suggestions import DISEASE_FOOD

def get_best_matching_disease(symptoms, get_all_symptoms=False):
    """
    Finds the most likely disease based on the number of matching symptoms.
    If get_all_symptoms is True, returns a list of all available symptoms.
    """
    if get_all_symptoms:
        return list(SYMPTOM_DISEASE_MAP.keys())

    if not symptoms:
        return None

    disease_symptom_map = {}
    for symptom, diseases in SYMPTOM_DISEASE_MAP.items():
        for disease in diseases:
            disease_symptom_map.setdefault(disease, []).append(symptom)

    scores = {
        disease: sum(1 for symptom in symptoms if symptom in ds)
        for disease, ds in disease_symptom_map.items()
    }
    
    return max(scores, key=scores.get) if scores else None

def get_diagnosis_summary(symptoms):
    """
    Generates a full diagnosis summary based on the best matching disease.
    """
    best_disease = get_best_matching_disease(symptoms)
    if not best_disease:
        return {"disease": None}

    return {
        "disease": best_disease,
        "tests": DISEASE_BLOOD_TESTS.get(best_disease, []),
        "medicines": DISEASE_MEDICINE.get(best_disease, []),
        "foods": DISEASE_FOOD.get(best_disease, [])
    }