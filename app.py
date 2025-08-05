from flask import Flask, render_template, request, redirect, url_for, abort
from datetime import datetime
import os

app = Flask(__name__)
capturas = []          # Se mantiene SOLO en memoria
DEBUG_MODE = os.getenv("DEBUG_MODE", "false").lower() == "true"

@app.route("/")
def index():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    user = request.form.get("username")
    pwd  = request.form.get("password")
    capturas.append({"user": user, "pwd": pwd, "ts": datetime.now()})
    return redirect(url_for("gracias"))

@app.route("/gracias")
def gracias():
    return render_template("gracias.html")

@app.route("/mostrar")            # Ruta que usarás en clase
def mostrar():
    return {"capturas": capturas} # Devuelve JSON para proyectar

@app.route("/borrar", methods=["POST"])
def borrar():
    capturas.clear()
    return "Datos eliminados ✔️"

from flask import abort, render_template

@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

if __name__ == "__main__":
    # Render expone la variable PORT (por defecto 10000)
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port, debug=DEBUG_MODE)