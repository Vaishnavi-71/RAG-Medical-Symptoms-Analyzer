def analyze_symptoms(user_input: str):
    known_symptoms = [
        "fever",
        "fatigue",
        "cough",
        "weight loss",
        "weight gain",
        "frequent urination",
        "excessive thirst",
        "blurred vision",
        "dizziness",
        "weakness",
        "pale skin",
        "hair fall",
        "mood changes",
        "chest pain",
        "chest discomfort",
        "breathing difficulty",
        "sore throat",
        "numbness",
        "tingling",
        "memory problems"
        "headache",
        "body pain",
        "joint pain",
        "rash",
        "chills",
        "sweating",
        "swelling",
        "loss of appetite",
        "nausea",
        "vomiting",
        "yellow skin",
        "abdominal pain",
        "bone pain",
        "muscle weakness",
        "low mood",
        "irregular periods",
        "acne",
        "hair growth",
        "burning urination",
        "lower abdominal pain",
        "sensitivity to light",
        "burning sensation",
        "wheezing",
        "chest tightness",
        "shortness of breath",
        "melancholic"
    ]

    text = user_input.lower()
    detected = []

    for symptom in known_symptoms:
        if symptom in text:
            detected.append(symptom)

    return detected
