import pandas as pd


def load_data() -> pd.DataFrame:
    """Lê o arquivo limpo usando ';' como separador e ',' como decimal."""
    df = pd.read_csv("sales_clean.csv", sep=";", decimal=",", encoding="utf-8")
    df["order_date"] = pd.to_datetime(df["order_date"])
    return df


def get_total_revenue(category: str | None = None) -> float:
    """Retorna a receita total considerando apenas pedidos concluídos."""
    df = load_data()
    df = df[df["status"] == "concluído"]
    if category and category != "Todas":
        df = df[df["category"] == category]
    return round(float(df["revenue"].sum()), 2)


def get_total_orders(category: str | None = None) -> int:
    """Retorna a quantidade total de pedidos concluídos."""
    df = load_data()
    df = df[df["status"] == "concluído"]
    if category and category != "Todas":
        df = df[df["category"] == category]
    return int(df["order_id"].nunique())


def get_average_ticket(category: str | None = None) -> float:
    """Retorna o ticket médio dos pedidos concluídos (receita / pedidos)."""
    revenue = get_total_revenue(category)
    orders = get_total_orders(category)
    if orders == 0:
        return 0.0
    return round(revenue / orders, 2)


def get_unique_customers(category: str | None = None) -> int:
    """Retorna a quantidade de clientes únicos com pedidos concluídos."""
    df = load_data()
    df = df[df["status"] == "concluído"]
    if category and category != "Todas":
        df = df[df["category"] == category]
    return int(df["customer_id"].nunique())


def get_cancellation_rate(category: str | None = None) -> float:
    """Retorna a taxa de cancelamento (%) em relação ao total de pedidos."""
    df = load_data()
    if category and category != "Todas":
        df = df[df["category"] == category]
    total = df["order_id"].nunique()
    if total == 0:
        return 0.0
    canceled = df[df["status"] == "cancelado"]["order_id"].nunique()
    return round((canceled / total) * 100, 2)



def get_avg_revenue_per_customer(category: str | None = None) -> float:
    """Melhoria 1: Retorna a receita média por cliente único (pedidos concluídos)."""
    revenue = get_total_revenue(category)
    customers = get_unique_customers(category)
    if customers == 0:
        return 0.0
    return round(revenue / customers, 2)


def get_top_cities(limit: int = 5) -> list[dict]:
    """Melhoria 2: Retorna as cidades que mais geram receita (pedidos concluídos)."""
    df = load_data()
    df = df[df["status"] == "concluído"]
    grouped = (
        df.groupby("city", as_index=False)["revenue"]
        .sum()
        .sort_values(by="revenue", ascending=False)
        .head(limit)
    )
    grouped["revenue"] = grouped["revenue"].round(2)
    return grouped.to_dict(orient="records")


def get_monthly_revenue(category: str | None = None) -> pd.DataFrame:
    """Retorna a receita mensal (pedidos concluídos) para o gráfico do painel."""
    df = load_data()
    df = df[df["status"] == "concluído"]
    if category and category != "Todas":
        df = df[df["category"] == category]
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    monthly = df.groupby("month", as_index=False)["revenue"].sum().sort_values("month")
    return monthly


if __name__ == "__main__":
    print("Receita Total:", get_total_revenue())
    print("Pedidos Concluídos:", get_total_orders())
    print("Ticket Médio:", get_average_ticket())
    print("Clientes Únicos:", get_unique_customers())
    print("Taxa de Cancelamento (%):", get_cancellation_rate())
    print("Receita Média por Cliente:", get_avg_revenue_per_customer())
    print("Top Cidades:", get_top_cities())
