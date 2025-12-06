
from gtts import gTTS
import random

# Sample list of daily farming tips
daily_tips = [
    "Make sure to water your crops early in the morning or late evening to reduce evaporation.",
    "Keep an eye out for unusual spots on leaves, which could be signs of disease.",
    "Rotate your crops each season to keep the soil healthy and prevent pests.",
    "Use natural fertilizers like compost to improve soil quality.",
    "Check weather forecasts regularly to protect your crops from extreme weather."
]

# Select a random tip
tip_of_the_day = random.choice(daily_tips)
print("Today's tip:", tip_of_the_day)

# Convert the tip text to speech in Hindi (you can change the language code)
tts = gTTS(text=tip_of_the_day, lang='en')  # For Hindi, use 'hi'

# Save the audio file
tts.save("daily_tip.mp3")

print("Audio tip saved as daily_tip.mp3")
import os
os.system("start daily_tip.mp3")