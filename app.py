from flask import Flask, render_template, request, redirect, flash
import requests 

app = Flask(__name__)
app.secret_key = "s3cr3t_k3y"  

PAISES = {
    "America do Sul": ["Brasil", "Argentina", "Chile", "Paraguai", "Uruguai", "Colômbia", "Peru", "Venezuela"],
    "Europa": ["França", "Itália", "Espanha", "Alemanha", "Reino Unido", "Portugal", "Grécia", "Holanda", "Belgica"],
    "Ásia": ["Japão", "China", "Índia", "Tailândia", "Indonésia", "Malásia", "Singapura", "Coreia do Sul", "Nepal"],
    "América do Norte": ["Estados Unidos", "Canadá", "México"],
    "África": ["África do Sul", "Egito", "Marrocos", "Quênia", "Tanzânia", "Tunísia", "Gana", "Namíbia"],
    "Oceania": ["Austrália", "Nova Zelândia", "Fiji", "Samoa", "Vanuatu"]
}

def consulta_cep(translation):
    try:
        endpoint = f"https://restcountries.com/v3.1/translation/{translation}"
        resposta = requests.get(endpoint)
        if resposta.status_code == 200:
            return resposta.json() 
        return None
    except:
        return None
    
@app.route("/", methods=["GET", "POST"]) 
def index():
    if request.method == "GET":
        return render_template("index.html")
    
    pais_input = request.form.get("pais")

    if not pais_input:
        flash("Por favor, insira o nome de um país.")
        return redirect("/")
    
    try:
        dados_pais = consulta_cep(pais_input)
        if not dados_pais:
            flash("País não encontrado. Por favor, tente novamente.")
            return redirect("/")
        
        pais_info = dados_pais[0]
        bandeira = pais_info.get("flags", {}).get("png")
        nome = pais_info.get("name", {}).get("common", "N/A")
        capital = pais_info.get("capital", ["N/A"])[0]
        regiao = pais_info.get("region", "N/A")
        moedas = pais_info.get("currencies", {})
        moeda = list(moedas.values())[0].get("name", "N/A") if moedas else "N/A"
        idiomas = pais_info.get("languages", {})
        idioma = list(idiomas.values())[0] if idiomas else "N/A"
        populacao = pais_info.get("population", "N/A")
        
        resultado = {
            "pais": nome,
            "bandeira": bandeira,
            "capital": capital,
            "regiao": regiao,
            "moeda": moeda,
            "idioma": idioma,
            "populacao": populacao
        }

        return render_template("index.html", resultado=resultado)
    except Exception as e:
        flash("Ocorreu um erro ao processar sua solicitação. Por favor, tente novamente.")
        return redirect("/")

@app.template_filter('format_number')
def format_number(value):
    try:
        return f"{int(value):,}".replace(",", ".")
    except:
        return value   

if __name__ == "__main__":
    app.run(debug=True)