from flask import Flask, render_template, request, redirect, flash

import model

app = Flask(__name__)

@app.route("/")
def get_home():
    return render_template("home.html", nome_pag="Home")

@app.route("/33")
def get_33():
    return render_template("33.html", nome_pag="Clair Obscur Soundtrack")

@app.route("/hades")
def get_hades():
    return render_template("hades.html", nome_pag="Hades Soundtrack")

@app.route("/playlists")
def get_playlists():
    return render_template("playlists.html", nome_pag="Playlists")

@app.route("/faixas")
def get_faixas():
    listagem_musicas2 = model.listar_musicas2()
    return render_template("faixas.html", nome_pag="Faixas", info=listagem_musicas2) 

@app.route("/artistas")
def get_artistas():
    return render_template("artistas.html", nome_pag="Artistas")


@app.get("/adicionar_musica")
def get_musica():
    listagem_musicas = model.listar_musicas()
    return render_template("/adicionar_musica.html", nome_pag="Adicionar Música", info=listagem_musicas)

@app.post("/adicionar_musica")
def post_musica():
    musica = request.form["musica"]
    artista = request.form["artista"]
    tablatura = request.form["tablatura"]
    letra = request.form["letra"]
    model.adicionar_musica(musica, artista, tablatura, letra)

    return redirect("/adicionar_musica") 