from pyht import Client
from dotenv import load_dotenv
from pyht.client import TTSOptions
import os
import requests
load_dotenv()
user_id=os.getenv("PLAYHT_USER_ID")
api_key=os.getenv("PLAYHT_API_KEY")

client = Client(
    user_id=user_id,
    api_key=api_key,
)
options = TTSOptions(voice="s3://voice-cloning-zero-shot/2bc098a7-c1fc-4b32-9452-556c5ab4814e/jason/manifest.json")
# Open a file to save the audio
with open("output_jason.wav", "wb") as audio_file:
    for chunk in client.tts("Hi, I'm Jennifer from Play. How can I help you today?", options, voice_engine = 'PlayDialog-http'):
        # Write the audio chunk to the file
        audio_file.write(chunk)

print("Audio saved as output_jenn.wav")