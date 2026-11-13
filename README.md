# Lumina — Inteligência Artificial para Análise de Vídeos e Áudios

**Aplicação multimodal desenvolvida em Python que combina IA Generativa, Retrieval-Augmented Generation (RAG), transcrição automática e busca semântica para permitir consultas inteligentes sobre conteúdos audiovisuais.**

O Lumina transforma vídeos, áudios e conteúdos do YouTube em informações pesquisáveis, permitindo que o usuário faça perguntas em linguagem natural e receba respostas contextualizadas com base no conteúdo processado.

O projeto explora a integração de modelos de linguagem (LLMs), embeddings vetoriais, FAISS e OpenAI Whisper em uma aplicação interativa construída com Streamlit.

## Principais funcionalidades

### Processamento de vídeos e áudios
- Upload de arquivos MP4, MP3 e WAV.
- Extração e processamento do conteúdo de áudio.
- Transcrição automática utilizando OpenAI Whisper.

### Integração com YouTube
- Processamento de conteúdos a partir de URLs.
- Download de áudio utilizando yt-dlp.
- Preparação do conteúdo para transcrição e análise.

### Busca semântica com RAG
- Divisão das transcrições em trechos (*chunks*).
- Geração de embeddings com Sentence Transformers.
- Indexação e recuperação de informações utilizando FAISS.
- Recuperação de trechos relevantes para fundamentar as respostas da IA.

### Chat contextual com IA
- Perguntas em linguagem natural sobre o conteúdo processado.
- Geração de respostas contextualizadas utilizando modelos de linguagem.
- Integração com a API Groq.
- Histórico de conversas para continuidade das interações.

### Navegação temporal
- Identificação de momentos relevantes do conteúdo.
- Associação de trechos recuperados a timestamps.
- Facilitação da localização de informações específicas em vídeos.

### Análise de conteúdo
- Extração de tópicos principais.
- Organização das informações transcritas.
- Exploração de conteúdos educacionais e informativos.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Streamlit | Interface web interativa |
| OpenAI Whisper | Transcrição automática de áudio |
| Sentence Transformers | Geração de embeddings semânticos |
| FAISS | Indexação e busca vetorial |
| RAG | Recuperação de contexto para respostas |
| Groq API | Inferência de modelos de linguagem |
| yt-dlp | Obtenção de conteúdo do YouTube |
| Pandas e NumPy | Processamento de dados |
| Matplotlib e WordCloud | Visualização de informações |
| Rank BM25 | Recuperação textual |
| python-docx e ReportLab | Geração de documentos |

## Arquitetura da solução

O Lumina utiliza um fluxo de processamento que combina transcrição, representação vetorial, recuperação de informações e geração de respostas.

```text
           Usuário
              |
              v
    Streamlit (Interface Web)
              |
              v
     Vídeo / Áudio / YouTube
              |
              v
      Extração de Áudio
              |
              v
      OpenAI Whisper
       (Transcrição)
              |
              v
     Divisão em Chunks
              |
              v
     Sentence Transformers
         (Embeddings)
              |
              v
          FAISS
      (Busca Vetorial)
              |
              v
     Recuperação de Contexto
              |
              v
        Groq + LLM
              |
              v
      Resposta Contextual
              |
              v
           Usuário
```

### Componentes principais

**Whisper:** converte o áudio dos conteúdos em texto.

**Sentence Transformers:** transforma trechos de texto em representações vetoriais, permitindo identificar similaridade semântica.

**FAISS:** realiza a indexação e recuperação de trechos relevantes.

**RAG:** combina as informações recuperadas com a pergunta do usuário para fornecer contexto ao modelo de linguagem.

**Groq + LLM:** processa a pergunta e o contexto recuperado para gerar uma resposta em linguagem natural.

**Streamlit:** disponibiliza a interface de interação com o sistema.

## Estrutura do projeto

Principais arquivos e diretórios:

```text
Lumina/
│
├── streamlit_app.py
├── llm.py
├── rag.py
├── busca.py
├── audio_loader.py
├── youtube_loader.py
├── video.py
├── memory.py
├── analise.py
├── estudo.py
├── dashboard.py
├── projetos.py
├── favoritos.py
├── historico_estudos.py
├── requirements.txt
├── .gitignore
│
├── tabs/
│   ├── analise_tab.py
│   ├── chat_tab.py
│   ├── estudo_tab.py
│   ├── linkedin_tab.py
│   └── video_tab.py
│
└── README.md
```

*Esta estrutura apresenta os principais componentes do projeto, não a listagem completa de arquivos.*

## Instalação e execução

### 1. Pré-requisitos

- Python e pip instalados.
- Git instalado.
- Chave de API Groq para utilizar os recursos de geração de respostas.
- Dependências de processamento multimídia necessárias ao Whisper e aos formatos utilizados, incluindo FFmpeg quando aplicável.

### 2. Clonar o repositório

```bash
git clone https://github.com/jrm0316/Lumina.git
cd Lumina
```

### 3. Criar um ambiente virtual

No Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

No Linux ou macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 5. Configurar as credenciais

Crie um arquivo `.env` na raiz do projeto e configure sua chave de API:

```dotenv
GROQ_API_KEY=sua_chave_aqui
```

O arquivo `.env` está incluído no `.gitignore` e não deve ser publicado no repositório.

### 6. Executar a aplicação

```bash
streamlit run streamlit_app.py
```

Após a inicialização, acesse o endereço local informado pelo Streamlit no terminal, normalmente:

```text
http://localhost:8501
```

**Observação:** a disponibilidade dos recursos depende das bibliotecas instaladas, da configuração da API e dos modelos utilizados. A variável de ambiente deve corresponder à configuração efetivamente utilizada pelo código.

## Exemplos de aplicação

**Educação:** análise de aulas gravadas, localização de explicações e consulta de materiais audiovisuais.

**Pesquisa:** exploração de entrevistas, palestras e apresentações.

**Produtividade:** recuperação de informações específicas em vídeos longos.

**Podcasts:** transcrição e pesquisa semântica de episódios.

**Estudo assistido por IA:** interação com conteúdos educacionais utilizando perguntas em linguagem natural.

## Conceitos de IA aplicados

- Retrieval-Augmented Generation (RAG)
- Large Language Models (LLMs)
- Natural Language Processing (NLP)
- Automatic Speech Recognition (ASR)
- Semantic Search
- Vector Embeddings
- Vector Similarity Search
- Multimodal AI
- Temporal Retrieval
- Conversational AI

## Objetivo do projeto

O Lumina foi desenvolvido para aplicar conceitos de Inteligência Artificial Generativa em um problema prático: **transformar conteúdos audiovisuais em conhecimento acessível por meio de consultas em linguagem natural.**

O projeto demonstra a integração de diferentes componentes de IA em uma aplicação Python, incluindo processamento de áudio, recuperação semântica, bancos vetoriais e geração contextual de respostas.

Além de servir como ferramenta de análise de conteúdos, o Lumina integra meu portfólio de desenvolvimento de software e Inteligência Artificial aplicada.

## Autoria

**Juliano Rodrigues Madeira**

Desenvolvedor Python | Backend | Inteligência Artificial Aplicada

GitHub: [github.com/jrm0316](https://github.com/jrm0316)

---

*Projeto de portfólio e desenvolvimento prático em Inteligência Artificial Generativa, RAG e processamento multimodal.*
