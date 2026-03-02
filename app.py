from flask import Flask, render_template, request, session, redirect, url_for, jsonify
import hashlib
import time
import random
import string

app = Flask(__name__)
app.secret_key = "super_secret_key_ctf_2024"

# ============================================
# FLAGS - Les flags que le joueur doit trouver
# ============================================
FLAGS = {
    "login": "CTF{Tu_as_trouve_le_flag_login}",
    "hidden": "CTF{Flag_cache_dans_le_code_source}",
    "api": "CTF{API_endpoint_secret_trouve}",
    "cookie": "CTF{Cookie_manipulation_reussie}",
    "admin": "CTF{Acces_admin_panel_obtenu}"
}

# ============================================
# Base de données simulée des utilisateurs
# ============================================
USERS = {
    "admin": {
        "password": "letmein",
        "role": "admin",
        "email": "admin@ctf-challenge.local"
    },
    "guest": {
        "password": "guest123",
        "role": "user",
        "email": "guest@ctf-challenge.local"
    },
    "hacker": {
        "password": "1337h4x0r",
        "role": "user",
        "email": "hacker@ctf-challenge.local"
    }
}

# Compteur de tentatives de connexion
login_attempts = {}

# ============================================
# FONCTIONS UTILITAIRES
# ============================================
def hash_password(password):
    """Hash un mot de passe avec MD5 (volontairement faible pour le CTF)"""
    return hashlib.md5(password.encode()).hexdigest()

def generate_session_token():
    """Génère un token de session aléatoire"""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=32))

def log_attempt(ip, username, success):
    """Log les tentatives de connexion"""
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    status = "SUCCESS" if success else "FAILED"
    print(f"[{timestamp}] Login {status} - IP: {ip} - User: {username}")

# ============================================
# ROUTES PRINCIPALES
# ============================================

@app.route("/", methods=["GET", "POST"])
def index():
    """Page principale avec formulaire de login"""
    message = ""
    message_type = ""
    
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        client_ip = request.remote_addr
        
        # Vérification des identifiants
        if username in USERS and USERS[username]["password"] == password:
            session["logged_in"] = True
            session["username"] = username
            session["role"] = USERS[username]["role"]
            session["login_time"] = time.strftime("%Y-%m-%d %H:%M:%S")
            
            log_attempt(client_ip, username, True)
            
            if USERS[username]["role"] == "admin":
                message = f"Bravo ! Connexion admin réussie ! Voici le flag : {FLAGS['login']}"
                message_type = "success"
            else:
                message = f"Connexion réussie en tant que {username}. Mais tu n'es pas admin..."
                message_type = "warning"
        else:
            log_attempt(client_ip, username, False)
            message = "Mauvais identifiants... essaie encore !"
            message_type = "error"
    
    return render_template("index.html", 
                         message=message, 
                         message_type=message_type,
                         logged_in=session.get("logged_in", False),
                         username=session.get("username", ""))

@app.route("/logout")
def logout():
    """Déconnexion de l'utilisateur"""
    session.clear()
    return redirect(url_for("index"))

@app.route("/dashboard")
def dashboard():
    """Tableau de bord utilisateur"""
    if not session.get("logged_in"):
        return redirect(url_for("index"))
    
    return render_template("dashboard.html",
                         username=session.get("username"),
                         role=session.get("role"),
                         login_time=session.get("login_time"))

# ============================================
# ROUTES CACHÉES / SECRÈTES (pour le CTF)
# ============================================

@app.route("/robots.txt")
def robots():
    """Fichier robots.txt avec indices"""
    content = """# Robots.txt - CTF Challenge
User-agent: *
Disallow: /admin-panel
Disallow: /api/secret
Disallow: /backup/
# Note: Le mot de passe admin pourrait être simple... genre "letmein" ?
"""
    return content, 200, {"Content-Type": "text/plain"}

@app.route("/admin-panel")
def admin_panel():
    """Panel admin caché"""
    if session.get("role") == "admin":
        return render_template("admin.html", flag=FLAGS["admin"])
    else:
        return render_template("forbidden.html"), 403

@app.route("/api/secret")
def api_secret():
    """Endpoint API secret"""
    return jsonify({
        "status": "success",
        "message": "Tu as trouvé l'endpoint secret !",
        "flag": FLAGS["api"],
        "hint": "Essaie aussi /api/users et /api/debug"
    })

@app.route("/api/users")
def api_users():
    """Liste des utilisateurs (vulnérabilité volontaire)"""
    users_info = []
    for username, data in USERS.items():
        users_info.append({
            "username": username,
            "email": data["email"],
            "role": data["role"],
            "password_hint": data["password"][:3] + "***"
        })
    return jsonify({"users": users_info})

@app.route("/api/debug")
def api_debug():
    """Endpoint de debug (vulnérabilité volontaire)"""
    return jsonify({
        "app_name": "CTF Web Challenge",
        "version": "1.0.0",
        "debug_mode": True,
        "secret_key_hint": app.secret_key[:10] + "...",
        "flags_count": len(FLAGS),
        "hint": "Il y a 5 flags à trouver dans ce challenge"
    })

@app.route("/backup/config.txt")
def backup_config():
    """Fichier de backup exposé"""
    content = f"""# Configuration Backup - CONFIDENTIEL
# Date: 2024-01-15
# Admin credentials: admin / letmein

DATABASE_URL=sqlite:///ctf.db
SECRET_KEY={app.secret_key}
DEBUG=True

# Flag caché dans le backup:
# {FLAGS['hidden']}
"""
    return content, 200, {"Content-Type": "text/plain"}

# ============================================
# ROUTE POUR MANIPULATION DE COOKIES
# ============================================

@app.route("/cookie-challenge")
def cookie_challenge():
    """Challenge basé sur les cookies"""
    user_role = request.cookies.get("user_role", "guest")
    
    if user_role == "superadmin":
        return render_template("cookie_success.html", flag=FLAGS["cookie"])
    else:
        response = render_template("cookie_challenge.html", current_role=user_role)
        resp = app.make_response(response)
        if not request.cookies.get("user_role"):
            resp.set_cookie("user_role", "guest")
        return resp

# ============================================
# PAGE SOURCE AVEC FLAG CACHÉ
# ============================================

@app.route("/source")
def source_page():
    """Page avec flag caché dans le code source HTML"""
    return render_template("source.html", hidden_flag=FLAGS["hidden"])

# ============================================
# GESTION DES ERREURS
# ============================================

@app.errorhandler(404)
def page_not_found(e):
    """Page d'erreur 404 personnalisée"""
    return render_template("404.html"), 404

@app.errorhandler(403)
def forbidden(e):
    """Page d'erreur 403 personnalisée"""
    return render_template("forbidden.html"), 403

# ============================================
# LANCEMENT DE L'APPLICATION
# ============================================

if __name__ == "__main__":
    print("=" * 50)
    print("CTF Web Challenge - Serveur démarré")
    print("=" * 50)
    print(f"Nombre de flags à trouver: {len(FLAGS)}")
    print("URLs importantes:")
    print("  - http://127.0.0.1:5000/")
    print("  - http://127.0.0.1:5000/robots.txt")
    print("=" * 50)
    app.run(debug=True, host="0.0.0.0", port=5000)
