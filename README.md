# DataPilot

Painel de vendas interativo com um chatbot que responde perguntas sobre os dados. Construído com **Streamlit**, **Plotly** e **pandas**, e integrado ao **OpenRouter** para a conversa com os dados em linguagem natural.

## Funcionalidades

- **Pipeline de tratamento de dados:** limpa o CSV bruto de vendas (duplicatas, datas, status e receita) e gera uma base pronta para análise.
- **Painel de vendas:** indicadores de receita total, número de pedidos e ticket médio, além do gráfico de receita por mês. Tudo pode ser filtrado por categoria.
- **Converse com os dados:** chat no qual você faz perguntas em português (por exemplo, "qual foi o mês com maior receita?") e um modelo de linguagem responde usando apenas os indicadores calculados.

## Estrutura do projeto

```
DataPilot/
├── data/
│   └── sales.csv              # dados brutos
├── data_processed/
│   └── sales_clean.csv        # dados tratados (gerado pelo preprocessing.py)
├── src/
│   ├── app.py                 # páginas do Streamlit (painel e chat)
│   ├── llm.py                 # integração com o OpenRouter
│   └── metrics.py             # cálculo dos indicadores
├── main.py                    # ponto de entrada do app
├── preprocessing.py           # limpeza e preparação dos dados
├── .env                       # chave da API (não vai para o Git)
└── README.md
```

## Como funciona

1. **`preprocessing.py`** lê `data/sales.csv`, remove duplicatas, converte datas, padroniza o texto da coluna `status`, cria a coluna `mes` e calcula a `receita` (`quantidade × preco_unitario`). O resultado é salvo em `data_processed/sales_clean.csv`.
2. **`src/metrics.py`** calcula os indicadores a partir da base tratada. Receita, pedidos, ticket médio, produtos vendidos e clientes consideram apenas pedidos com status `concluido`. A taxa de cancelamento usa todos os pedidos.
3. **`src/app.py`** monta as duas páginas do app (Painel e Converse com os dados) com `st.navigation`.
4. **`src/llm.py`** calcula os indicadores sobre a base, monta um prompt com esses números e envia ao modelo pelo OpenRouter. O modelo é instruído a responder em português do Brasil, usando apenas os dados fornecidos e dizendo que não sabe quando a informação não estiver neles.

## Pré-requisitos

- Python 3.10 ou superior
- Uma chave de API do [OpenRouter](https://openrouter.ai/keys) (há modelos gratuitos)

## Instalação

```bash
# 1. Clone o repositório
git clone https://github.com/<seu-usuario>/<seu-repositorio>.git
cd <seu-repositorio>

# 2. (Opcional) Crie e ative um ambiente virtual
python -m venv .venv
source .venv/bin/activate      # Linux/macOS
.venv\Scripts\activate         # Windows

# 3. Instale as dependências
pip install --upgrade streamlit pandas plotly openrouter python-dotenv
```

> O app usa recursos recentes do Streamlit (como `st.space`, `st.container(horizontal=True)` e `width="stretch"`). Se aparecer algum erro de parâmetro desconhecido, atualize com `pip install --upgrade streamlit`.

## Configuração

Crie um arquivo `.env` na raiz do projeto:

```
OPENROUTER_API_KEY=sua_chave_aqui
```

Opcionalmente, escolha outro modelo (o padrão é `openrouter/free`):

```
OPENROUTER_MODEL=nome_do_modelo
```

Sem a chave, o painel funciona normalmente, mas o chat mostra um aviso pedindo para definir `OPENROUTER_API_KEY`.

## Como usar

**1. Gere a base tratada** (basta fazer uma vez, ou sempre que o CSV bruto mudar):

```bash
python preprocessing.py
```

**2. Rode o app:**

```bash
streamlit run main.py
```

O app abre no navegador, normalmente em `http://localhost:8501`.

## Dados

O arquivo `data/sales.csv` deve ter as colunas:

| Coluna | Descrição |
|---|---|
| `pedido_id` | identificador do pedido |
| `data` | data da venda |
| `produto` | nome do produto |
| `categoria` | categoria do produto |
| `cliente_id` | identificador do cliente |
| `cidade` | cidade da venda |
| `canal` | canal de venda (marketplace, aplicativo etc.) |
| `quantidade` | unidades vendidas |
| `preco_unitario` | preço por unidade |
| `status` | `concluido` ou `cancelado` |

Após o pré-processamento, a base ganha as colunas `mes` (formato `AAAA-MM`) e `receita`.

## Tecnologias

- [Streamlit](https://streamlit.io/): interface web
- [pandas](https://pandas.pydata.org/): tratamento dos dados
- [Plotly](https://plotly.com/python/): gráficos
- [OpenRouter](https://openrouter.ai/): acesso a modelos de linguagem
- [python-dotenv](https://github.com/theskumar/python-dotenv): leitura de variáveis de ambiente

## Segurança

Nunca suba o arquivo `.env` para o repositório. Adicione-o ao `.gitignore`:

```
.env
.venv/
__pycache__/
```
