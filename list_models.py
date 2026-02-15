from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("AIzaSyAxjje6-R82DChLv1rcJGJITr2Hsuc76R8"))

for model in client.models.list():
    print(model.name)
