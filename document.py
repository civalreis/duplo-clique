import os
import tempfile
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
import PyPDF2
from pptx import Presentation
import openai
from flask_cors import cross_origin

document_bp = Blueprint('document', __name__)

# Configurar OpenAI
openai.api_key = os.getenv('OPENAI_API_KEY')

ALLOWED_EXTENSIONS = {'pdf', 'ppt', 'pptx'}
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

def extract_text_from_ppt(file_path):
    """Extrai texto de um arquivo PowerPoint"""
    text = ""
    try:
        prs = Presentation(file_path)
        for slide in prs.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text += shape.text + "\n"
    except Exception as e:
        print(f"Erro ao extrair texto do PPT: {e}")
    return text

def generate_content_with_ai(text):
    """Gera resumo, questões e flashcards usando OpenAI"""
    try:
        client = openai.OpenAI()
        
        prompt = f"""
        Analise o seguinte texto e gere:

        1. Um resumo com os pontos-chave mais importantes (máximo 5 pontos)
        2. 10 questões de múltipla escolha com 5 alternativas cada (A, B, C, D, E) e suas respostas corretas
        3. 10 flashcards educacionais no formato pergunta/resposta

        Texto para análise:
        {text[:8000]}  # Limitar o texto para evitar exceder o limite da API

        Responda APENAS em formato JSON válido seguindo esta estrutura:
        {{
            "resumo": {{
                "pontos_chave": ["ponto 1", "ponto 2", "ponto 3", "ponto 4", "ponto 5"],
                "resumo_geral": "texto do resumo geral"
            }},
            "questoes": [
                {{
                    "pergunta": "Qual é...?",
                    "alternativas": {{
                        "A": "opção A",
                        "B": "opção B",
                        "C": "opção C",
                        "D": "opção D",
                        "E": "opção E"
                    }},
                    "resposta_correta": "A"
                }}
            ],
            "flashcards": [
                {{
                    "frente": "Pergunta ou conceito",
                    "verso": "Resposta ou explicação"
                }}
            ]
        }}
        """

        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "Você é um assistente educacional especializado em criar conteúdo didático. Responda sempre em português brasileiro e apenas em formato JSON válido."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=4000,
            temperature=0.7
        )

        content = response.choices[0].message.content
        
        # Tentar fazer parse do JSON
        import json
        try:
            return json.loads(content)
        except json.JSONDecodeError:
            # Se falhar, tentar extrair JSON do texto
            start = content.find('{')
            end = content.rfind('}') + 1
            if start != -1 and end != 0:
                return json.loads(content[start:end])
            else:
                raise Exception("Não foi possível extrair JSON válido da resposta")

    except Exception as e:
        print(f"Erro ao gerar conteúdo com IA: {e}")
        return None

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
        return jsonify({'error': 'Tipo de arquivo não permitido. Use PDF ou PPT/PPTX'}), 400
    
    try:
        # Criar arquivo temporário
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as temp_file:
            file.save(temp_file.name)
            temp_file_path = temp_file.name
        
        # Extrair texto baseado no tipo de arquivo
        filename = secure_filename(file.filename)
        file_extension = filename.rsplit('.', 1)[1].lower()
        
        if file_extension == 'pdf':
            extracted_text = extract_text_from_pdf(temp_file_path)
        elif file_extension in ['ppt', 'pptx']:
            extracted_text = extract_text_from_ppt(temp_file_path)
        else:
            return jsonify({'error': 'Tipo de arquivo não suportado'}), 400
        
        # Limpar arquivo temporário
        os.unlink(temp_file_path)
        
        if not extracted_text.strip():
            return jsonify({'error': 'Não foi possível extrair texto do documento'}), 400
        
        # Gerar conteúdo com IA
        ai_content = generate_content_with_ai(extracted_text)
        
        if not ai_content:
            return jsonify({'error': 'Erro ao processar documento com IA'}), 500
        
        return jsonify({
            'success': True,
            'filename': filename,
            'content': ai_content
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
    return jsonify({'status': 'OK', 'message': 'Duplo Clique API está funcionando'})

