from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

from .config import MODEL_NAME, OPENAI_API_KEY


@dataclass
class PatientCase:
    age: int | None = None
    sex: str | None = None
    symptoms: List[str] = field(default_factory=list)
    duration: str | None = None
    medical_history: List[str] = field(default_factory=list)
    allergies: List[str] = field(default_factory=list)
    medications: List[str] = field(default_factory=list)
    pregnancy: bool = False
    vitals: Dict[str, str] = field(default_factory=dict)


class ClinicalAssistant:
    RED_FLAG_PATTERNS = {
        "chest pain": "Chest pain may indicate an acute cardiac issue and needs urgent assessment.",
        "shortness of breath": "Shortness of breath can be dangerous and may require urgent evaluation.",
        "severe bleeding": "Severe bleeding is a high-priority emergency concern.",
        "fainting": "Syncope or repeated fainting needs urgent medical evaluation.",
        "confusion": "Acute confusion requires immediate assessment for serious causes.",
        "stroke": "Neurological deficits or sudden weakness may indicate stroke.",
        "seizure": "Seizure activity requires urgent medical review.",
        "altered mental status": "Altered mental status needs urgent evaluation.",
        "cyanosis": "Blue lips or skin suggests inadequate oxygenation.",
        "persistent vomiting": "Persistent vomiting can cause dehydration and may need urgent care.",
        "severe abdominal pain": "Severe abdominal pain may indicate surgical or urgent medical conditions.",
        "suicidal": "Suicidal thoughts or self-harm concerns require emergency support.",
    }

    DIFFERENTIAL_MAP = {
        "fever": ["Viral illness", "Bacterial infection", "Influenza", "Pneumonia"],
        "cough": ["Upper respiratory infection", "Bronchitis", "Pneumonia", "Asthma flare"],
        "fatigue": ["Infection", "Anemia", "Thyroid disorder", "Sleep disturbance"],
        "headache": ["Migraine", "Tension headache", "Sinusitis", "Meningitis if severe with fever or neurological signs"],
        "abdominal pain": ["Gastroenteritis", "Appendicitis", "Gallbladder disease", "Peptic ulcer disease"],
        "dizziness": ["Dehydration", "Orthostatic hypotension", "Anemia", "Vestibular disorder"],
        "shortness of breath": ["Asthma", "COPD exacerbation", "Pneumonia", "Pulmonary embolism"],
        "rash": ["Allergic reaction", "Infection", "Drug reaction", "Autoimmune condition"],
    }

    def assess_patient(self, patient: PatientCase, use_llm: bool = False) -> Dict[str, object]:
        summary = self._build_summary(patient)
        red_flags = self._detect_red_flags(patient)
        differential = self._suggest_differential(patient)
        next_steps = self._suggest_next_steps(patient, red_flags)

        result = {
            "patient_summary": summary,
            "red_flags": red_flags,
            "differential": differential,
            "next_steps": next_steps,
            "llm_note": "",
        }

        if use_llm and OPENAI_API_KEY and OpenAI is not None:
            result["llm_note"] = self._generate_llm_note(patient, result)

        return result

    def _build_summary(self, patient: PatientCase) -> str:
        age = patient.age if patient.age is not None else "unknown age"
        sex = patient.sex if patient.sex else "patient"
        symptoms = ", ".join(patient.symptoms) if patient.symptoms else "no specific symptoms reported"
        duration = patient.duration or "not specified"
        history = ", ".join(patient.medical_history) if patient.medical_history else "no major history provided"
        return f"{age}-year-old {sex} with {symptoms} for {duration}. Relevant history: {history}."

    def _detect_red_flags(self, patient: PatientCase) -> List[str]:
        symptom_text = " ".join(patient.symptoms).lower()
        flags = []

        for pattern, message in self.RED_FLAG_PATTERNS.items():
            if pattern in symptom_text:
                flags.append(message)

        if patient.pregnancy and ("bleeding" in symptom_text or "severe pain" in symptom_text):
            flags.append("Pregnancy-related bleeding or severe pain requires urgent assessment.")

        if patient.vitals:
            temp = patient.vitals.get("temp")
            if temp:
                try:
                    value = float(temp)
                    if value >= 39.5:
                        flags.append("Very high fever warrants urgent review, especially if accompanied by confusion or breathing difficulty.")
                except ValueError:
                    pass

            oxygen = patient.vitals.get("spo2") or patient.vitals.get("oxygen")
            if oxygen:
                try:
                    if float(oxygen) < 92:
                        flags.append("Low oxygen saturation suggests possible respiratory compromise.")
                except ValueError:
                    pass

        return flags

    def _suggest_differential(self, patient: PatientCase) -> List[str]:
        symptom_text = " ".join(patient.symptoms).lower()
        options = []

        for keyword, diagnoses in self.DIFFERENTIAL_MAP.items():
            if keyword in symptom_text:
                options.extend(diagnoses)

        if not options:
            options = [
                "Undifferentiated medical presentation",
                "Acute infection",
                "Metabolic or inflammatory condition",
            ]

        deduped = []
        for item in options:
            if item not in deduped:
                deduped.append(item)
        return deduped[:6]

    def _suggest_next_steps(self, patient: PatientCase, red_flags: List[str]) -> List[str]:
        steps = []

        if red_flags:
            steps.append("Immediate clinical evaluation and escalation if the patient has severe symptoms or worsening signs.")
            steps.append("Assess vitals, oxygen saturation, mental status, and hemodynamic stability.")
        else:
            steps.append("Take focused history and physical exam, including symptom timing and triggers.")
            steps.append("Repeat vitals and assess for progression or worsening of symptoms.")

        if patient.medical_history:
            steps.append("Review chronic conditions and medication interactions that may influence the current presentation.")

        if patient.symptoms:
            steps.append("Consider relevant investigations based on symptoms, such as CBC, inflammatory markers, imaging, or specialist referral.")

        steps.append("Document patient counseling, safety precautions, and follow-up plan clearly.")
        return steps

    def _generate_llm_note(self, patient: PatientCase, result: Dict[str, object]) -> str:
        client = OpenAI(api_key=OPENAI_API_KEY)
        prompt = (
            "You are an assistant for clinical decision support. "
            "Provide a concise, non-diagnostic note to a doctor based on the case below. "
            "Emphasize urgency, differential thinking, and safety. "
            "Do not present this as definitive medical advice.\n\n"
            f"Age: {patient.age}\n"
            f"Sex: {patient.sex}\n"
            f"Symptoms: {patient.symptoms}\n"
            f"Duration: {patient.duration}\n"
            f"Medical history: {patient.medical_history}\n"
            f"Allergies: {patient.allergies}\n"
            f"Medications: {patient.medications}\n"
            f"Vitals: {patient.vitals}\n"
            f"Red flags: {result['red_flags']}\n"
            f"Differential: {result['differential']}\n"
        )

        completion = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": "You are a careful clinical support assistant. Keep responses brief, evidence-informed, and safety-focused."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
            max_tokens=300,
        )
        return completion.choices[0].message.content.strip()
