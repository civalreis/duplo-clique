import os
import tempfile
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
import PyPDF2
from flask_cors import cross_origin

document_bp = Blueprint('document', __name__)

ALLOWED_EXTENSIONS = {'pdf'}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(file_path):
    """Extrai texto de um arquivo PDF"""
    text = ""
    try:
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
    except Exception as e:
        print(f"Erro ao extrair texto do PDF: {e}")
    return text

def generate_demo_content():
    """Gera conteúdo de demonstração"""
    return {
        "resumo": {
            "pontos_chave": [
                "Inteligência Artificial é uma área da ciência da computação focada em sistemas inteligentes",
                "Machine Learning permite que computadores aprendam automaticamente através da experiência",
                "Existem três tipos principais de aprendizado: supervisionado, não supervisionado e por reforço",
                "IA tem aplicações em medicina, finanças, transporte e tecnologia",
                "É fundamental considerar aspectos éticos no desenvolvimento de IA"
            ],
            "resumo_geral": "O documento aborda os conceitos fundamentais de Inteligência Artificial e Machine Learning, explorando tipos de aprendizado, algoritmos principais, aplicações práticas e considerações éticas. A IA representa uma revolução tecnológica que está transformando nossa sociedade, sendo essencial seu desenvolvimento responsável."
        },
        "questoes": [
            {
                "pergunta": "O que é Inteligência Artificial?",
                "alternativas": {
                    "A": "Uma área da matemática",
                    "B": "Uma área da ciência da computação focada em sistemas inteligentes",
                    "C": "Um tipo de hardware",
                    "D": "Uma linguagem de programação",
                    "E": "Um sistema operacional"
                },
                "resposta_correta": "B"
            },
            {
                "pergunta": "Qual tipo de aprendizado utiliza dados rotulados?",
                "alternativas": {
                    "A": "Aprendizado não supervisionado",
                    "B": "Aprendizado por reforço",
                    "C": "Aprendizado supervisionado",
                    "D": "Aprendizado automático",
                    "E": "Aprendizado neural"
                },
                "resposta_correta": "C"
            },
            {
                "pergunta": "Qual algoritmo é inspirado no cérebro humano?",
                "alternativas": {
                    "A": "Regressão Linear",
                    "B": "Árvores de Decisão",
                    "C": "Support Vector Machines",
                    "D": "Redes Neurais",
                    "E": "K-means"
                },
                "resposta_correta": "D"
            },
            {
                "pergunta": "Em qual área a IA NÃO é mencionada como aplicação?",
                "alternativas": {
                    "A": "Medicina",
                    "B": "Finanças",
                    "C": "Agricultura",
                    "D": "Transporte",
                    "E": "Tecnologia"
                },
                "resposta_correta": "C"
            },
            {
                "pergunta": "O que significa AGI?",
                "alternativas": {
                    "A": "Artificial General Intelligence",
                    "B": "Advanced Graphics Interface",
                    "C": "Automated Gaming Intelligence",
                    "D": "Applied Genetic Intelligence",
                    "E": "Adaptive Global Intelligence"
                },
                "resposta_correta": "A"
            },
            {
                "pergunta": "Qual é um dos principais desafios da IA?",
                "alternativas": {
                    "A": "Velocidade de processamento",
                    "B": "Qualidade e quantidade dos dados",
                    "C": "Custo de hardware",
                    "D": "Linguagens de programação",
                    "E": "Sistemas operacionais"
                },
                "resposta_correta": "B"
            },
            {
                "pergunta": "O que é Machine Learning?",
                "alternativas": {
                    "A": "Um tipo de hardware",
                    "B": "Uma linguagem de programação",
                    "C": "Um subcampo da IA que permite aprendizado automático",
                    "D": "Um sistema operacional",
                    "E": "Uma rede social"
                },
                "resposta_correta": "C"
            },
            {
                "pergunta": "Qual aspecto ético é mencionado no documento?",
                "alternativas": {
                    "A": "Velocidade de processamento",
                    "B": "Custo de desenvolvimento",
                    "C": "Transparência nos algoritmos",
                    "D": "Linguagens de programação",
                    "E": "Hardware necessário"
                },
                "resposta_correta": "C"
            },
            {
                "pergunta": "O que é IoT mencionado no futuro da IA?",
                "alternativas": {
                    "A": "Internet of Things",
                    "B": "Intelligence of Technology",
                    "C": "Integration of Tools",
                    "D": "Innovation of Thinking",
                    "E": "Interface of Terminals"
                },
                "resposta_correta": "A"
            },
            {
                "pergunta": "Qual é a conclusão principal do documento?",
                "alternativas": {
                    "A": "IA é muito cara",
                    "B": "IA é muito complexa",
                    "C": "IA representa uma revolução tecnológica que deve ser desenvolvida responsavelmente",
                    "D": "IA não é importante",
                    "E": "IA é apenas uma moda"
                },
                "resposta_correta": "C"
            }
        ],
        "flashcards": [
            {
                "frente": "O que é IA?",
                "verso": "Área da ciência da computação focada em criar sistemas capazes de realizar tarefas que requerem inteligência humana"
            },
            {
                "frente": "O que é Machine Learning?",
                "verso": "Subcampo da IA que permite que computadores aprendam automaticamente através da experiência"
            },
            {
                "frente": "Tipos de Aprendizado",
                "verso": "Supervisionado (dados rotulados), Não supervisionado (sem rótulos), Por reforço (tentativa e erro)"
            },
            {
                "frente": "Redes Neurais",
                "verso": "Algoritmos inspirados no cérebro humano para processamento de informações"
            },
            {
                "frente": "Aplicações da IA",
                "verso": "Medicina, finanças, transporte, tecnologia, assistentes virtuais"
            },
            {
                "frente": "Viés Algorítmico",
                "verso": "Tendência dos algoritmos de IA de reproduzir preconceitos presentes nos dados de treinamento"
            },
            {
                "frente": "AGI",
                "verso": "Artificial General Intelligence - IA com capacidades cognitivas equivalentes às humanas"
            },
            {
                "frente": "Ética em IA",
                "verso": "Transparência, responsabilidade, impacto no trabalho e proteção de dados"
            },
            {
                "frente": "Edge Computing",
                "verso": "Processamento de dados próximo à fonte, reduzindo latência e melhorando eficiência"
            },
            {
                "frente": "IA Verde",
                "verso": "Desenvolvimento sustentável de IA considerando impacto ambiental e eficiência energética"
            }
        ]
    }

@document_bp.route('/upload', methods=['POST'])
@cross_origin()
def upload_document():
    """Endpoint para upload e processamento de documentos"""
    
    if 'file' not in request.files:
        return jsonify({'error': 'Nenhum arquivo enviado'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'Nenhum arquivo selecionado'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Tipo de arquivo não permitido. Use apenas PDF'}), 400
    
    try:
        # Criar arquivo temporário
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as temp_file:
            file.save(temp_file.name)
            temp_file_path = temp_file.name
        
        # Extrair texto do PDF
        filename = secure_filename(file.filename)
        extracted_text = extract_text_from_pdf(temp_file_path)
        
        # Limpar arquivo temporário
        os.unlink(temp_file_path)
        
        if not extracted_text.strip():
            return jsonify({'error': 'Não foi possível extrair texto do documento'}), 400
        
        # Gerar conteúdo de demonstração
        demo_content = generate_demo_content()
        
        return jsonify({
            'success': True,
            'filename': filename,
            'content': demo_content
        })
    
    except Exception as e:
        # Limpar arquivo temporário em caso de erro
        if 'temp_file_path' in locals():
            try:
                os.unlink(temp_file_path)
            except:
                pass
        
        print(f"Erro no processamento: {e}")
        return jsonify({'error': 'Erro interno do servidor'}), 500

@document_bp.route('/health', methods=['GET'])
@cross_origin()
def health_check():
    """Endpoint para verificar se a API está funcionando"""
    return jsonify({'status': 'OK', 'message': 'Duplo Clique API está funcionando (versão demo)'})

