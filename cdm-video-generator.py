#!/usr/bin/env python3
"""
Pipeline automatique TikTok/Reels — Coupe du Monde 2026
Génère des vidéos stats sans montage manuel

Installation:
pip install requests pyttsx3 moviepy python-dotenv anthropic

Configuration:
1. Créer un fichier .env avec:
   FOOTBALL_API_KEY=votre_clé_api_football
   ANTHROPIC_API_KEY=votre_clé_claude

2. Récupérer clés gratuites:
   - api-football.com (100 req/jour gratuit)
   - api.anthropic.com (créer compte, avoir du crédit)
"""

import os
import requests
import json
from datetime import datetime, timedelta
from pathlib import Path
import pyttsx3
from moviepy.editor import *
import textwrap
from dotenv import load_dotenv
import google.generativeai as genai

# Load env vars
load_dotenv()

FOOTBALL_API_KEY = os.getenv("FOOTBALL_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Directories
OUTPUT_DIR = Path("generated_videos")
OUTPUT_DIR.mkdir(exist_ok=True)

# ============================================================================
# 1. RÉCUPÉRER LES DONNÉES DU MATCH
# ============================================================================

def get_todays_matches():
    """Récupère les matchs d'aujourd'hui de la Coupe du Monde 2026"""
    url = "https://v3.football.api-sports.io/fixtures"
    
    params = {
        "league": 1,  # World Cup
        "season": 2026,
        "date": datetime.now().strftime("%Y-%m-%d"),  # Aujourd'hui
    }
    
    headers = {"x-apisports-key": FOOTBALL_API_KEY}
    
    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data["results"] > 0:
            return data["response"]
        else:
            # Si pas de match aujourd'hui, cherche le prochain match
            return get_next_match()
    except Exception as e:
        print(f"❌ Erreur API foot: {e}")
        return None

def get_next_match():
    """Récupère le prochain match"""
    url = "https://v3.football.api-sports.io/fixtures"
    
    tomorrow = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
    
    params = {
        "league": 1,
        "season": 2026,
        "from": tomorrow,
        "to": (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d"),
    }
    
    headers = {"x-apisports-key": FOOTBALL_API_KEY}
    
    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        data = response.json()
        return data["response"][:1] if data["results"] > 0 else None
    except Exception as e:
        print(f"❌ Erreur API: {e}")
        return None

# ============================================================================
# 2. GÉNÉRER LE SCRIPT AVEC CLAUDE
# ============================================================================

def generate_script_with_gemini(match_data):
    """Génère un script vidéo 30-60 sec avec Google Gemini API (GRATUIT)"""
    
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    match_info = f"""
    Équipe 1: {match_data['teams']['home']['name']}
    Équipe 2: {match_data['teams']['away']['name']}
    Date: {match_data['fixture']['date']}
    Stade: {match_data['fixture']['venue']['name']}
    """
    
    prompt = f"""Tu es un créateur de contenu foot pour TikTok/Reels. 
Génère un SCRIPT VIDÉO (30-60 secondes) sur ce match. 

Format strict (à respecter absolument):
- Langage dynamique, excitant
- Faits choquants, statistiques
- Arabe ou Français (choisis la langue du pays)
- Durée: 30-45 secondes (lisible à voix normale)
- Structure: Intro hook → stats → conclusion

Match:
{match_info}

SCRIPT (texte seul, à lire à haute voix):
"""
    
    try:
        response = model.generate_content(prompt)
        script = response.text.strip()
        return script
    except Exception as e:
        print(f"❌ Erreur Gemini: {e}")
        return None

# ============================================================================
# 3. GÉNÉRER LA VOIX IA
# ============================================================================

def generate_voiceover(script, output_audio="voiceover.mp3", lang="fr"):
    """Génère la voix IA avec pyttsx3 (gratuit, offline)"""
    
    try:
        engine = pyttsx3.init()
        
        # Paramètres voix
        engine.setProperty('rate', 150)  # Vitesse (150-200 bon pour TikTok)
        engine.setProperty('volume', 1.0)
        
        # Langue (fr = français, ar = arabe si supporté)
        voices = engine.getProperty('voices')
        if lang == "ar":
            # Si arabe dispo, sinon fallback français
            for voice in voices:
                if 'arabic' in voice.name.lower():
                    engine.setProperty('voice', voice.id)
                    break
        
        audio_path = OUTPUT_DIR / output_audio
        engine.save_to_file(script, str(audio_path))
        engine.runAndWait()
        
        print(f"✅ Voix générée: {audio_path}")
        return audio_path
    except Exception as e:
        print(f"❌ Erreur TTS: {e}")
        return None

# ============================================================================
# 4. GÉNÉRER LA VIDÉO
# ============================================================================

def create_video_with_text(script, audio_path, output_video="output.mp4"):
    """Crée une vidéo avec texte animé + audio"""
    
    try:
        # Charger l'audio
        audio = AudioFileClip(str(audio_path))
        duration = audio.duration
        
        # Créer fond (dégradé bleu/noir foot)
        bg = ColorClip(size=(1080, 1920), color=(15, 23, 42))  # Bleu foncé
        
        # Diviser le texte en chunks (2-3 lignes max)
        lines = textwrap.wrap(script, width=25)
        
        # Créer les text clips animés
        clips = [bg.set_duration(duration)]
        
        # Texte principal (animé)
        text_clip = TextClip(
            script,
            fontsize=60,
            color='white',
            font='Arial',
            method='caption',
            size=(1000, 1400),
            align='center',
            stroke_color='black',
            stroke_width=2
        ).set_duration(duration).set_position(('center', 'center'))
        
        # Animation fade in/out
        text_clip = text_clip.fadeIn(0.3).fadeOut(0.3)
        clips.append(text_clip)
        
        # Logo/watermark texte (petit, en bas)
        watermark = TextClip(
            "@cdm2026",
            fontsize=30,
            color='white',
            font='Arial'
        ).set_duration(duration).set_position(('center', 'bottom'), relative=True).fadeIn(0.5)
        clips.append(watermark)
        
        # Composer la vidéo
        video = CompositeVideoClip(clips)
        video = video.set_audio(audio)
        
        # Format TikTok/Reels (9:16)
        final_video = video.resize(height=1920, width=1080)
        
        output_path = OUTPUT_DIR / output_video
        final_video.write_videofile(
            str(output_path),
            fps=30,
            codec='libx264',
            audio_codec='aac',
            verbose=False,
            logger=None
        )
        
        print(f"✅ Vidéo générée: {output_path}")
        return output_path
    except Exception as e:
        print(f"❌ Erreur vidéo: {e}")
        return None

# ============================================================================
# 5. WORKFLOW PRINCIPAL
# ============================================================================

def generate_video_for_match(match_data=None):
    """Pipeline complet: match → script → voix → vidéo"""
    
    print("\n" + "="*60)
    print("🎬 DÉMARRAGE PIPELINE GÉNÉRATION VIDÉO")
    print("="*60)
    
    # 1. Récupérer match
    if match_data is None:
        print("📡 Récupération des matchs...")
        matches = get_todays_matches()
        if not matches or len(matches) == 0:
            print("❌ Aucun match trouvé")
            return
        match_data = matches[0]
    
    print(f"⚽ Match: {match_data['teams']['home']['name']} vs {match_data['teams']['away']['name']}")
    
    # 2. Générer script
    print("✍️  Génération du script avec Gemini...")
    script = generate_script_with_gemini(match_data)
    if not script:
        return
    print(f"Script généré ({len(script)} caractères)")
    print(f"Aperçu: {script[:100]}...")
    
    # 3. Générer voix
    print("🎤 Génération de la voix...")
    audio_file = generate_voiceover(script, output_audio="voiceover.mp3", lang="fr")
    if not audio_file:
        return
    
    # 4. Créer vidéo
    print("🎥 Création de la vidéo (peut prendre 1-2 min)...")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    video_file = create_video_with_text(
        script,
        audio_file,
        output_video=f"match_{timestamp}.mp4"
    )
    
    if video_file:
        print(f"\n✅ SUCCÈS! Vidéo prête: {video_file}")
        print(f"Taille: {video_file.stat().st_size / (1024*1024):.1f} MB")
        print(f"\n📤 À faire maintenant:")
        print(f"   1. Ouvrir le fichier: {video_file}")
        print(f"   2. Copier sur TikTok/Instagram avec les hashtags:")
        print(f"      #CoupeDuMonde2026 #FIFA2026 #Football #Foot")
    else:
        print("❌ Erreur création vidéo")

# ============================================================================
# LANCER
# ============================================================================

if __name__ == "__main__":
    print("\n🚀 CdM 2026 Video Generator (100% GRATUIT)")
    print("Utilise Google Gemini API (gratuit, sans CB)!\n")
    
    # Vérifier clés
    if not FOOTBALL_API_KEY or not GEMINI_API_KEY:
        print("❌ ERREUR: Clés API manquantes dans .env")
        print("\nCrée un fichier .env avec:")
        print("  FOOTBALL_API_KEY=ta_clé_ici")
        print("  GEMINI_API_KEY=ta_clé_ici")
        exit(1)
    
    # Générer vidéo
    generate_video_for_match()
    
    print("\n💡 ASTUCE: Pour automatiser quotidiennement:")
    print("   - Linux/Mac: ajoute au crontab (crontab -e)")
    print("     0 10 * * * cd /chemin/vers/script && python cdm-video-generator.py")
    print("   - Windows: utilise Task Scheduler")
    print("   - Cloud: GitHub Actions (voir README)")
