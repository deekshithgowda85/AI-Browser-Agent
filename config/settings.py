import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
GEMINI_API_URL = 'https://generativelanguage.googleapis.com/v1/models/gemini-2.0-flash:generateContent'

# Browser settings
BROWSER_TIMEOUT = 15000
HEADLESS = False

# Agent settings
MAX_STEPS = 10
STEP_DELAY = 1
