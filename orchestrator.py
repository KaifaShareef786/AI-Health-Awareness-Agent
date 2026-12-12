
import os

from google import genai
from google.genai import types

from agents import (
    perception_agent,
    decision_agent,
    knowledge_agent,
    prevention_agent,
    safety_agent,
    analytics_agent
)

from safety import check_emergency, EMERGENCY_RESPONSE


class HealthOrchestrator:

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise RuntimeError("GEMINI_API_KEY is not configured.")

        self.client = genai.Client(api_key=api_key)

        self.model = os.getenv(
            "GEMINI_MODEL",
            "gemini-2.5-flash"
        )

    def process(self, message: str, history=None):

        # 1. Emergency safety gate
        if check_emergency(message):
            return {
                "response": EMERGENCY_RESPONSE,
                "agent": "Safety Agent",
                "emergency": True,
                "category": "Emergency guidance"
            }

        # 2. Perception
        perception = perception_agent(message)

        # 3. Decision
        decision = decision_agent(perception)

        # 4. Knowledge retrieval
        knowledge = knowledge_agent(message)

        # 5. Prevention guidance
        prevention = prevention_agent(message)

        # 6. Safety rules
        safety = safety_agent()

        # 7. Analytics metadata
        analytics = analytics_agent(message, decision)

        system_instruction = f"""
        You are HealthMind AI, a responsible public health
        education assistant.

        {safety["rules"]}

        LANGUAGE:
        Reply in the language used by the user.
        Support English, Urdu and Roman Urdu.

        AGENT COORDINATION:

        Perception:
        {perception}

        Decision:
        {decision}

        Knowledge:
        {knowledge["context"]}

        Prevention:
        {prevention["task"]}

        Analytics:
        {analytics}

        ANSWER REQUIREMENTS:
        - Give simple, understandable health education.
        - Never claim to diagnose the user.
        - Do not prescribe medicine.
        - Distinguish general information from uncertainty.
        - Do not pretend that listed websites were searched live.
        - Encourage professional medical consultation when appropriate.
        - Mention reliable sources only when actually supported.
        - Do not force irrelevant response sections.
        """

        conversation_context = ""

        if history:
            for item in history[-8:]:
                role = item.get("role", "")
                content = item.get("content", "")

                if role in ("user", "assistant") and content:
                    conversation_context += (
                        f"\n{role.upper()}: {content[:2000]}"
                    )

        prompt = f"""
        Conversation context:
        {conversation_context}

        Current user question:
        {message}

        Provide a safe and useful educational response.
        """

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.3,
                max_output_tokens=1200
            )
        )

        answer = response.text or (
            "I could not generate a response. Please try again."
        )

        return {
            "response": answer,
            "agent": "Central AI Orchestrator",
            "emergency": False,
            "category": decision["selected_task"],
            "agents": [
                "Perception Agent",
                "Decision Agent",
                "Knowledge Agent",
                "Prevention Agent",
                "Safety Agent",
                "Analytics Agent"
            ]
        }
