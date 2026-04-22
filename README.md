# 🌍 GenAI Travel Planner

A production-quality AI-powered travel planning system that combines **Machine Learning** (TF-IDF + Cosine Similarity) with **Generative AI** (Google Gemini) to recommend destinations and generate detailed itineraries — all through a clean Streamlit web interface.

---

## 🎯 Project Overview

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend + Backend | Streamlit | Web interface, user inputs, output display |
| ML Recommendation | Scikit-learn (TF-IDF + Cosine Similarity) | Match user preferences to destinations |
| Generative AI | Google Gemini API (`google-genai`) | Create day-wise itineraries |
| Dataset | 30 Indian destinations (JSON) | ML training and filtering source |

---

## 📁 Project Structure

```
GenAI_Travel_Planner/
├── app.py              ← Streamlit web app (main entry point)
├── ml_model.py         ← TF-IDF + Cosine Similarity recommendation engine
├── generator.py        ← Google Gemini API itinerary generator
├── travel_data.json    ← 30-destination dataset with keyword-rich descriptions
├── requirements.txt    ← Python dependencies
└── README.md           ← This file
```

---

## 🚀 Setup & Run

### 1. Clone / Download the project
```bash
# Or simply place all files in a folder called GenAI_Travel_Planner/
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Get a Gemini API Key
- Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
- Create a project and generate a free API key
- Copy the key (starts with `AIza...`)

### 5. Run the app
```bash
streamlit run app.py
```

### 6. Use the app
1. Open the URL shown in terminal (usually `http://localhost:8501`)
2. Paste your Gemini API key in the sidebar
3. Type your travel preference (e.g. *"beach relaxation water sports tropical"*)
4. Set your budget and number of days
5. Click **🚀 Generate My Travel Plan**

---

## 🧠 How the ML Model Works

```
User Input (text)
       ↓
TF-IDF Vectorizer (fitted on 30 destination descriptions)
       ↓
User Query Vector  ←── Cosine Similarity ──→  Destination Vectors
       ↓
Similarity Scores (0.0 – 1.0) for each destination
       ↓
Filter by Budget → Sort Descending → Return Top 3
```

**Key Scikit-learn components:**
- `TfidfVectorizer(ngram_range=(1,2))` — captures single words AND two-word phrases
- `cosine_similarity()` — measures directional similarity in high-dimensional TF-IDF space
- Budget filtering — ensures recommendations are financially feasible

---

## 🤖 How Gemini AI Works

The top ML recommendation is passed to Gemini with a structured prompt requesting:
- Day-wise activity plan with morning / afternoon / evening / night breakdown
- Must-try local foods
- Budget breakdown table
- Nearby places for day trips
- Packing and travel tips

Model used: `gemini-2.5-flash` (fast, capable, free tier available)

---

## 🗺️ Dataset Categories (30 Destinations)

| Category | Destinations |
|----------|-------------|
| 🏖️ Beach | Goa, Andaman Islands, Lakshadweep, Pondicherry, Varkala |
| 🏔️ Adventure | Manali, Ladakh, Spiti Valley, Zanskar Valley, Kasol |
| 🏛️ Heritage | Jaipur, Mysore, Hampi, Agra, Jodhpur |
| 🕉️ Spiritual | Rishikesh, Varanasi, Amritsar, Pushkar, Haridwar |
| 💑 Romantic | Shimla, Udaipur, Munnar, Nainital |
| 🌿 Nature | Kerala, Coorg, Darjeeling, Ooty, Ranthambore, Lonavala |

---

## 📦 Dependencies

```
streamlit>=1.35.0      # Web framework
scikit-learn>=1.4.0    # ML (TF-IDF + cosine similarity)
numpy>=1.26.0          # Numerical operations
google-genai>=1.0.0    # Gemini API client
```

---

## ⚠️ Error Handling

The app handles all edge cases gracefully:

| Scenario | Handling |
|----------|---------|
| Empty preference input | Validation error with guidance |
| Budget too low | Clear error message |
| No matching destinations | Fallback to budget-only filter |
| Invalid API key | User-friendly message with fix instructions |
| API rate limit hit | Polite retry message |
| Network failure | Network error message |
| Empty Gemini response | Retry prompt shown |

---

## 🎓 For College Submission

This project demonstrates:
1. **Data Engineering** — Structured JSON dataset with keyword-rich descriptions
2. **Machine Learning** — TF-IDF vectorization, cosine similarity, content-based filtering
3. **Generative AI** — Prompt engineering, Gemini API integration, structured output parsing
4. **Full-Stack Development** — Streamlit for both frontend UI and Python backend
5. **Software Engineering** — Modular code, error handling, caching, clean separation of concerns

---

## 📝 License

Free to use for educational and personal projects.
