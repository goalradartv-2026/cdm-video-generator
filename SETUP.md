# 🚀 Configuration Pipeline Vidéo CdM 2026

## Étape 1: Récupérer les clés API (5 min)

### A) Clé API Football (gratuit)
1. Va sur https://www.api-football.com/
2. Clique **"Free Plan"**
3. Inscris-toi → tu reçois une clé par email
4. **Tu as 100 requêtes/jour gratuit** (parfait pour 1-3 vidéos/jour)

### B) Clé Anthropic Claude (payant, mais très cheap)
1. Va sur https://console.anthropic.com/
2. Crée un compte
3. Ajoute un moyen de paiement (carte crédit)
4. Copie ta clé API
5. **Coût réel: ~0.10€ par vidéo** (vraiment pas cher)
   - 1000 vidéos = ~10€

---

## Étape 2: Installation locale (10 min)

### Sur Windows:

```bash
# 1. Installe Python 3.10+ (https://python.org)
#    ✅ Coche "Add Python to PATH"

# 2. Ouvre CMD et copie ceci:

cd %USERPROFILE%\Desktop
git clone https://github.com/USERNAME/cdm-video-generator.git
cd cdm-video-generator

# 3. Installe les dépendances
pip install requests pyttsx3 moviepy python-dotenv anthropic

# 4. Crée le fichier .env (voir plus bas)
```

### Sur Mac/Linux:

```bash
cd ~/Desktop
git clone https://github.com/USERNAME/cdm-video-generator.git
cd cdm-video-generator

pip3 install requests pyttsx3 moviepy python-dotenv anthropic
```

---

## Étape 3: Configuration (.env)

**Crée un fichier `.env` à la racine du projet:**

```
FOOTBALL_API_KEY=votre_clé_football_ici
ANTHROPIC_API_KEY=sk-ant-votre_clé_ici
```

Exemple complet:
```
FOOTBALL_API_KEY=9b3d8e2f1a4c7b9e
ANTHROPIC_API_KEY=sk-ant-abc123xyz789
```

⚠️ **NE PARTAGE JAMAIS ce fichier sur GitHub!**

---

## Étape 4: Lancer le script

### Test rapide (génère 1 vidéo):

```bash
python cdm-video-generator.py
```

**Première run: 2-3 min** (télécharge les dépendances)
**Runs suivantes: 30-60 secondes par vidéo**

Les vidéos apparaissent dans le dossier `generated_videos/`

---

## Étape 5: Automatisation (24/7)

### Option A - Local (Windows, Mac, Linux)

**Windows - Task Scheduler:**
1. Ouvre "Task Scheduler"
2. "Create Basic Task" → `CdM Video Daily`
3. Trigger: Daily à 10h du matin
4. Action: 
   ```
   Program: C:\Python311\python.exe
   Arguments: C:\Users\VotreNom\Desktop\cdm-video-generator\cdm-video-generator.py
   ```

**Mac/Linux - Crontab:**
```bash
crontab -e
# Ajoute cette ligne (lancer à 10h chaque jour):
0 10 * * * cd /chemin/vers/dossier && python3 cdm-video-generator.py
```

### Option B - Cloud gratuit (24/7 sans PC)

**Replit (gratuit, facile):**
1. Va sur https://replit.com
2. Crée un compte GitHub
3. Fork le repo
4. Clique "Import from GitHub"
5. `.env` → ajoute tes clés
6. Terminal: `python cdm-video-generator.py`
7. Replit peut tourner 24/7 gratuit

**Railway (gratuit, 500h/mois):**
1. https://railway.app
2. "New Project" → "Deploy from GitHub"
3. Ajoute les env vars (clés API)
4. Active les scheduled jobs (24h)

---

## ✅ Checklist avant de lancer

- [ ] Clé API Football récupérée
- [ ] Clé Anthropic Claude active
- [ ] Fichier `.env` créé avec les clés
- [ ] Python 3.10+ installé
- [ ] Dépendances installées (`pip install ...`)
- [ ] Le script s'exécute sans erreur

---

## 🔧 Troubleshooting

### "FOOTBALL_API_KEY not found"
→ Vérifies que `.env` existe et contient la bonne clé

### "ModuleNotFoundError: No module named 'moviepy'"
```bash
pip install moviepy --upgrade
# Ou sur Mac:
pip3 install moviepy --upgrade
```

### "Aucun match trouvé"
→ Normal si pas de match prévu. Le script cherche le prochain match auto.

### La voix est en anglais
→ Édite la ligne dans le script: `lang="ar"` pour arabe, `lang="fr"` pour français

### Vidéo lente à générer
→ Normal (FFmpeg est CPU-intensive). Première vidéo = 2-3 min. Les suivantes = 40-60 sec.

---

## 📤 Poster sur TikTok/Reels

**Les vidéos sont prêtes à poster directement!**

1. Ouvre le fichier `.mp4` dans `generated_videos/`
2. Copie-colle sur TikTok/Instagram
3. Ajoute les hashtags:
   ```
   #CoupeDuMonde2026 #FIFA2026 #Football 
   #Stats #Foot #Maroc #WorldCup #TikTok
   ```

---

## 💰 Coûts réels/mois

| Service | Coût |
|---|---|
| API Football | 0€ (100 req/jour gratuit) |
| Claude API | ~3€ (30 vidéos/jour × 0.10€) |
| Serveur Replit | 0€ |
| **TOTAL** | **~3€/mois** |

Si tu genères 1 vidéo/jour: **0.30€/mois**

---

## 🎯 Prochaines étapes

1. ✅ Laisse tourner le script 1 semaine
2. ✅ Poste les vidéos sur TikTok/Reels manuellement (batch 1x/jour = 2 min)
3. ✅ Observe les stats (vue, engagement)
4. ✅ Une fois au-dessus de 5k followers → active monetization TikTok
5. ✅ Ajoute sponsoring/bio links

---

## 📞 Besoin d'aide?

Erreurs courantes: relance le script avec `--debug`:
```bash
python cdm-video-generator.py --debug
```

Ou teste juste une partie (ex: vérifie la clé API):
```bash
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print(os.getenv('FOOTBALL_API_KEY'))"
```
