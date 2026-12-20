from dotenv import load_dotenv
from google import genai

load_dotenv()           #loads GEMINI_API_KEY from .env 
client = genai.Client() #automatically uses GEMINI_API_KEY 

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Say hello to Jovian in one short sentence.",
)

print(response.text)