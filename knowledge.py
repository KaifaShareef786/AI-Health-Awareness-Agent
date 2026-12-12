
HEALTH_SOURCES = [
    {
        "name": "World Health Organization",
        "url": "https://www.who.int/health-topics",
        "description": "Global public health education and health topics."
    },
    {
        "name": "Centers for Disease Control",
        "url": "https://www.cdc.gov/",
        "description": "Disease prevention and public health information."
    },
    {
        "name": "National Health Service",
        "url": "https://www.nhs.uk/conditions/",
        "description": "Health conditions and general symptom education."
    },
    {
        "name": "MedlinePlus",
        "url": "https://medlineplus.gov/",
        "description": "Health information for the general public."
    }
]

HEALTH_TOPICS = {
    "diabetes": [
        "Blood glucose awareness",
        "General symptoms",
        "Healthy lifestyle",
        "Professional screening"
    ],
    "heart health": [
        "Heart health awareness",
        "Physical activity",
        "Balanced nutrition",
        "Professional assessment"
    ],
    "sleep": [
        "Sleep hygiene",
        "Healthy sleep routines",
        "Lifestyle education"
    ],
    "nutrition": [
        "Balanced diet",
        "Food diversity",
        "Hydration",
        "Healthy eating habits"
    ],
    "mental wellness": [
        "Stress management",
        "Emotional wellbeing",
        "Professional support"
    ]
}


def get_relevant_topics(query: str):
    query = query.lower()
    results = []

    for topic, information in HEALTH_TOPICS.items():
        if topic in query:
            results.append({
                "topic": topic,
                "information": information
            })

    return results


def get_health_sources():
    return HEALTH_SOURCES


def build_knowledge_context(query: str) -> str:
    topics = get_relevant_topics(query)

    context = [
        "Approved educational resource directory:",
        str(HEALTH_SOURCES),
        "Relevant locally configured topics:",
        str(topics)
    ]

    return "\n".join(context)
