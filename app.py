from flask import Flask, render_template, redirect, request, flash
import requests

ENDPOINT_API = "https://api.thedogapi.com/v1/images/search"

app = Flask(__name__)
app.secret_key = "minha_chave_secreta_cachorro"

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/dog', methods=['GET','POST'])
def dog():
    if request.method == 'GET':
        return redirect('/')
    
    nome = request.form.get('nome')

    if not nome:
        flash("ERRO! Você precisa digitar um nome")
        return redirect('/')
    
    resposta = requests.get(ENDPOINT_API)

    if resposta.status_code == 200:
        dados = resposta.json()
        url_imagem = dados[0]['url']
    else:
        flash("ERRO! Os cachorros estão brincando, volte mais tarde!")
        return redirect('/')
    
    return render_template('index.html', nome=nome, url_imagem=url_imagem)

if __name__ == '__main__':
    app.run(debug=True)