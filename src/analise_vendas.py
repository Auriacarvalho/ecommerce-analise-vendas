import pandas as pd
import matplotlib.pyplot as plt


def carregar_dados(caminho):
    return pd.read_csv(caminho)


def calcular_receita(df):
    df["receita"] = df["quantidade"] * df["preco_unitario"]
    return df


def exibir_receita_total(df):
    total = df["receita"].sum()
    print(f"Receita total: R$ {total:,.2f}")


def calcular_ticket_medio(df):
    total_pedidos = df.shape[0]
    receita_total = df["receita"].sum()
    ticket_medio = receita_total / total_pedidos
    return total_pedidos, ticket_medio


def receita_por_categoria(df):
    return df.groupby("categoria")["receita"].sum()


def plotar_receita_categoria(serie):
    serie.plot(kind="bar", title="Receita por Categoria")
    plt.ylabel("Receita (R$)")
    plt.tight_layout()
    plt.savefig("outputs/receita_por_categoria.png")
    plt.close()


def receita_mensal(df):
    df["data_pedido"] = pd.to_datetime(df["data_pedido"])
    df["mes"] = df["data_pedido"].dt.to_period("M")
    return df.groupby("mes")["receita"].sum()


def plotar_receita_mensal(serie):
    serie.plot(marker="o", title="Receita Mensal")
    plt.ylabel("Receita (R$)")
    plt.tight_layout()
    plt.savefig("outputs/receita_mensal.png")
    plt.close()


def main():
    df = carregar_dados("data/vendas.csv")
    df = calcular_receita(df)

    exibir_receita_total(df)

    pedidos, ticket_medio = calcular_ticket_medio(df)
    print(f"\nTotal de pedidos: {pedidos}")
    print(f"Ticket médio: R$ {ticket_medio:,.2f}")

    categoria = receita_por_categoria(df)
    print("\nReceita por categoria:")
    print(categoria)

    plotar_receita_categoria(categoria)

    mensal = receita_mensal(df)
    plotar_receita_mensal(mensal)


if __name__ == "__main__":
    main()
