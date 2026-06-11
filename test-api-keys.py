#!/usr/bin/env python3
"""
Test rapide des clés API avant de lancer le pipeline
Exécute: python test-api-keys.py
"""

import os
from dotenv import load_dotenv
import requests
import google.generativeai as genai

load_dotenv()

FOOTBALL_API_KEY = os.getenv("FOOTBALL_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

print("\n" + "="*60)
print("🧪 TEST DES CLÉS API (100% GRATUIT)")
print("="*60)

# Test 1: Vérifier que .env existe
print("\n1️⃣  Vérification du fichier .env...")
if FOOTBALL_API_KEY and GEMINI_API_KEY:
    print("   ✅ .env trouvé avec clés présentes")
else:
    print("   ❌ ERREUR: .env manquant ou clés vides")
    print("   → Crée un fichier '.env' avec tes clés")
    exit(1)

# Test 2: Tester API Football
print("\n2️⃣  Test API Football...")
url = "https://v3.football.api-sports.io/fixtures"
params = {
    "league": 1,  # World Cup
    "season": 2026,
}
headers = {"x-apisports-key": FOOTBALL_API_KEY}

try:
    response = requests.get(url, params=params, headers=headers, timeout=10)
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ API Football OK")
        print(f"      → {data['results']} matchs trouvés")
        if data['results'] > 0:
            match = data['response'][0]
            print(f"      → Prochain match: {match['teams']['home']['name']} vs {match['teams']['away']['name']}")
    else:
        print(f"   ❌ Erreur: code {response.status_code}")
        print(f"      Message: {response.text}")
except Exception as e:
    print(f"   ❌ Erreur: {e}")
    print(f"      Vérifies que ta clé API Football est correcte")

# Test 3: Tester Google Gemini API
print("\n3️⃣  Test Google Gemini API...")
try:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content("Dis 'bonjour' en une phrase courte.")
    if response.text:
        print(f"   ✅ Google Gemini API OK")
        print(f"      Réponse: {response.text[:50]}...")
except Exception as e:
    print(f"   ❌ Erreur: {e}")
    print(f"      Vérifies ta clé Gemini API")

print("\n" + "="*60)
print("✅ SI TOUT EST VERT: tu peux lancer le pipeline!")
print("   python cdm-video-generator.py")
print("="*60 + "\n")
