
import os
import json
from google import genai


class GeminiAgent:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("Gemini API key not found.")

        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-3.5-flash-lite"

    def analyze_mission(self, context):

        prompt = f"""
        You are the reasoning component of a simulated
        multi-UAV surveillance mission planning system.

        Analyze the following mission information:

        {json.dumps(context, indent=2)}

        Select the most suitable UAV.

        Consider:
        1. UAV availability
        2. Battery level
        3. Distance to the target
        4. Return distance to the home position
        5. Mission priority
        6. Safety reserve of 10 battery units

        A UAV can only be selected if:

        - Its status is AVAILABLE.
        - A valid outbound route exists.
        - A valid return route exists.
        - Its battery is at least equal to:
          outbound distance + return distance + 10.

        Do not assume detected people or vehicles
        are threats.

        Return ONLY a valid JSON object:

        {{
            "selected_uav": "UAV-2",
            "reasoning": "Explain the selection briefly."
        }}

        If no UAV is suitable, use null for selected_uav.

        Do not include Markdown or extra text.
        """

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config={
                "http_options": {
                    "timeout": 30000
                }
            }
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        response_text = response.text.strip()

        # Handle optional Markdown code fences
        response_text = response_text.replace(
            "```json", ""
        ).replace("```", "").strip()

        result = json.loads(response_text)

        if (
            not isinstance(result, dict)
            or (
                result.get("selected_uav") is not None
                and not isinstance(result.get("selected_uav"), str)
            )
            or not isinstance(result.get("reasoning"), str)
        ):
            raise ValueError("Invalid Gemini response structure.")

        return result
