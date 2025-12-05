from flask import Flask, render_template, url_for


app = Flask(__name__)


@app.get("/")

def index():

    return render_template("index.html", titulo="Página inicial")


@app.get("/pagina-2")

def pagina2():

    return render_template("pagina2.html", titulo="Página 2")


@app.get("/pagina-3")

def pagina3():

    return render_template("pagina3.html", titulo="Página 3")


if __name__ == "__main__":

    app.run(debug=True)