# Duplo Clique - Especificação do Micro SaaS

## Visão Geral
O "Duplo Clique" é um micro SaaS que processa documentos PDF e PowerPoint para extrair informações e gerar conteúdo educacional automaticamente.

## Funcionalidades Principais

### 1. Upload de Documentos
- Suporte a arquivos PDF e PPT/PPTX
- Interface drag-and-drop intuitiva
- Validação de tipos de arquivo
- Limite de tamanho de arquivo (50MB)

### 2. Processamento de Documentos
- Extração de texto de PDFs
- Extração de texto de apresentações PowerPoint
- Análise de conteúdo usando IA (OpenAI GPT)

### 3. Geração de Resumos
- Identificação automática de pontos-chave
- Resumo estruturado do conteúdo
- Destaque dos tópicos mais importantes

### 4. Geração de Questões
- 10 questões de múltipla escolha
- 5 alternativas por questão (A, B, C, D, E)
- Respostas corretas identificadas
- Questões baseadas no conteúdo do documento

### 5. Geração de Flashcards
- 10 flashcards educacionais
- Formato pergunta/resposta
- Baseados nos conceitos principais do documento

## Arquitetura Técnica

### Backend (Flask)
- **Framework**: Flask com Python
- **Processamento de PDF**: PyPDF2 ou pdfplumber
- **Processamento de PPT**: python-pptx
- **IA**: OpenAI GPT-4 para geração de conteúdo
- **Upload**: Flask-Upload para gerenciamento de arquivos
- **CORS**: Flask-CORS para integração frontend

### Frontend (React)
- **Framework**: React com TypeScript
- **Styling**: Tailwind CSS
- **Upload**: React Dropzone
- **Estado**: React Hooks
- **HTTP**: Axios para comunicação com API

### Estrutura de Dados

#### Resposta da API:
```json
{
  "resumo": {
    "pontos_chave": ["ponto 1", "ponto 2", "..."],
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
      "frente": "Pergunta ou conceito",
      "verso": "Resposta ou explicação"
    }
  ]
}
```

## Design da Interface

### Página Principal
- Header com logo "Duplo Clique"
- Área de upload central com drag-and-drop
- Botão "Processar Documento"
- Loading state durante processamento

### Página de Resultados
- Seção de Resumo com pontos-chave destacados
- Seção de Questões com interface interativa
- Seção de Flashcards com efeito flip
- Botões para download/exportação

### Responsividade
- Design mobile-first
- Breakpoints para tablet e desktop
- Componentes adaptáveis

## Fluxo de Usuário

1. Usuário acessa a página principal
2. Faz upload de um arquivo PDF ou PPT
3. Clica em "Processar Documento"
4. Sistema processa o arquivo e gera conteúdo
5. Usuário visualiza resultados organizados
6. Pode interagir com questões e flashcards
7. Opção de exportar resultados

## Tecnologias Utilizadas

### Backend
- Python 3.11
- Flask
- OpenAI API
- PyPDF2/pdfplumber
- python-pptx
- Flask-CORS
- Werkzeug

### Frontend
- React 18
- TypeScript
- Tailwind CSS
- React Dropzone
- Axios
- Framer Motion (animações)

## Considerações de Segurança
- Validação de tipos de arquivo
- Sanitização de uploads
- Limite de tamanho de arquivo
- Timeout para processamento
- Limpeza de arquivos temporários

