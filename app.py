from flask import Flask, render_template, request
import subprocess

app = Flask(__name__)

# Historique des derniers pings (max 5)
ping_history = []

def ping_host(host):
    try:
        result = subprocess.run(
            ["ping", "-n", "1", host],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        if result.returncode == 0:
            return f"Host {host} is reachable ", True
        else:
            return f"Host {host} is NOT reachable ", False
    except Exception as e:
        return f"⚠️ Error pinging {host}: {e}", False

@app.route("/")
def home():
    return render_template("index.html", history=ping_history)

@app.route("/ping", methods=["POST"])
def ping():
    host = request.form.get("host")
    result, status = ping_host(host)

    # Ajouter au début de l’historique
    ping_history.insert(0, {"host": host, "result": result, "status": status})

    # Limiter à 5 derniers pings
    if len(ping_history) > 5:
        ping_history.pop()

    return render_template("index.html", result=result, status=status, history=ping_history)

if __name__ == "__main__":
    app.run(debug=True)
