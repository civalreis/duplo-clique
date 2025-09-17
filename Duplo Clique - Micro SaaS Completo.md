# Duplo Clique - Micro SaaS Completo

## Visão Geral

O **Duplo Clique** é um micro SaaS desenvolvido para processar documentos PDF e PowerPoint, gerando automaticamente:
- Resumos com pontos-chave destacados
- 10 questões de múltipla escolha com 5 alternativas cada
- 10 flashcards educacionais interativos

## Funcionalidades Implementadas

### ✅ Backend (Flask)
- **Upload de arquivos**: Suporte a PDF e PPT/PPTX
- **Processamento de documentos**: Extração de texto usando PyPDF2 e python-pptx
- **Integração com IA**: OpenAI GPT-4 para geração de conteúdo educacional
- **APIs REST**: Endpoints para upload e processamento
- **CORS configurado**: Permite integração com frontend
- **Validação de arquivos**: Tipos permitidos e limite de tamanho (50MB)

### ✅ Frontend (React)
- **Interface moderna**: Design responsivo com Tailwind CSS
- **Upload drag-and-drop**: Interface intuitiva para upload de arquivos
- **Visualização de resultados**: Seções organizadas para resumo, questões e flashcards
- **Questões interativas**: Sistema de múltipla escolha com feedback visual
- **Flashcards animados**: Efeito flip 3D para interação
- **Responsividade**: Funciona em desktop, tablet e mobile

### ✅ Integração e Testes
- **Frontend integrado**: Build do React copiado para pasta static do Flask
- **Testes locais**: Aplicação testada e funcionando em localhost:5000
- **Validação de fluxo**: Upload, processamento e exibição de resultados
- **Tratamento de erros**: Mensagens de erro apropriadas

## Estrutura do Projeto

```
duplo_clique/
├── src/
│   ├── main.py                 # Aplicação Flask principal
│   ├── routes/
│   │   ├── document.py         # Rotas para processamento (versão completa)
│   │   ├── document_simple.py  # Versão simplificada (apenas PDF)
│   │   └── document_demo.py    # Versão demo (dados estáticos)
│   ├── models/
│   │   └── user.py            # Modelos de banco de dados
│   └── static/                # Frontend React buildado
├── venv/                      # Ambiente virtual Python
└── requirements.txt           # Dependências Python
```

## Tecnologias Utilizadas

### Backend
- **Python 3.11**
- **Flask** - Framework web
- **PyPDF2** - Processamento de PDFs
- **python-pptx** - Processamento de PowerPoint
- **OpenAI API** - Geração de conteúdo com IA
- **Flask-CORS** - Configuração de CORS

### Frontend
- **React 18** - Framework JavaScript
- **Tailwind CSS** - Estilização
- **Lucide Icons** - Ícones
- **Vite** - Build tool

## APIs Disponíveis

### POST /api/upload
Processa um documento PDF ou PPT e retorna conteúdo educacional gerado.

**Request:**
- Multipart form data com arquivo

**Response:**
```json
{
  "success": true,
  "filename": "documento.pdf",
  "content": {
    "resumo": {
      "pontos_chave": ["ponto 1", "ponto 2", ...],
      "resumo_geral": "texto do resumo"
    },
    "questoes": [
      {
        "pergunta": "Qual é...?",
        "alternativas": {
          "A": "opção A",
          "B": "opção B",
          "C": "opção C",
          "D": "opção D",
          "E": "opção E"
        },
        "resposta_correta": "A"
      }
    ],
    "flashcards": [
      {
        "frente": "Pergunta",
        "verso": "Resposta"
      }
    ]
  }
}
```

### GET /api/health
Verifica se a API está funcionando.

## Como Executar Localmente

### Backend
```bash
cd duplo_clique
source venv/bin/activate
pip install -r requirements.txt
python src/main.py
```

### Frontend (desenvolvimento)
```bash
cd duplo-clique-frontend
pnpm install
pnpm run dev
```

### Aplicação Completa
```bash
cd duplo_clique
source venv/bin/activate
python src/main.py
# Acesse http://localhost:5000
```

## Recursos Implementados

### Interface de Upload
- Área drag-and-drop visual
- Validação de tipos de arquivo
- Feedback visual de carregamento
- Tratamento de erros

### Visualização de Resumos
- Pontos-chave destacados com ícones
- Resumo geral formatado
- Layout limpo e organizado

### Sistema de Questões
- 10 questões de múltipla escolha
- Seleção de respostas interativa
- Botão para mostrar/ocultar respostas corretas
- Feedback visual para respostas corretas/incorretas

### Flashcards Interativos
- 10 flashcards com efeito flip 3D
- Animações suaves
- Layout responsivo em grid
- Cores diferenciadas para frente/verso

## Versões Desenvolvidas

1. **Versão Completa** (`document.py`): Com OpenAI e suporte a PDF/PPT
2. **Versão Simplificada** (`document_simple.py`): Apenas PDF com OpenAI
3. **Versão Demo** (`document_demo.py`): Dados estáticos para demonstração

## Testes Realizados

- ✅ Interface carrega corretamente
- ✅ Upload de arquivos funciona
- ✅ Validação de tipos de arquivo
- ✅ Processamento de documentos
- ✅ Exibição de resultados
- ✅ Interatividade dos componentes
- ✅ Responsividade mobile

## Considerações de Deploy

A aplicação foi desenvolvida e testada localmente com sucesso. Para deploy em produção, recomenda-se:

1. Configurar variáveis de ambiente para OpenAI API
2. Usar servidor WSGI como Gunicorn
3. Configurar proxy reverso (Nginx)
4. Implementar autenticação se necessário
5. Configurar monitoramento e logs

## Próximos Passos

Para evolução do produto:
- Autenticação de usuários
- Histórico de documentos processados
- Exportação de resultados (PDF, Word)
- Suporte a mais formatos de arquivo
- Dashboard de analytics
- Sistema de pagamento/assinatura

## Conclusão

O **Duplo Clique** foi desenvolvido com sucesso como um micro SaaS completo, implementando todas as funcionalidades solicitadas:
- ✅ Processamento de PDFs e PPTs
- ✅ Geração de resumos com pontos-chave
- ✅ 10 questões de múltipla escolha com 5 alternativas
- ✅ 10 flashcards interativos
- ✅ Interface moderna e responsiva
- ✅ Backend robusto com APIs REST

A aplicação está pronta para uso e pode ser facilmente expandida com novas funcionalidades.

