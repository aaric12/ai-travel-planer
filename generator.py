from google import genai
from google.genai import types
import re

API_KEY = "AIzaSyDKQ91CMlOPJRjj4CnJY4TolTx4eIQhx7M"
MODEL_ID = "gemini-2.5-flash"


def _build_prompt(destination, days, budget, preference, month, category):
    return f"""
You are a PROFESSIONAL travel planner with deep knowledge of real-world travel in India.

Your task is to create a HIGHLY DETAILED, PRACTICAL, and REALISTIC travel itinerary.

━━━━━━━━━━━━━━━━━━━━━━━
📌 TRIP DETAILS
━━━━━━━━━━━━━━━━━━━━━━━
Destination: {destination}
Duration: {days} days
Budget: ₹{budget} per person
Travel Style: {preference}
Category: {category}
Travel Month: {month}

━━━━━━━━━━━━━━━━━━━━━━━
⚠️ STRICT RULES (VERY IMPORTANT)
━━━━━━━━━━━━━━━━━━━━━━━
1. You MUST generate ALL {days} days (Day 1 to Day {days})
2. DO NOT skip any day
3. DO NOT stop early
4. Use REAL place names (beaches, forts, cafes, temples, markets, etc.)
5. Keep travel realistic (no long impossible travel in one day)
6. Keep budget practical (mid-range, not luxury unless budget allows)
7. Avoid generic phrases like "explore nearby places"
8. Mention SPECIFIC locations and experiences
9. Ensure logical flow of activities (morning → afternoon → evening → night)

━━━━━━━━━━━━━━━━━━━━━━━
📅 OUTPUT FORMAT (FOLLOW STRICTLY)
━━━━━━━━━━━━━━━━━━━━━━━

## 🌍 Overview
Explain briefly why {destination} is ideal for this trip in {month} (weather + vibe).

---

## 📅 Day-wise Itinerary

For EACH day, follow EXACT format:

### Day 1: (Give a creative title like "Beach Exploration & Sunset")

- Morning:
  Mention a SPECIFIC place + what to do there

- Afternoon:
  Activity + location (example: cafe, fort, market)

- Evening:
  Sunset spot / cultural activity / local experience

- Night:
  Dinner suggestion (real food or place) + stay area

Repeat this format for ALL days up to Day {days}

---

## 🍽️ Must-Try Food & Places
- Mention 4–6 REAL dishes or cafes/restaurants
- Include local specialties

---

## 💰 Budget Breakdown (REALISTIC)
Give estimated cost:

- Stay: ₹XXXX
- Food: ₹XXXX
- Transport: ₹XXXX
- Activities: ₹XXXX

TOTAL: ₹XXXX (must be correct sum)

Also add 2–3 money-saving tips.

---

## 📍 Nearby Places (within 100 km)
- Mention 3–4 real places
- Include approximate distance

---

## 🎒 Travel Tips
- Weather tips for {month}
- What to pack
- Safety tips
- Best time to visit places during the day

━━━━━━━━━━━━━━━━━━━━━━━
✨ STYLE
━━━━━━━━━━━━━━━━━━━━━━━
- Use emojis for sections
- Keep formatting clean
- Make it engaging but practical
- Avoid unnecessary fluff
"""


def is_complete(text, days):
    """Check if all days exist"""
    for d in range(1, days + 1):
        if f"Day {d}" not in text:
            return False
    return True


def generate_itinerary(destination, days, budget, preference, month, category):

    try:
        client = genai.Client(api_key=API_KEY)

        prompt = _build_prompt(destination, days, budget, preference, month, category)

        response = client.models.generate_content(
            model=MODEL_ID,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.85,
                max_output_tokens=8192  # 🔥 INCREASED
            )
        )

        text = response.text if response and response.text else ""

        # 🔥 AUTO FIX IF INCOMPLETE
        if not is_complete(text, days):
            fix_prompt = f"""
The itinerary is incomplete.

Continue the remaining days ONLY.

Complete from the missing day up to Day {days}.

Existing plan:
{text}
"""
            fix_response = client.models.generate_content(
                model=MODEL_ID,
                contents=fix_prompt,
                config=types.GenerateContentConfig(
                    temperature=0.8,
                    max_output_tokens=4096
                )
            )

            if fix_response and fix_response.text:
                text += "\n\n" + fix_response.text

        return text if text else "⚠️ Failed to generate itinerary"

    except Exception as e:
        return f"⚠️ Error: {str(e)}"