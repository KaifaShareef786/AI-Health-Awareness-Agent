
from knowledge import build_knowledge_context
from safety import safety_instruction


def perception_agent(message: str) -> dict:
    text = message.lower()

    categories = {
        "symptoms": ["symptom", "pain", "fever", "cough"],
        "disease": ["diabetes", "cancer", "heart", "disease"],
        "prevention": ["prevent", "avoid", "protection"],
        "lifestyle": ["diet", "exercise", "sleep", "water"],
        "mental_wellness": ["stress", "anxiety", "mental"]
    }

    detected = [
        category
        for category, keywords in categories.items()
        if any(word in text for word in keywords)
    ]

    return {
        "agent": "Perception Agent",
        "intent": detected or ["general_health_education"],
        "language_hint": (
            "Roman Urdu"
            if any(word in text for word in [
                "hai", "kya", "mujhe", "kaise", "kyun"
            ])
            else "English or other language"
        )
    }


def decision_agent(perception: dict) -> dict:
    intents = perception["intent"]

    if "symptoms" in intents:
        task = "General symptom awareness"

    elif "prevention" in intents:
        task = "Preventive health education"

    elif "lifestyle" in intents:
        task = "Healthy lifestyle education"

    elif "mental_wellness" in intents:
        task = "Mental wellbeing education"

    elif "disease" in intents:
        task = "Disease awareness education"

    else:
        task = "General public health education"

    return {
        "agent": "Decision Agent",
        "selected_task": task
    }


def knowledge_agent(message: str) -> dict:
    return {
        "agent": "Knowledge Agent",
        "context": build_knowledge_context(message)
    }


def prevention_agent(message: str) -> dict:
    return {
        "agent": "Prevention Agent",
        "task": (
            "When relevant, explain general healthy lifestyle habits, "
            "including balanced nutrition, physical activity, "
            "adequate sleep and hydration. Avoid guarantees."
        )
    }


def safety_agent() -> dict:
    return {
        "agent": "Safety Agent",
        "rules": safety_instruction()
    }


def analytics_agent(message: str, intent: dict) -> dict:
    return {
        "agent": "Analytics Agent",
        "category": intent["selected_task"],
        "message_length": len(message),
        "status": "Processed"
    }
