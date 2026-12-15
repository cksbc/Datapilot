from decimal import Decimal
import pandas as pd

def pedidos_completos(df):
    return df[df["status"] == "concluido"].copy()


def total_vendas(df):
    validos = pedidos_completos(df)
    return Decimal(validos["receita"].sum())


def total_pedidos(df):
    return pedidos_completos(df)["pedido_id"].nunique()


def produtos_vendidos(df):
    return int(pedidos_completos(df)["quantidade"].sum())


def num_clientes(df):
    return pedidos_completos(df)["cliente_id"].nunique()


def ticket_medio(df):
    pedidos = total_pedidos(df)
    if pedidos == 0:
        return Decimal(0)
    return total_vendas(df) / pedidos


def taxa_de_cancelamento(df):
    total = df["pedido_id"].nunique()
    cancelado = df.loc[df["status"] == "cancelado", "pedido_id"].nunique()
    return (cancelado / total * 100) if total else 0.0


def vendas_do_mes(df):
    valido = pedidos_completos(df)
    return valido.groupby("mes", as_index=False)[["receita"]].sum().sort_values(by="mes")