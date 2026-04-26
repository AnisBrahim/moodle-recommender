from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import pickle

app = FastAPI()

# Autoriser l'interface HTML
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Autorise tout
    allow_credentials=True,
    allow_methods=["*"],  # Autorise GET, POST, etc.
    allow_headers=["*"],  # Autorise tous les headers
)

# --- CHARGEMENT ---
try:
    # On charge le dataframe mis à jour (avec University et Difficulty)
    df = pd.read_pickle('courses.pkl')
    svd = pickle.load(open('svd_model.pkl', 'rb'))
    cosine_sim = pickle.load(open('cosine_sim.pkl', 'rb'))
    print("✅ Modèles et données chargés avec succès !")
except Exception as e:
    print(f"❌ Erreur de chargement : {e}")

@app.get("/")
def home():
    return {"message": "API Moodle active"}

# --- CETTE ROUTE MANQUAIT ---
@app.get("/courses")
def get_courses():
    return df['Course Name'].tolist()

@app.get("/filters")
def get_filters():
    universities = sorted(df['University'].dropna().unique().tolist())
    difficulties = df['Difficulty Level'].unique().tolist()
    return {"universities": universities, "difficulties": difficulties}

@app.get("/recommend")
def recommend(user_id: int, course_name: str, university: str = None, difficulty: str = None):
    matches = df[df['Course Name'].str.contains(course_name, case=False, na=False)]
    if matches.empty: return []
    
    idx = matches.index[0]
    scores_similarite = list(enumerate(cosine_sim[idx]))
    scores_similarite = sorted(scores_similarite, key=lambda x: x[1], reverse=True)
    top_candidates = scores_similarite[1:101]
    
    resultats = []
    for cours_idx, sim_score in top_candidates:
        row = df.loc[cours_idx]
        if university and university != "Toutes" and row['University'] != university: continue
        if difficulty and difficulty != "Tous" and row['Difficulty Level'] != difficulty: continue
            
        prediction = svd.predict(user_id, cours_idx)
        resultats.append({
            'name': row['Course Name'],
            'university': row['University'],
            'difficulty': row['Difficulty Level'],
            'score_predit': round(prediction.est, 2),
            # --- NOUVEAUX DÉTAILS ---
            'description': row['Course Description'],
            'skills': row['Skills'],
            'rating_reel': row['Course Rating'],
            'url': row['Course URL']
        })
    
    return sorted(resultats, key=lambda x: x['score_predit'], reverse=True)[:6]