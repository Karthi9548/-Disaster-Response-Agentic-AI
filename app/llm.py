def generate_response(disaster):
    """
    Simulates a Generative AI / LLM response based on the detected disaster.
    In a real-world scenario, you could use the OpenAI API, Google Gemini, or HuggingFace transformers here.
    """
    responses = {
        "flood": (
            "The image analysis indicates a flood scenario. Water levels appear to be "
            "dangerously high, potentially submerging infrastructure and cutting off escape routes. "
            "Immediate threat to life and property is present. Priority should be given to "
            "vulnerable populations in low-lying areas."
        ),
        "fire": (
            "The image analysis indicates an active fire. High temperatures and smoke "
            "are likely spreading rapidly depending on wind conditions. There is an immediate risk "
            "of structural collapse and smoke inhalation. Rapid containment is crucial."
        ),
        "earthquake": (
            "The image analysis indicates structural damage typical of an earthquake. "
            "Debris is visible, and there is a high likelihood of aftershocks. Infrastructure "
            "such as roads and power lines may be compromised."
        )
    }
    
    return responses.get(disaster.lower(), f"An unknown disaster ({disaster}) was detected. Please exercise extreme caution.")