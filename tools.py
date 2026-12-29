import json
import metrics

# Lista de ferramentas descritas no formato padrão OpenAI / OpenRouter
TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "get_total_revenue",
            "description": "Calcula a receita total (faturamento) considerando apenas os pedidos concluídos. Pode filtrar por categoria.",
            "parameters": {
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "description": "Categoria do produto para filtrar (ex: 'Eletrônicos', 'Informática', 'Acessórios'). Omita se quiser todas.",
                    }
                },
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_total_orders",
            "description": "Retorna a quantidade total de pedidos concluídos. Pode filtrar por categoria.",
            "parameters": {
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "description": "Categoria do produto para filtrar (ex: 'Eletrônicos', 'Informática', 'Acessórios'). Omita se quiser todas.",
                    }
                },
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_average_ticket",
            "description": "Calcula o ticket médio (valor médio por pedido concluído). Pode filtrar por categoria.",
            "parameters": {
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "description": "Categoria do produto para filtrar (ex: 'Eletrônicos', 'Informática', 'Acessórios'). Omita se quiser todas.",
                    }
                },
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_unique_customers",
            "description": "Retorna a quantidade de clientes únicos que fizeram pedidos concluídos. Pode filtrar por categoria.",
            "parameters": {
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "description": "Categoria do produto para filtrar (ex: 'Eletrônicos', 'Informática', 'Acessórios'). Omita se quiser todas.",
                    }
                },
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_cancellation_rate",
            "description": "Calcula a taxa de cancelamento em porcentagem (%) em relação ao total de pedidos. Pode filtrar por categoria.",
            "parameters": {
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "description": "Categoria do produto para filtrar (ex: 'Eletrônicos', 'Informática', 'Acessórios'). Omita se quiser todas.",
                    }
                },
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_avg_revenue_per_customer",
            "description": "Calcula a receita média gasta por cada cliente único em pedidos concluídos. Pode filtrar por categoria.",
            "parameters": {
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "description": "Categoria do produto para filtrar (ex: 'Eletrônicos', 'Informática', 'Acessórios'). Omita se quiser todas.",
                    }
                },
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_top_cities",
            "description": "Retorna o ranking das cidades que mais geram receita em pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {
                    "limit": {
                        "type": "integer",
                        "description": "Quantidade de cidades no ranking (padrão é 5).",
                    }
                },
                "required": [],
            },
        },
    },
]

# Mapeamento do nome da ferramenta para a função real em Python
AVAILABLE_FUNCTIONS = {
    "get_total_revenue": metrics.get_total_revenue,
    "get_total_orders": metrics.get_total_orders,
    "get_average_ticket": metrics.get_average_ticket,
    "get_unique_customers": metrics.get_unique_customers,
    "get_cancellation_rate": metrics.get_cancellation_rate,
    "get_avg_revenue_per_customer": metrics.get_avg_revenue_per_customer,
    "get_top_cities": metrics.get_top_cities,
}


def execute_tool(name: str, arguments_json: str) -> str:
    """Executa a função Python escolhida pelo modelo e retorna o resultado em JSON."""
    func = AVAILABLE_FUNCTIONS.get(name)
    if not func:
        return json.dumps({"erro": f"Ferramenta '{name}' não encontrada."}, ensure_ascii=False)

    args = json.loads(arguments_json) if arguments_json else {}
    result = func(**args)
    return json.dumps({"resultado": result}, ensure_ascii=False)
