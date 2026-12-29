import os
import json
import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

import metrics
from tools import TOOLS_SCHEMA, execute_tool

# Carrega as variáveis do arquivo .env
load_dotenv()

st.set_page_config(
    page_title="Data Pilot - Análise Inteligente de Vendas",
    page_icon="📊",
    layout="wide",
)

# --- MENU LATERAL ---
st.sidebar.title("🧭 Data Pilot")
menu = st.sidebar.radio(
    "Navegação",
    ["Painel de Vendas", "Chat com Dados"],
)

# ==========================================
# MENU 1: PAINEL DE VENDAS
# ==========================================
if menu == "Painel de Vendas":
    st.title("📊 Painel de Vendas")
    st.caption("Métricas calculadas em Python sobre pedidos concluídos.")

    df = metrics.load_data()
    categories = ["Todas"] + sorted(df["category"].dropna().unique().tolist())

    selected_category = st.selectbox("Filtrar por categoria:", categories)

    # Cálculos das métricas
    receita = metrics.get_total_revenue(selected_category)
    pedidos = metrics.get_total_orders(selected_category)
    ticket_medio = metrics.get_average_ticket(selected_category)
    clientes = metrics.get_unique_customers(selected_category)
    cancelamento = metrics.get_cancellation_rate(selected_category)
    receita_cliente = metrics.get_avg_revenue_per_customer(selected_category)

    # Linha 1 de Cards
    col1, col2, col3 = st.columns(3)
    col1.metric("Receita Total", f"R$ {receita:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    col2.metric("Pedidos Concluídos", f"{pedidos}")
    col3.metric("Ticket Médio", f"R$ {ticket_medio:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))

    # Linha 2 de Cards (incluindo a melhoria extra)
    col4, col5, col6 = st.columns(3)
    col4.metric("Clientes Únicos", f"{clientes}")
    col5.metric("Taxa de Cancelamento", f"{cancelamento:.2f}%".replace(".", ","))
    col6.metric("Receita Média / Cliente", f"R$ {receita_cliente:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))

    st.divider()

    # Gráficos lado a lado
    graf1, graf2 = st.columns(2)

    with graf1:
        st.subheader("📈 Receita por Mês")
        df_monthly = metrics.get_monthly_revenue(selected_category)
        fig_month = px.bar(
            df_monthly,
            x="month",
            y="revenue",
            text_auto=".2f",
            labels={"month": "Mês", "revenue": "Receita (R$)"},
        )
        st.plotly_chart(fig_month, use_container_width=True)

    with graf2:
        st.subheader("🏙️ Top 5 Cidades que Mais Vendem")
        top_cities = pd.DataFrame(metrics.get_top_cities(5))
        fig_cities = px.bar(
            top_cities,
            x="city",
            y="revenue",
            text_auto=".2f",
            labels={"city": "Cidade", "revenue": "Receita (R$)"},
            color="city",
        )
        st.plotly_chart(fig_cities, use_container_width=True)

# ==========================================
# MENU 2: CHAT COM DADOS (AGENTE DE IA)
# ==========================================
elif menu == "Chat com Dados":
    st.title("🤖 Chat com Dados")
    st.caption("Pergunte em português. O agente escolhe a função Python certa para responder sem inventar números.")

    api_key = os.getenv("OPENROUTER_API_KEY")
    model_name = os.getenv("OPENROUTER_MODEL", "openrouter/free")

    if not api_key or api_key == "cole_sua_chave_aqui":
        st.error("⚠️ Configure sua `OPENROUTER_API_KEY` no arquivo `.env` antes de usar o chat.")
        st.stop()

    endpoint = "".join(["https://", "openrouter.ai", "/api/v1"])
    client = OpenAI(
        base_url=endpoint,
        api_key=api_key,
    )

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "system",
                "content": (
                    "Você é o Data Pilot, um analista de dados assistente em português. "
                    "Sempre use as ferramentas disponíveis para consultar os números reais das vendas. "
                    "Nunca invente ou estime valores. Explique o resultado de forma clara e objetiva."
                ),
            }
        ]

    # Exibe o histórico na tela (ignorando mensagens internas de sistema/tool)
    for msg in st.session_state.messages:
        if msg["role"] in ["user", "assistant"] and msg.get("content"):
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

    user_prompt = st.chat_input("Ex: Qual foi a receita total? Ou: Quais as 5 cidades que mais vendem?")

    if user_prompt:
        st.session_state.messages.append({"role": "user", "content": user_prompt})
        with st.chat_message("user"):
            st.markdown(user_prompt)

        with st.chat_message("assistant"):
            with st.spinner("Consultando os dados..."):
                try:
                    # 1ª chamada: o modelo decide se precisa chamar alguma ferramenta
                    response = client.chat.completions.create(
                        model=model_name,
                        messages=st.session_state.messages,
                        tools=TOOLS_SCHEMA,
                        tool_choice="auto",
                    )

                    response_msg = response.choices[0].message

                    # Se o modelo pediu para executar ferramenta(s)
                    if response_msg.tool_calls:
                        st.session_state.messages.append(
                            {
                                "role": "assistant",
                                "content": response_msg.content or "",
                                "tool_calls": [
                                    {
                                        "id": tc.id,
                                        "type": "function",
                                        "function": {
                                            "name": tc.function.name,
                                            "arguments": tc.function.arguments,
                                        },
                                    }
                                    for tc in response_msg.tool_calls
                                ],
                            }
                        )

                        for tc in response_msg.tool_calls:
                            func_name = tc.function.name
                            func_args = tc.function.arguments
                            tool_output = execute_tool(func_name, func_args)

                            st.session_state.messages.append(
                                {
                                    "role": "tool",
                                    "tool_call_id": tc.id,
                                    "content": tool_output,
                                }
                            )

                        # 2ª chamada: o modelo recebe o número calculado pelo Python e formula a resposta
                        final_response = client.chat.completions.create(
                            model=model_name,
                            messages=st.session_state.messages,
                        )
                        final_text = final_response.choices[0].message.content
                    else:
                        final_text = response_msg.content

                    st.markdown(final_text)
                    st.session_state.messages.append({"role": "assistant", "content": final_text})

                except Exception as e:
                    st.error(
                        f"Erro ao consultar o modelo gratuito no OpenRouter (tente enviar novamente): {e}"
                    )
