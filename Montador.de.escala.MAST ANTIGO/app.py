from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)

ARQUIVO = "escalas.json"

if not os.path.exists(ARQUIVO):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump([], f)

def carregar_escalas():

    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:

            conteudo = f.read().strip()

            if not conteudo:
                return []

            return json.loads(conteudo)

    except:
        return []

def salvar_escalas(escalas):

    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(escalas, f, indent=4, ensure_ascii=False)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/solene")
def solene():
    return render_template("solene.html")

@app.route("/nao-solene")
def nao_solene():
    return render_template("nao_solene.html")

@app.route("/salvar", methods=["POST"])
def salvar():

    escalas = carregar_escalas()

    nova = {

        "tipo": request.form.get("tipo", ""),
        "data": request.form.get("data", ""),
        "solenidade": request.form.get("solenidade", ""),

        "cerimoniario1": request.form.get("cerimoniario1", ""),
        "cerimoniario2": request.form.get("cerimoniario2", ""),

        "turiferario": request.form.get("turiferario", ""),

        "navetario": request.form.get("navetario", ""),

        "ceroferario1": request.form.get("ceroferario1", ""),
        "ceroferario2": request.form.get("ceroferario2", ""),

        "comum1": request.form.get("comum1", ""),
        "comum2": request.form.get("comum2", ""),
        "comum3": request.form.get("comum3", ""),
        "comum4": request.form.get("comum4", "")
    }

    escalas.append(nova)

    salvar_escalas(escalas)

    return redirect("/relatorio")

@app.route("/apagar/<int:id>")
def apagar(id):

    escalas = carregar_escalas()

    if 0 <= id < len(escalas):
        escalas.pop(id)

    salvar_escalas(escalas)

    return redirect("/relatorio")

@app.route("/editar/<int:id>")
def editar(id):

    escalas = carregar_escalas()

    if 0 <= id < len(escalas):

        escala = escalas[id]

        return render_template(
            "editar.html",
            escala=escala,
            id=id
        )

    return redirect("/relatorio")

@app.route("/atualizar/<int:id>", methods=["POST"])
def atualizar(id):

    escalas = carregar_escalas()

    if 0 <= id < len(escalas):

        escalas[id] = {

            "tipo": request.form.get("tipo", ""),
            "data": request.form.get("data", ""),
            "solenidade": request.form.get("solenidade", ""),

            "cerimoniario1": request.form.get("cerimoniario1", ""),
            "cerimoniario2": request.form.get("cerimoniario2", ""),

            "turiferario": request.form.get("turiferario", ""),

            "navetario": request.form.get("navetario", ""),

            "ceroferario1": request.form.get("ceroferario1", ""),
            "ceroferario2": request.form.get("ceroferario2", ""),

            "comum1": request.form.get("comum1", ""),
            "comum2": request.form.get("comum2", ""),
            "comum3": request.form.get("comum3", ""),
            "comum4": request.form.get("comum4", "")
        }

        salvar_escalas(escalas)

    return redirect("/relatorio")

@app.route("/relatorio")
def relatorio():

    escalas = carregar_escalas()

    estatisticas = {}

    for escala in escalas:

        for chave, valor in escala.items():

            if chave not in ["tipo", "data", "solenidade"] and valor:

                if valor not in estatisticas:
                    estatisticas[valor] = {
                        "total": 0,
                        "funcoes": {}
                    }

                estatisticas[valor]["total"] += 1

                nome_funcao = chave.replace("1", "").replace("2", "")

                if nome_funcao not in estatisticas[valor]["funcoes"]:
                    estatisticas[valor]["funcoes"][nome_funcao] = 0

                estatisticas[valor]["funcoes"][nome_funcao] += 1

    return render_template(
        "relatorio.html",
        escalas=enumerate(escalas),
        estatisticas=estatisticas
    )

if __name__ == "__main__":
    app.run(debug=True)