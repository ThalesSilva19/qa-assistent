# Question and Answer Assistant

Essa aplicação tem como objetivo ser um auxiliar para vendas de produtos para PETs.

# Tecnologias Utilizadas

- Python 3.13+
- FastAPI
- Uvicorn
- uv (gerenciador de ambiente e dependências)

# Estrutura do Projeto

```
.
├── pyproject.toml
├── .env
├── uv.lock
├── README.md
└── src/
    ├── main.py
    ├── api/
    ├── application/
    ├── domain/
    └── infrastructure/
```

- `src/` → Root da aplicação  
- `main.py` → Instância do FastAPI  
- `api/` → Rotas da aplicação 
- `application/` → Use Cases
- `domain/` → Entidades e regras de negócio
- `infrastructure/` → Integrações externas com LLMs e configurações gerais.

# Pré-requisitos

Antes de começar, você precisa ter instalado:

- Python 3.13+
- uv

## Instalação do uv

Via pip:

```bash
pip install uv
```

Ou (recomendado):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

# Instalação do Projeto

Clone o repositório:

```bash
git clone https://github.com/ThalesSilva19/qa-assistant
cd qa-assistant
```

Instale as dependências:

```bash
uv sync
```

Isso irá:

- Criar o ambiente virtual automaticamente  
- Instalar todas as dependências do `pyproject.toml`  
- Usar o `uv.lock` para garantir versões consistentes  

Adicione um arquivo `.env` na raíz do projeto com as variaveis do `.env.example`

# Como Rodar o projeto

Como o projeto usa `src/` como root da aplicação, execute:

```bash
uv run uvicorn main:app --reload --app-dir src
```
Em alguns casos pode ser necessário adicionar o src ao `PYTHONPATH`

---

# Acessando a Aplicação

Após iniciar, a API estará disponível em:

```
http://127.0.0.1:8000
```

Documentação automática:

- Swagger UI → http://127.0.0.1:8000/docs  
- Redoc → http://127.0.0.1:8000/redoc

# Boas Práticas do Projeto

- Separação clara entre camadas (API / Application / Domain / Infrastructure)  
- Casos de uso isolados
- Possibilidade de usar injeção de dependência
  - Nesse caso em específico foi utilizado apenas para o LLMGateway para evitar over engineering. 

# Decisões Técnicas e de Negócio

Para o desenvolvimento deste projeto, optei por utilizar um **modelo padrão de LLM**, sem o uso de agents ou tools neste primeiro momento.  

A decisão foi estratégica e orientada por três fatores principais:

1. **Manter o escopo controlado** — Como se trata de uma prova técnica / MVP, priorizei simplicidade e clareza arquitetural.
2. **Reduzir complexidade desnecessária** — Agents, tools e orquestração multiagente adicionam camadas de abstração que, apesar de poderosas, aumentam significativamente a superfície de manutenção.
3. **Facilitar evolução incremental** — A arquitetura foi pensada para permitir evolução futura sem refatorações estruturais profundas.

## Injeção de Dependência

Foi utilizada a biblioteca `witch_doctor` para implementar **injeção de dependência**, principalmente nos pontos com maior probabilidade de variação ao longo do tempo.

Pensando em manter a aplicação enxuta e focar naquilo que realmente pode mudar apenas o Gateway responsável pela comunicação com a LLM tem uma interface própria e injeção de dependencia direta.

Com isso é possível trocar facilmente as dependencias do projeto que atualmente está utilizando a API da OpenAI, mas podería utilizar um Gemini ou Groq por exemplo.

# Próximos Passos

Abaixo estão evoluções possíveis no sistema para ambientes mais reais e robustos.

## 1 - Implementação de RAG (Retrieval-Augmented Generation)

Adicionar uma camada de **RAG** conectada a uma base real de produtos permitirá:
- Fornecer contexto atualizado para o modelo
- Reduzir alucinações
- Melhorar precisão nas recomendações
- Trabalhar com embeddings e busca vetorial

Arquiteturalmente, isso envolveria:
- Criação de um indexador de produtos
- Uso de banco vetorial (ex: pgvector, Pinecone, Weaviate, etc.)
- Pipeline de recuperação + injeção de contexto no prompt

---

## 2 - Evolução para Arquitetura Multiagente com LangGraph

Uma próxima evolução natural seria a adoção de uma arquitetura baseada em grafo utilizando LangGraph para orquestração de múltiplos agentes especializados.

Essa abordagem permitiria separar responsabilidades da seguinte forma:

### Agent de FAQ
Responsável por:
- Responder dúvidas comuns
- Consultar base de conhecimento
- Manter respostas padronizadas

### Agent de Indicação de Produtos
Responsável por:
- Recomendações personalizadas
- Cross-sell / up-sell
- Divulgação de campanhas e promoções

### Agent de Suporte
Responsável por:
- Tratamento de problemas
- Identificação de falhas
- Escalonamento para atendimento humano quando necessário

### Agent de Ações Transacionais
Responsável por:
- Iniciar fluxo de compra
- Gerar links de checkout
- Coletar informações estruturadas

## Benefícios da Evolução Multiagente

- Melhor separação de responsabilidades
- Escalabilidade funcional
- Monitoramento individual de agentes
- Maior previsibilidade de comportamento
- Facilidade para testes isolados