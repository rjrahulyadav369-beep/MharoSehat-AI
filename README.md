# MharoSehat AI Doctor Assistant

This repository now includes a Python-based medical assistant for doctors that can help with:

- patient case intake
- symptom summarization
- red-flag detection for urgent conditions
- likely differential diagnosis suggestions
- next-step recommendations for follow-up testing or evaluation

It is designed as a clinical support tool and not a replacement for a licensed clinician's judgment.

## Features

- Structured patient intake for age, sex, symptoms, duration, history, and vitals
- Rule-based clinical assistant for quick triage support
- Optional OpenAI-powered reasoning when an API key is configured
- Command-line usage from the repo root

## Safety disclaimer

This assistant is intended for decision support only. It should never replace clinical evaluation, specialist consultation, emergency care, or established medical protocols.

## Quick start

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Run the assistant:

   ```bash
   python app.py --age 45 --sex female --symptoms fever cough fatigue --duration 3 --history diabetes --allergies penicillin
   ```

3. Optional interactive mode:

   ```bash
   python app.py
   ```

## Example output

```text
Clinical summary:
- 45-year-old female with fever, cough, fatigue for 3 days.
- Relevant history: diabetes

Emergency red flags:
- None detected from the provided symptoms.

Likely differential:
- Viral respiratory infection
- Pneumonia
- Flu-like illness

Recommended next steps:
- Monitor temperature and oxygen saturation
- Check chest exam and vitals
- Consider CBC, chest X-ray if worsening
```

## Project structure

```text
.
├── app.py
├── requirements.txt
├── README.md
└── doctor_assistant/
    ├── __init__.py
    ├── config.py
    └── medical_assistant.py
```

## Notes

- If `OPENAI_API_KEY` is set in your environment, the assistant can enrich its response with LLM-based reasoning.
- If no API key is configured, it works in a robust rule-based mode.
