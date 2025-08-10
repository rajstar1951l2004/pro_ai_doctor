# =================================================================================================
# MEDICAL DATABASE
# Version: 4.0 (Professional Edition)
# Description: This file contains all the static medical data used by the AI Doctor Pro application.
# This version includes more diseases, risk factors, and detailed explanations.
# =================================================================================================

DISEASE_DESCRIPTIONS = {
    # Infectious Diseases
    "Common Cold": "A mild viral infection of the nose and throat, causing symptoms like a runny nose, sneezing, and sore throat. Highly contagious but usually self-limiting.",
    "Flu (Influenza)": "A contagious respiratory illness caused by influenza viruses. Symptoms are more severe than a cold and include high fever, body aches, and significant fatigue.",
    "COVID-19": "A contagious disease caused by the SARS-CoV-2 virus. It can cause a wide range of respiratory symptoms, from mild to severe, and may have long-term effects.",
    "Typhoid": "A bacterial infection caused by Salmonella Typhi, leading to a high fever, diarrhea, and vomiting. It can be fatal if left untreated.",
    "Dengue": "A mosquito-borne viral infection causing a severe flu-like illness, high fever, severe headache, and pain behind the eyes. Can lead to a lethal complication called severe dengue.",
    "Malaria": "A life-threatening disease caused by parasites transmitted through the bites of infected female Anopheles mosquitoes. Characterized by cycles of chills, fever, and sweating.",
    "Tuberculosis": "A potentially serious infectious disease that mainly affects the lungs, caused by the bacterium Mycobacterium tuberculosis. It can be latent or active.",
    "Pneumonia": "An infection that inflames the air sacs in one or both lungs. The air sacs may fill with fluid or pus, causing cough with phlegm, fever, and difficulty breathing.",
    "Gastroenteritis": "An inflammation of the lining of the intestines caused by a virus, bacteria, or parasites. Commonly known as stomach flu, it leads to diarrhea, cramps, nausea, and vomiting.",
    "Urinary Tract Infection (UTI)": "An infection in any part of your urinary system. More common in women, it causes a burning feeling during urination and a frequent urge to urinate.",
    "Strep Throat": "A bacterial infection that can make your throat feel sore and scratchy. It's caused by Streptococcus pyogenes bacteria.",
    "Hepatitis": "Inflammation of the liver, usually caused by a viral infection (Hepatitis A, B, C, D, E). Can also be caused by alcohol, drugs, or autoimmune diseases.",
    "Measles": "A highly contagious viral disease that causes a characteristic red rash, fever, cough, and runny nose. Preventable by vaccine.",
    "Chickenpox": "A highly contagious infection caused by the varicella-zoster virus, creating an itchy rash with small, fluid-filled blisters.",

    # Chronic & Lifestyle Diseases
    "Diabetes": "A chronic condition that affects how your body turns food into energy. It's characterized by high blood sugar levels due to issues with insulin production or effectiveness.",
    "Hypertension": "Also known as high blood pressure, it's a condition where the force of blood against your artery walls is consistently too high, increasing the risk of heart disease and stroke.",
    "Heart Disease": "A range of conditions that affect your heart, including coronary artery disease, heart failure, and arrhythmias. Often related to atherosclerosis.",
    "Anemia": "A condition in which you lack enough healthy red blood cells to carry adequate oxygen to your body's tissues, leading to fatigue and weakness.",
    "Asthma": "A chronic disease that affects your airways, causing them to narrow and swell and to produce extra mucus, leading to wheezing, coughing, and shortness of breath.",
    "Migraine": "A type of headache that can cause severe throbbing pain or a pulsing sensation, usually on one side of the head, often accompanied by nausea and sensitivity to light and sound.",
    "Arthritis": "The swelling and tenderness of one or more of your joints, causing pain and stiffness, which typically worsen with age. Osteoarthritis and rheumatoid arthritis are the most common types.",
    "Hypothyroidism": "A condition in which your thyroid gland doesn't produce enough of certain crucial hormones, leading to a slowdown in metabolism.",
    "Hyperthyroidism": "Occurs when your thyroid gland produces too much of the hormone thyroxine, which can significantly accelerate your body's metabolism.",
    "Lupus": "A chronic autoimmune disease that can cause inflammation and pain in any part of your body. It occurs when your body's immune system attacks its own tissues.",
    "Irritable Bowel Syndrome (IBS)": "A common disorder that affects the large intestine, causing symptoms like cramping, abdominal pain, bloating, gas, diarrhea, and constipation.",
    "Eczema (Atopic Dermatitis)": "A condition that makes your skin red and itchy. It's common in children but can occur at any age."
}

DISEASE_RISK_FACTORS = {
    "Diabetes": ["Family history", "Obesity or being overweight", "Physical inactivity", "Age (over 45)", "High blood pressure"],
    "Hypertension": ["Age", "Family history", "Being overweight or obese", "High-sodium diet", "Lack of physical activity", "Smoking and excessive alcohol consumption"],
    "Heart Disease": ["High blood pressure", "High cholesterol", "Diabetes", "Smoking", "Obesity", "Family history"],
    "Asthma": ["Family history of asthma or allergies", "Exposure to secondhand smoke", "Childhood respiratory infections", "Exposure to allergens or irritants"],
    "Anemia": ["Inadequate diet (low in iron, vitamin B12, or folate)", "Chronic diseases", "Family history", "Menstruation"],
    "Migraine": ["Family history", "Age (most common in 20s-40s)", "Being female", "Hormonal changes", "Stress"],
    "Arthritis": ["Family history", "Age", "Previous joint injury", "Obesity"],
    "Pneumonia": ["Age (very young or over 65)", "Smoking", "Weakened immune system", "Chronic lung diseases like asthma or COPD"],
    "Tuberculosis": ["Weakened immune system (e.g., from HIV, diabetes)", "Close contact with an infected person", "Living in or traveling to areas where TB is common"],
    "Dengue": ["Living in or traveling to tropical and subtropical areas", "Previous infection with a dengue virus (increases risk of severe dengue)"],
}


SYMPTOM_DISEASE_MAP = {
    # Common Symptoms
    "Fever": ["Flu", "Common Cold", "COVID-19", "Typhoid", "Dengue", "Chikungunya", "Malaria", "Pneumonia", "Strep Throat", "Measles"],
    "Cough": ["Flu", "Common Cold", "COVID-19", "Tuberculosis", "Asthma", "Bronchitis", "Pneumonia", "Measles"],
    "Headache": ["Flu", "Common Cold", "Dengue", "Typhoid", "Hypertension", "Migraine", "Malaria", "Strep Throat"],
    "Fatigue": ["Flu", "COVID-19", "Anemia", "Diabetes", "Tuberculosis", "Lupus", "Hypothyroidism", "Malaria", "Hepatitis", "Heart Disease"],
    "Sore Throat": ["Common Cold", "Flu", "COVID-19", "Strep Throat", "Measles"],
    "Runny or Stuffy Nose": ["Common Cold", "Flu", "Allergies", "Measles"],
    "Body Aches": ["Flu", "Dengue", "Chikungunya", "COVID-19", "Malaria", "Lupus", "Arthritis"],
    # Digestive Symptoms
    "Nausea": ["Food Poisoning", "Typhoid", "Gastroenteritis", "Migraine", "Hepatitis"],
    "Vomiting": ["Food Poisoning", "Typhoid", "Gastroenteritis", "Migraine"],
    "Diarrhea": ["Food Poisoning", "Typhoid", "Gastroenteritis", "Irritable Bowel Syndrome"],
    "Abdominal Pain": ["Food Poisoning", "Typhoid", "Gastroenteritis", "Appendicitis", "Irritable Bowel Syndrome", "Hepatitis"],
    "Constipation": ["Irritable Bowel Syndrome", "Hypothyroidism"],
    "Bloating": ["Irritable Bowel Syndrome", "Food Poisoning", "Gastroenteritis"],
    # Respiratory Symptoms
    "Shortness of Breath": ["COVID-19", "Asthma", "Heart Disease", "Anemia", "Pneumonia"],
    "Chest Pain": ["Heart Disease", "COVID-19", "Tuberculosis", "Pneumonia", "Gastroesophageal Reflux Disease (GERD)"],
    "Wheezing": ["Asthma", "Bronchitis"],
    # Skin Symptoms
    "Rash": ["Dengue", "Chikungunya", "Lupus", "Allergies", "Measles", "Chickenpox"],
    "Pale Skin": ["Anemia"],
    "Yellowish Skin (Jaundice)": ["Hepatitis", "Liver Disease", "Malaria"],
    "Itchy Skin": ["Allergies", "Eczema", "Chickenpox"],
    # Other Specific Symptoms
    "Joint Pain": ["Chikungunya", "Dengue", "Lupus", "Arthritis", "Malaria", "Flu"],
    "Increased Thirst": ["Diabetes"],
    "Frequent Urination": ["Diabetes", "Urinary Tract Infection (UTI)"],
    "Unexplained Weight Loss": ["Diabetes", "Tuberculosis", "Hyperthyroidism", "Cancer"],
    "Unexplained Weight Gain": ["Hypothyroidism", "Hypertension", "Heart Disease"],
    "High Blood Pressure": ["Hypertension"],
    "Loss of Taste or Smell": ["COVID-19"],
    "Swelling in Joints": ["Lupus", "Chikungunya", "Arthritis"],
    "Chills": ["Malaria", "Flu", "Pneumonia", "Typhoid", "Urinary Tract Infection (UTI)"],
    "Burning Sensation during Urination": ["Urinary Tract Infection (UTI)"],
    "Sensitivity to Light": ["Migraine", "Measles"],
    "Dark Urine": ["Hepatitis", "Dengue"]
}

SYMPTOM_SEVERITY = {
    "Fever": 2, "Cough": 2, "Headache": 1, "Fatigue": 2, "Sore Throat": 1, "Runny or Stuffy Nose": 1,
    "Body Aches": 2, "Nausea": 2, "Vomiting": 3, "Diarrhea": 2, "Abdominal Pain": 4,
    "Constipation": 1, "Bloating": 1, "Shortness of Breath": 5, "Chest Pain": 5,
    "Wheezing": 4, "Rash": 2, "Pale Skin": 2, "Yellowish Skin (Jaundice)": 4,
    "Itchy Skin": 1, "Joint Pain": 3, "Increased Thirst": 3, "Frequent Urination": 3,
    "Unexplained Weight Loss": 4, "Unexplained Weight Gain": 2, "High Blood Pressure": 4,
    "Loss of Taste or Smell": 3, "Swelling in Joints": 3, "Chills": 3,
    "Burning Sensation during Urination": 2, "Sensitivity to Light": 2, "Dark Urine": 3
}

DISEASE_MEDICINE = {
    "Typhoid": ["Ciprofloxacin", "Azithromycin", "Ceftriaxone"],
    "COVID-19": ["Paxlovid (consult doctor)", "Remdesivir (in-hospital)", "Paracetamol for fever"],
    "Diabetes": ["Metformin", "Insulin", "Glipizide", "Sitagliptin"],
    "Dengue": ["Paracetamol (Acetaminophen)", "Oral Rehydration Salts (ORS)", "Fluid management"],
    "Chikungunya": ["Paracetamol", "NSAIDs like Ibuprofen (with caution)"],
    "Tuberculosis": ["Isoniazid", "Rifampicin", "Ethambutol", "Pyrazinamide"],
    "Anemia": ["Ferrous Sulfate (Iron)", "Folic Acid", "Vitamin B12 injections"],
    "Hypothyroidism": ["Levothyroxine"],
    "Hyperthyroidism": ["Methimazole", "Propylthiouracil"],
    "Flu": ["Oseltamivir (Tamiflu)", "Zanamivir (Relenza)"],
    "Common Cold": ["Decongestants", "Antihistamines", "Pain relievers"],
    "Food Poisoning": ["ORS", "Loperamide (for diarrhea, with caution)", "Antibiotics if bacterial"],
    "Hypertension": ["Amlodipine", "Lisinopril", "Losartan", "Hydrochlorothiazide"],
    "Asthma": ["Albuterol (Salbutamol) Inhaler", "Fluticasone Inhaler", "Montelukast"],
    "Heart Disease": ["Aspirin", "Atorvastatin (Statins)", "Nitroglycerin", "Metoprolol"],
    "Lupus": ["Hydroxychloroquine", "Prednisone (Steroids)", "Mycophenolate mofetil"],
    "Urinary Tract Infection (UTI)": ["Nitrofurantoin", "Trimethoprim-sulfamethoxazole"],
    "Malaria": ["Artemether-lumefantrine", "Chloroquine (region-dependent)"],
    "Migraine": ["Sumatriptan", "Ibuprofen", "Topiramate (preventive)"],
    "Arthritis": ["NSAIDs (Ibuprofen, Naproxen)", "DMARDs (Methotrexate)", "Biologics"],
    "Eczema": ["Topical corticosteroids", "Moisturizers", "Antihistamines"],
    "Hepatitis": ["Antiviral medications (specific to type)", "Supportive care"]
}

MEDICINE_EXPLANATIONS = {
    "Paracetamol": "A common pain reliever (analgesic) and fever reducer (antipyretic). Available over-the-counter.",
    "Ciprofloxacin": "A broad-spectrum antibiotic used to treat a variety of bacterial infections, including Typhoid and some UTIs.",
    "Metformin": "A first-line medication for the treatment of type 2 diabetes, helping to control blood sugar levels by improving how the body handles insulin.",
    "ORS": "Oral Rehydration Salts. A solution of sugars and salts used to prevent and treat dehydration, especially from diarrhea or vomiting.",
    "Isoniazid": "A primary antibiotic specifically used in the long-term treatment of Tuberculosis (TB).",
    "Levothyroxine": "A synthetic thyroid hormone medication used to treat an underactive thyroid (hypothyroidism).",
    "Amlodipine": "A calcium channel blocker medication used to treat high blood pressure and chest pain (angina) by relaxing blood vessels.",
    "Albuterol (Salbutamol) Inhaler": "A fast-acting 'reliever' inhaler (bronchodilator) that opens up the airways during an asthma attack.",
    "Aspirin": "In low doses, it's used as an antiplatelet agent (blood thinner) to help prevent heart attacks and strokes in high-risk individuals.",
    "Hydroxychloroquine": "An anti-malarial drug that is also widely used as a DMARD (disease-modifying antirheumatic drug) to manage autoimmune diseases like Lupus.",
    "Nitrofurantoin": "An antibiotic commonly prescribed to treat and prevent urinary tract infections (UTIs).",
    "Atorvastatin (Statins)": "A type of drug used to lower cholesterol levels in the blood, reducing the risk of heart disease.",
    "Prednisone (Steroids)": "A corticosteroid used to reduce inflammation and suppress the immune system in conditions like severe asthma, arthritis, and lupus."
}

DISEASE_BLOOD_TESTS = {
    "Typhoid": ["Blood Culture", "Widal Test", "Typhidot Test"],
    "COVID-19": ["RT-PCR", "Rapid Antigen Test", "CBC", "D-Dimer", "CRP"],
    "Diabetes": ["Fasting Blood Sugar", "HbA1c", "Oral Glucose Tolerance Test"],
    "Dengue": ["NS1 Antigen Test", "CBC (for Platelet Count)", "Dengue IgM/IgG Antibody Test"],
    "Chikungunya": ["Chikungunya IgM Antibody Test", "RT-PCR for Chikungunya virus"],
    "Tuberculosis": ["IGRA (Interferon-Gamma Release Assay)", "Sputum AFB Smear", "Chest X-Ray"],
    "Anemia": ["Complete Blood Count (CBC)", "Iron Panel (Serum Iron, Ferritin)", "Vitamin B12 & Folate levels"],
    "Thyroid": ["TSH (Thyroid-Stimulating Hormone)", "Free T3", "Free T4", "Thyroid Antibody Test"],
    "Hypertension": ["Lipid Profile", "Basic Metabolic Panel (Kidney function, Electrolytes)", "Urinalysis"],
    "Heart Disease": ["ECG", "Troponin T Test", "Lipid Profile", "Echocardiogram", "Stress Test"],
    "Lupus": ["ANA (Antinuclear Antibody) Panel", "Anti-dsDNA Antibody Test", "ESR & CRP"],
    "Urinary Tract Infection (UTI)": ["Urine Analysis", "Urine Culture"],
    "Malaria": ["Malarial Parasite Smear (Microscopy)", "Rapid Diagnostic Test (RDT) for Malaria"],
    "Hepatitis": ["Hepatitis Panel (A, B, C antibodies/antigens)", "Liver Function Tests (LFTs)"]
}

TEST_EXPLANATIONS = {
    "Blood Culture": "A test to detect bacteria or fungi in the blood. It's the gold standard for diagnosing bloodstream infections like Typhoid.",
    "RT-PCR": "The most reliable molecular test for detecting the presence of viral RNA, such as from the SARS-CoV-2 virus.",
    "HbA1c": "Measures your average blood sugar levels over the past 2-3 months, giving a long-term view of diabetes control.",
    "NS1 Antigen Test": "A blood test that detects a protein of the Dengue virus. It is most effective in the first few days of infection.",
    "Platelet Count": "A crucial part of a Complete Blood Count (CBC) that measures the number of platelets. A low count is a key indicator of severe Dengue.",
    "ECG": "An Electrocardiogram records the heart's electrical signals. It can detect heart rhythm problems and signs of a heart attack.",
    "ANA Test": "An Antinuclear Antibody test is a primary screening tool for autoimmune disorders like Lupus.",
    "Urine Analysis": "A standard urine test to detect the presence of bacteria, white blood cells, and other signs of a UTI.",
    "Liver Function Tests (LFTs)": "A panel of blood tests that measure different enzymes and proteins produced by the liver, used to check for liver damage or disease.",
    "IGRA (Interferon-Gamma Release Assay)": "A blood test for Tuberculosis that measures the immune system's reaction to TB bacteria."
}

DISEASE_PREVENTION = {
    "Common Cold": ["Frequent hand washing with soap and water", "Avoiding touching your eyes, nose, and mouth", "Maintaining a healthy lifestyle with good nutrition and sleep"],
    "Flu (Influenza)": ["Getting the annual flu vaccination is the most effective prevention", "Good hand hygiene", "Avoiding crowded places during peak flu season"],
    "COVID-19": ["Vaccination and staying up-to-date with boosters", "Wearing well-fitting masks in high-risk settings", "Ensuring good ventilation in indoor spaces", "Practicing good hand hygiene"],
    "Diabetes": ["Maintaining a healthy body weight", "Engaging in regular physical activity (at least 150 minutes/week)", "Eating a balanced diet rich in whole grains, fruits, and vegetables, and low in processed sugars"],
    "Hypertension": ["Reducing sodium (salt) intake", "Regular aerobic exercise", "Limiting alcohol consumption", "Avoiding tobacco use", "Managing stress effectively"],
    "Anemia": ["Eating iron-rich foods like red meat, beans, and spinach", "Consuming Vitamin C-rich foods (like citrus fruits) to enhance iron absorption"],
    "Typhoid": ["Getting vaccinated, especially before traveling to high-risk areas", "Eating safe, thoroughly cooked food", "Drinking only bottled or boiled water"],
    "Dengue": ["Preventing mosquito bites by using repellent (with DEET), wearing long sleeves and pants", "Eliminating stagnant water sources around homes where mosquitoes breed"],
    "Malaria": ["Using insecticide-treated mosquito nets", "Taking antimalarial medication when traveling to endemic areas", "Using insect repellent"],
    "Urinary Tract Infection (UTI)": ["Drinking plenty of water to flush out bacteria", "Wiping from front to back after using the toilet", "Urinating soon after intercourse"]
}

HEALTH_METRIC_RANGES = {
    "blood_pressure": {
        "Normal": lambda s, d: s < 120 and d < 80,
        "Elevated": lambda s, d: 120 <= s <= 129 and d < 80,
        "Hypertension Stage 1": lambda s, d: 130 <= s <= 139 or 80 <= d <= 89,
        "Hypertension Stage 2": lambda s, d: s >= 140 or d >= 90,
        "Hypertensive Crisis": lambda s, d: s > 180 or d > 120
    },
    "blood_sugar": {
        "Normal (Fasting)": lambda val: val < 100,
        "Prediabetes (Fasting)": lambda val: 100 <= val <= 125,
        "Diabetes (Fasting)": lambda val: val >= 126
    }
}

FIRST_AID_GUIDELINES = {
    "Severe Bleeding": ["Call for emergency help immediately.", "Wear disposable gloves if available to protect yourself.", "Apply firm, direct pressure on the wound using a clean cloth or sterile bandage.", "If bleeding soaks through the material, do not remove it. Add another cloth on top.", "If possible, raise the injured limb above the level of the heart.", "Keep the person calm and warm to prevent shock."],
    "Fracture": ["Do not move the person unless they are in immediate danger.", "Do not try to realign the bone or push a bone back in.", "Immobilize the injured area using a splint or sling. You can use rolled-up newspapers or boards.", "Apply ice packs wrapped in a cloth to reduce swelling and pain.", "If the skin is broken, cover it with a sterile dressing to prevent infection.", "Seek immediate medical help."],
    "Burns (Minor)": ["Cool the burn immediately under cool (not cold) running water for at least 10-15 minutes.", "Remove jewelry or tight items from the affected area gently and quickly.", "Cover the burn with a sterile, non-adhesive bandage or a clean cloth.", "Do not apply ice, butter, or ointments, as they can cause more damage.", "Take an over-the-counter pain reliever if necessary."],
    "Snake Bite": ["Keep the person calm and still to slow the spread of venom.", "Position the bitten area at or preferably below the level of the heart.", "Wash the bite with soap and water.", "Cover the bite with a clean, dry dressing.", "Seek emergency medical help immediately. Do not cut the wound, try to suck out the venom, or apply a tourniquet."],
    "Choking": ["Encourage the person to cough forcefully.", "If they cannot speak, cough, or breathe, perform the 'five-and-five' approach: Give 5 back blows between the person's shoulder blades with the heel of your hand.", "Follow with 5 abdominal thrusts (Heimlich maneuver).", "Alternate between 5 blows and 5 thrusts until the blockage is dislodged or medical help arrives."],
    "Seizure": ["Ease the person to the floor and gently turn them onto one side to help with breathing.", "Clear the area of any hard or sharp objects to prevent injury.", "Place something soft and flat, like a folded jacket, under their head.", "Do not hold them down or try to stop their movements.", "Do not put anything in their mouth.", "Time the seizure. Call for help if it lasts longer than 5 minutes."]
}

EMERGENCY_GUIDELINES = {
    "Earthquake": ["If indoors, Drop, Cover, and Hold On under a sturdy table or desk. Stay away from windows and heavy furniture.", "If outdoors, move to an open area away from buildings, trees, and utility wires.", "If in a car, stop in a clear area and stay in the vehicle until the shaking stops."],
    "Tsunami": ["Move to higher ground immediately (at least 100 feet or 30 meters above sea level).", "Do not wait for an official warning if you are in a coastal area and feel a strong earthquake.", "A tsunami is a series of waves; do not return to low-lying areas until authorities say it is safe."],
    "Pandemic": ["Follow guidance from public health authorities like the WHO and local health departments.", "Wash hands frequently with soap and water for at least 20 seconds.", "Wear a well-fitting mask in crowded or high-risk settings.", "Maintain physical distance and avoid large gatherings when community transmission is high."],
    "Flood": ["Evacuate immediately if advised by authorities. Follow designated evacuation routes.", "Avoid walking or driving through floodwaters. Just six inches of moving water can knock you down.", "Move to the highest level of your home if trapped and wait for rescue.", "Turn off utilities at the main switches if instructed to do so."]
}
