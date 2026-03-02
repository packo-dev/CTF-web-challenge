# CTF Web Challenge - Login & More

## Description
Un challenge CTF web complet avec **5 flags** à trouver. Parfait pour apprendre les bases de la sécurité web.

## Objectif
Trouver les 5 flags cachés dans l'application web.

## Installation

### Prérequis
- Python 3.8+
- pip

### Installation
```bash
# Cloner ou télécharger le projet
cd ctf_web_challenge

# Installer les dépendances
pip install -r requirements.txt

# Lancer le serveur
python app.py
```

### Accès
Ouvrir `http://127.0.0.1:5000` dans le navigateur.

## Structure du projet
```
ctf_web_challenge/
├── app.py                      # Application Flask principale
├── requirements.txt            # Dépendances Python
├── README.md                   # Ce fichier
├── templates/
│   ├── index.html              # Page d'accueil avec login
│   ├── dashboard.html          # Tableau de bord utilisateur
│   ├── admin.html              # Panel administrateur
│   ├── source.html             # Page avec code source
│   ├── cookie_challenge.html   # Challenge des cookies
│   ├── cookie_success.html     # Succès du challenge cookie
│   ├── forbidden.html          # Page 403
│   └── 404.html                # Page 404
└── static/
    └── style.css               # Styles CSS
```

## Flags à trouver

| # | Nom | Difficulté | Indice |
|---|-----|------------|--------|
| 1 | Login | ⭐ | Trouve les bons identifiants |
| 2 | Hidden | ⭐ | Regarde le code source |
| 3 | API | ⭐⭐ | Explore les endpoints |
| 4 | Cookie | ⭐⭐ | Manipule les cookies |
| 5 | Admin | ⭐⭐ | Accède au panel admin |

## Indices généraux

1. **robots.txt** - Les robots cachent des secrets
2. **Code source** - Ctrl+U ou F12 pour voir le HTML
3. **Cookies** - F12 → Application → Cookies
4. **API** - Essaie `/api/` suivi de différents endpoints
5. **Backup** - Les fichiers de sauvegarde sont parfois exposés

## Techniques à apprendre

- Reconnaissance web (robots.txt, fichiers exposés)
- Inspection du code source HTML
- Manipulation de cookies
- Exploration d'API REST
- Authentification et autorisation

## Solutions (SPOILERS!)

<details>
<summary>Cliquez pour voir les solutions</summary>

### Flag 1 - Login
- URL: `/`
- Identifiants: `admin` / `letmein`
- Flag: `CTF{Tu_as_trouve_le_flag_login}`

### Flag 2 - Hidden
- URL: `/source` puis Ctrl+U
- Chercher dans les commentaires HTML
- Flag: `CTF{Flag_cache_dans_le_code_source}`

### Flag 3 - API
- URL: `/api/secret`
- Flag: `CTF{API_endpoint_secret_trouve}`

### Flag 4 - Cookie
- URL: `/cookie-challenge`
- Modifier le cookie `user_role` en `superadmin`
- Flag: `CTF{Cookie_manipulation_reussie}`

### Flag 5 - Admin
- Se connecter en tant qu'admin
- Aller sur `/admin-panel`
- Flag: `CTF{Acces_admin_panel_obtenu}`

### Bonus - Backup
- URL: `/backup/config.txt`
- Contient aussi le Flag #2

</details>

## Personnalisation

Tu peux modifier les flags dans `app.py` :

```python
FLAGS = {
    "login": "CTF{Ton_flag_personnalise}",
    "hidden": "CTF{Un_autre_flag}",
    # ...
}
```

## Licence
Projet éducatif - Libre d'utilisation pour l'apprentissage.

---
Créé pour apprendre la sécurité web de manière ludique !
