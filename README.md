<img width="1279" height="736" alt="Captura de tela 2026-12-29 180430" src="https://github.com/user-attachments/assets/bc7f6c20-c52f-4d50-9f08-a7bc9c5245b2" />
<img width="1277" height="689" alt="Captura de tela 2026-12-29 180337" src="https://github.com/user-attachments/assets/998c2db5-c214-40d4-b90c-166fbbe68a15" />
<img width="1278" height="767" alt="Captura de tela 2026-12-29 180419" src="https://github.com/user-attachments/assets/48738b4f-d560-4a11-b5b7-bf8702681d77" />
# 📊 Data Pilot — Análise Inteligente de Dados com Agentes de IA

Aplicação desenvolvida para o desafio **Data Pilot** da **DIO**, combinando um painel interativo de vendas em **Streamlit + Plotly** com um agente conversacional baseado em **Function Calling (Tools)** via **OpenRouter**, capaz de responder perguntas de negócio com precisão matemática sem inventar números.

---

## 🎯 Funcionalidades

### 1. Preparação e Limpeza de Dados (`prep.py`)
- Leitura da base bruta (`sales.csv`).
- Conversão de datas (`datetime`), padronização do status dos pedidos (`concluído` e `cancelado`), remoção de registros duplicados e cálculo da coluna `revenue` (`quantity * unit_price`).
- Exportação para `sales_clean.csv` utilizando `;` como separador e `,` como separador decimal.

### 2. Camada de Métricas e Melhorias (`metrics.py`)
Todas as métricas financeiras e de volume são calculadas em Python exclusivamente sobre **pedidos concluídos**:
- **Receita Total (`get_total_revenue`)**
- **Pedidos Concluídos (`get_total_orders`)**
- **Ticket Médio (`get_average_ticket`)**
- **Clientes Únicos (`get_unique_customers`)**
- **Taxa de Cancelamento (`get_cancellation_rate`)**
- **✨ Melhoria 1 — Receita Média por Cliente (`get_avg_revenue_per_customer`)**: calcula o valor médio gerado por cada cliente único.
- **✨ Melhoria 2 — Top 5 Cidades que Mais Vendem (`get_top_cities`)**: ranking das cidades com maior faturamento, exibido tanto em gráfico no painel quanto disponível como ferramenta para o agente de IA.

### 3. Painel Visual + Agente com Tools (`app.py` e `tools.py`)
- **Painel de Vendas:** Cards de KPIs, filtro dinâmico por categoria, gráfico mensal de receita e gráfico de barras com as Top 5 cidades.
- **Chat com Dados:** O modelo LLM recebe o catálogo de funções (`TOOLS_SCHEMA`), escolhe automaticamente qual função Python executar para a pergunta do usuário, recebe o retorno exato e formula a resposta em português.

---

## 📁 Estrutura do Projeto

```text
data-pilot/
├── sales.csv          # Base de dados bruta
├── sales_clean.csv    # Base tratada e padronizada
├── prep.py            # Script de ETL e limpeza com pandas
├── metrics.py         # Funções puras de cálculo de métricas
├── tools.py           # Definição das ferramentas (Function Calling) para o LLM
├── app.py             # Interface Streamlit (Painel + Chat)
├── .env.example       # Modelo de variáveis de ambiente
├── requirements.txt   # Dependências do projeto
└── README.md          # Documentação do projeto
```

---

## 🚀 Como Executar Localmente

1. **Clone o repositório e acesse a pasta:**
   ```bash
   git clone https://github.com
   cd data-pilot
   ```

2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure a chave de API do OpenRouter:**
   - Crie uma conta gratuita em [openrouter.ai](https://openrouter.ai) e gere sua API Key.
   - Copie o arquivo `.env.example` para `.env` e preencha sua chave:
     ```env
     OPENROUTER_API_KEY=sua_chave_openrouter_aqui
     OPENROUTER_MODEL=openrouter/free
     ```

4. **Execute a limpeza dos dados e inicie o painel:**
   ```bash
   python prep.py
   streamlit run app.py
   ```

---

## 📸 Evidências de Funcionamento

