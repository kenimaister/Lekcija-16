
# render_template se uporablja za prikaz datotek v mapi templates
from flask import Flask, render_template

# kreiranje novega Flash objekta
app = Flask(__name__)

# controller - HANDLER
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/galerija")
def galerija():
    return render_template("galerija.html")

@app.route("/kontakt")
def kontakt():
    return render_template("kontakt.html")

@app.route("/o_nas")
def uvodna_stran():
    return render_template("o_nas.html")


if __name__ == "__main__":
    app.run(use_reloader=True)

