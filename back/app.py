from flask import Flask, request, jsonify # Importa Servidor Web, Requisições e conversção Json para Python
from flask_cors import CORS               # Importa a permissão de CROS-ORGIN(requests pra portas diferentes)
from dotenv import load_dotenv            # Importa o carregameto de variaveis de ambiente
import requests                           # Importa os tipos de Requisição
import os                                 # Importa o acesso do .env
import re                                 # Importa a validação de sintaxe REGEX

# Carrega as vairavies de ambiente
load_dotenv() 
N8N_WEHOOK_URL = os.getenv("N8N_WEHOOK_URL")
URL_REACT = os.getenv("URL_REACT")
PORTA = os.getenv("PORTA")

# Cria o servidor Web
app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": [URL_REACT]}}) # Permite o CROS_ORGIN no servidor WEB

# Função para validação para o email
def email_valido(email):
    regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(?:\.[a-zA-Z]{2,})?$'
    # regex = r'^[a-zA-Z0-9.-+]+@[a-zA-Z0-9.-+]+\.[a-zA-Z]{2,}(?:\.[a-zA-Z]{2,})?$' 
    return re.match(regex,email) is not None

@app.route('/formulario', methods=['POST', 'OPTIONS'])
def formulario():
    
    if request.method == 'OPTIONS':
        return jsonify({
            "message": "CORS prelflight OK"
        }), 200
    
    data = request.json

    nome = data.get('nome')
    idade = data.get('idade')
    email = data.get('email')

    if not nome or not idade or not email:
        return jsonify({
            "success": False,
            "message": "Todos os campos são obrigatórios"
        }), 400
    
    if not email_valido(email):
        return jsonify({
            "success": False,
            "message": "Email Inválido"
        }), 400
    
    payload = {
        'nome': nome,
        'idade': idade,
        'email': email
    }

    if not N8N_WEHOOK_URL:
        return jsonify({
            "success": False,
            "message": "Configuração do Servido não encontrada"
        }), 500

    try:
        # headers = {"Authorization": f"Bearer {API_KEY_N8N}"} if API_KEY_N8N else {}
        resposta = requests.post(N8N_WEHOOK_URL, json=payload, timeout=5)

        if 200 <= resposta.status_code <300:
            return jsonify({
                "success": True,
                "message": "Formulário Enviado com Sucesso!"
            })
        else:
            return jsonify({
                "success": False,
                "message": "Erro ao enviar para o N8N"
            }), 502
    except requests.exceptions.Timeout:
        return jsonify({
            "success": False,
            "message": "Timeout ai tentar cotatar o servidro de envio"
        }), 504
    except requests.exceptions.RequestException as e:
        return jsonify({
            "success": False,
            "message": "Erro de comunicação extreno"
        }), 502
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Erro interno: {str(e)}"
        }), 500
    
if __name__ == '__main__':
    app.run(port=int(PORTA), debug=True)