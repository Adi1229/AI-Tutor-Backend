import json

def generate_lesson(topic: str):
    mock_response = {
        "segments": [
            {
                "speech": f"Today we will learn about {topic}.",
                "draw": {
                    "type": "text",
                    "content": topic,
                    "position": [100, 200]
                }
            },
            {
                "speech": "Let us begin with the fundamental formula.",
                "draw": {
                    "type": "text",
                    "content": "F = m * a",
                    "position": [120, 250]
                }
            },
            {
                "speech": "Force equals mass multiplied by acceleration.",
                "draw": None
            }
        ]
    }

    return json.dumps(mock_response)
