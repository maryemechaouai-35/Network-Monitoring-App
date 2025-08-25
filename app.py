from flask import Flask, render_template, request
import subprocess

app = Flask(__name__)

def ping_host(host):
    try:
        # Exécuter une commande ping (1 requête seulement)
        result = subprocess.run(
            ["ping", "-n", "1", host],  # -n 1 = 1 ping (Windows)
            stdout=subprocess.PIPE,     # Capture la sortie standard
            stderr=subprocess.PIPE,     # Capture les erreurs
            text=True                   # Pour avoir des strings au lieu de bytes
        )
        
        # returncode = 0 si le ping a réussi
        if result.returncode == 0:
            return f"Host {host} is reachable ", True
        else:
            return f"Host {host} is NOT reachable ", False
    
    except Exception as e:
        return f"⚠️ Error pinging {host}: {e}", False

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ping", methods=["POST"])
def ping():
    host = request.form.get("host")
    result, status = ping_host(host)   # <-- on récupère 2 valeurs
    return render_template("index.html", result=result, status=status)

if __name__ == "__main__":
    app.run(debug=True)
