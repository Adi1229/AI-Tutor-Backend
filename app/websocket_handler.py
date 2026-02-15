from fastapi import WebSocket
import uuid
import json
from app.llm_engine import generate_lesson
import asyncio

async def handle_websocket(websocket: WebSocket):
    await websocket.accept()
    print("WebSocket Connected")

    session_id = str(uuid.uuid4())
    current_segment_index = 0

    while True:
        data = await websocket.receive_text()
        message = json.loads(data)


        if message["type"] == "start_lesson":
            topic = message["topic"]

            lesson_json = generate_lesson(topic)
            lesson = json.loads(lesson_json)

            segments = lesson["segments"]

            await websocket.send_text(json.dumps({
                "type": "lesson_begin",
                "session_id": session_id
            }))

        for index, segment in enumerate(segments):
            current_segment_index = index

            await asyncio.sleep(1.5)

            await websocket.send_text(json.dumps({
                "type": "lesson_segment",
                "segment_index": index,
                "speech": segment["speech"],
                "draw": segment["draw"]
            }))


        await websocket.send_text(json.dumps({
            "type": "lesson_complete"
        }))
