import os
import requests
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

app = Flask(__name__, static_folder='static')
CORS(app)

AIRTABLE_API_KEY = os.environ.get('AIRTABLE_API_KEY')
AIRTABLE_BASE_ID = os.environ.get('AIRTABLE_BASE_ID')
AIRTABLE_TABLE_NAME = os.environ.get('AIRTABLE_TABLE_NAME', 'Produtos')

CATEGORIAS_PERMITIDAS = ['Fruta', 'Legume', 'Verdura']

def get_airtable_url():
    return f"https://api.airtable.com/v0/{AIRTABLE_BASE_ID}/{AIRTABLE_TABLE_NAME}"

def get_airtable_headers():
    return {
        "Authorization": f"Bearer {AIRTABLE_API_KEY}",
        "Content-Type": "application/json"
    }

def validar_produto_dados(dados):
    erros = []
    
    titulo = dados.get('titulo', '')
    if not titulo:
        erros.append("O título é obrigatório.")
    
    preco = dados.get('preco')
    try:
        preco_float = float(preco) if preco is not None else 0
        if preco_float <= 0:
            erros.append("O preço deve ser maior que zero.")
    except (ValueError, TypeError):
        erros.append("O preço deve ser um número válido maior que zero.")
    
    categoria = dados.get('categoria', '')
    if categoria not in CATEGORIAS_PERMITIDAS:
        erros.append(f"A categoria deve ser uma das seguintes: {', '.join(CATEGORIAS_PERMITIDAS)}.")
    
    return erros


@app.route('/')
def index():
    return send_from_directory('static', 'index.html')


@app.route('/validar-produto', methods=['POST'])
def validar_produto():
    dados = request.get_json()
    
    if not dados:
        return jsonify({
            "valido": False,
            "erros": ["Nenhum dado foi enviado."]
        }), 400
    
    erros = validar_produto_dados(dados)
    
    if erros:
        return jsonify({
            "valido": False,
            "erros": erros
        }), 400
    
    return jsonify({
        "valido": True,
        "mensagem": "Produto válido!"
    }), 200


@app.route('/produtos', methods=['GET'])
def listar_produtos():
    if not AIRTABLE_API_KEY or not AIRTABLE_BASE_ID:
        return jsonify({
            "erro": "Configuração do Airtable não encontrada. Configure AIRTABLE_API_KEY e AIRTABLE_BASE_ID."
        }), 500
    
    try:
        response = requests.get(
            get_airtable_url(),
            headers=get_airtable_headers()
        )
        
        if response.status_code == 200:
            data = response.json()
            produtos = []
            
            for record in data.get('records', []):
                fields = record.get('fields', {})
                produtos.append({
                    "id": record.get('id'),
                    "titulo": fields.get('titulo', ''),
                    "preco": fields.get('preco', 0),
                    "categoria": fields.get('categoria', ''),
                    "descricao": fields.get('descricao', '')
                })
            
            return jsonify(produtos), 200
        else:
            return jsonify({
                "erro": f"Erro ao buscar produtos no Airtable: {response.text}"
            }), response.status_code
            
    except requests.RequestException as e:
        return jsonify({
            "erro": f"Erro de conexão com o Airtable: {str(e)}"
        }), 500


@app.route('/produtos', methods=['POST'])
def criar_produto():
    if not AIRTABLE_API_KEY or not AIRTABLE_BASE_ID:
        return jsonify({
            "erro": "Configuração do Airtable não encontrada. Configure AIRTABLE_API_KEY e AIRTABLE_BASE_ID."
        }), 500
    
    dados = request.get_json()
    
    if not dados:
        return jsonify({
            "valido": False,
            "erros": ["Nenhum dado foi enviado."]
        }), 400
    
    erros = validar_produto_dados(dados)
    
    if erros:
        return jsonify({
            "valido": False,
            "erros": erros
        }), 400
    
    try:
        airtable_data = {
            "fields": {
                "titulo": dados.get('titulo'),
                "preco": float(dados.get('preco')),
                "categoria": dados.get('categoria'),
                "descricao": dados.get('descricao', '')
            }
        }
        
        response = requests.post(
            get_airtable_url(),
            headers=get_airtable_headers(),
            json=airtable_data
        )
        
        if response.status_code in [200, 201]:
            record = response.json()
            fields = record.get('fields', {})
            
            return jsonify({
                "sucesso": True,
                "mensagem": "Produto criado com sucesso!",
                "produto": {
                    "id": record.get('id'),
                    "titulo": fields.get('titulo', ''),
                    "preco": fields.get('preco', 0),
                    "categoria": fields.get('categoria', ''),
                    "descricao": fields.get('descricao', '')
                }
            }), 201
        else:
            return jsonify({
                "erro": f"Erro ao criar produto no Airtable: {response.text}"
            }), response.status_code
            
    except requests.RequestException as e:
        return jsonify({
            "erro": f"Erro de conexão com o Airtable: {str(e)}"
        }), 500


@app.route('/produtos/<produto_id>', methods=['PUT'])
def atualizar_produto(produto_id):
    if not AIRTABLE_API_KEY or not AIRTABLE_BASE_ID:
        return jsonify({
            "erro": "Configuração do Airtable não encontrada. Configure AIRTABLE_API_KEY e AIRTABLE_BASE_ID."
        }), 500
    
    dados = request.get_json()
    
    if not dados:
        return jsonify({
            "valido": False,
            "erros": ["Nenhum dado foi enviado."]
        }), 400
    
    erros = validar_produto_dados(dados)
    
    if erros:
        return jsonify({
            "valido": False,
            "erros": erros
        }), 400
    
    try:
        airtable_data = {
            "fields": {
                "titulo": dados.get('titulo'),
                "preco": float(dados.get('preco')),
                "categoria": dados.get('categoria'),
                "descricao": dados.get('descricao', '')
            }
        }
        
        response = requests.patch(
            f"{get_airtable_url()}/{produto_id}",
            headers=get_airtable_headers(),
            json=airtable_data
        )
        
        if response.status_code == 200:
            record = response.json()
            fields = record.get('fields', {})
            
            return jsonify({
                "sucesso": True,
                "mensagem": "Produto atualizado com sucesso!",
                "produto": {
                    "id": record.get('id'),
                    "titulo": fields.get('titulo', ''),
                    "preco": fields.get('preco', 0),
                    "categoria": fields.get('categoria', ''),
                    "descricao": fields.get('descricao', '')
                }
            }), 200
        else:
            return jsonify({
                "erro": f"Erro ao atualizar produto no Airtable: {response.text}"
            }), response.status_code
            
    except requests.RequestException as e:
        return jsonify({
            "erro": f"Erro de conexão com o Airtable: {str(e)}"
        }), 500


@app.route('/produtos/<produto_id>', methods=['DELETE'])
def deletar_produto(produto_id):
    if not AIRTABLE_API_KEY or not AIRTABLE_BASE_ID:
        return jsonify({
            "erro": "Configuração do Airtable não encontrada. Configure AIRTABLE_API_KEY e AIRTABLE_BASE_ID."
        }), 500
    
    try:
        response = requests.delete(
            f"{get_airtable_url()}/{produto_id}",
            headers=get_airtable_headers()
        )
        
        if response.status_code == 200:
            return jsonify({
                "sucesso": True,
                "mensagem": "Produto deletado com sucesso!"
            }), 200
        else:
            return jsonify({
                "erro": f"Erro ao deletar produto no Airtable: {response.text}"
            }), response.status_code
            
    except requests.RequestException as e:
        return jsonify({
            "erro": f"Erro de conexão com o Airtable: {str(e)}"
        }), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
