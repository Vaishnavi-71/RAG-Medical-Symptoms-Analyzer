import re
import fitz


def extract_text_from_pdf(file_path: str) -> str:
    text = ""

    pdf = fitz.open(file_path)

    for page in pdf:
        text += page.get_text()

    return text


def extract_abnormal_values(report_text: str):
    findings = {}

    patterns = {
        "hemoglobin": r"hemoglobin\s*[:\-]?\s*(\d+\.?\d*)",
        "glucose": r"(?:fasting\s*)?glucose\s*[:\-]?\s*(\d+\.?\d*)",
        "hba1c": r"hba1c\s*[:\-]?\s*(\d+\.?\d*)",
        "tsh": r"tsh\s*[:\-]?\s*(\d+\.?\d*)",
        "ldl": r"ldl\s*[:\-]?\s*(\d+\.?\d*)",
        "cholesterol": r"cholesterol\s*[:\-]?\s*(\d+\.?\d*)",
        "wbc": r"wbc\s*[:\-]?\s*(\d+\.?\d*)",
        "vitamin_b12": r"(?:vitamin\s*b12|b12)\s*[:\-]?\s*(\d+\.?\d*)",
        "rbc": r"rbc\s*count\s*[:\-]?\s*(\d+\.?\d*)",
        "platelets": r"platelets\s*[:\-]?\s*(\d+\.?\d*)",
        "triglycerides": r"triglycerides\s*[:\-]?\s*(\d+\.?\d*)",
        "hdl": r"hdl\s*[:\-]?\s*(\d+\.?\d*)"
    }

    text = report_text.lower()

    for key, pattern in patterns.items():
        match = re.search(pattern, text)
        if match:
            findings[key] = float(match.group(1))

    abnormal = {}

    if findings.get("hemoglobin", 100) < 12:
        abnormal["hemoglobin"] = "low hemoglobin"

    if findings.get("glucose", 0) > 126:
        abnormal["glucose"] = "high fasting glucose"

    if findings.get("hba1c", 0) > 6.5:
        abnormal["hba1c"] = "high HbA1c"

    if findings.get("tsh", 0) > 4.5:
        abnormal["tsh"] = "high TSH"

    if findings.get("tsh", 2) < 0.4:
        abnormal["tsh"] = "low TSH"

    if findings.get("ldl", 0) > 130:
        abnormal["ldl"] = "high LDL"

    if findings.get("cholesterol", 0) > 200:
        abnormal["cholesterol"] = "high total cholesterol"

    if findings.get("wbc", 0) > 11000:
        abnormal["wbc"] = "high WBC count"

    if findings.get("vitamin_b12", 9999) < 200:
        abnormal["vitamin_b12"] = "low vitamin B12"

    if findings.get("rbc", 100) < 4.2:
        abnormal["rbc"] = "low RBC count"

    if findings.get("platelets", 999999) < 150000:
        abnormal["platelets"] = "low platelet count"

    if findings.get("triglycerides", 0) > 150:
        abnormal["triglycerides"] = "high triglycerides"

    if findings.get("hdl", 100) < 40:
        abnormal["hdl"] = "low HDL"

    return abnormal
