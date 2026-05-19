# %%
import pandas as pd

lista_de_pedidos = pd.read_csv("../data/raw/olist_order_items_dataset.csv")

lista_de_pedidos.columns = (["ID_do_pedido","ID_do_item_do_pedido","ID_do_produto",
                             "ID_do_vendedor","data_limite_de_envio","preço","valor_do_frete"])
lista_de_pedidos.head()

# %%

lista_pagamentos = pd.read_csv("../data/raw/olist_order_payments_dataset.csv")
lista_pagamentos.columns = (["ID_do_pedido","sequência_do_pagamento",
                             "tipo_de_pagamento","quantidade de parcelas","valor_do_pagamento"])
lista_pagamentos.head()
#%%
lista_produtos = pd.read_csv("../data/raw/olist_products_dataset.csv")
lista_produtos.columns = [
    "ID_do_produto","categoria_do_produto",
    "tamanho_nome_produto","tamanho_descricao_produto",
    "quantidade_de_fotos","peso_em_gramas",
    "comprimento_cm", "altura_cm","largura_cm"]

lista_produtos.head()

# %%

# KPI de faturamento total
# faturamento considerado = valor total pago pelos clientes

faturamento_total = lista_pagamentos["valor_do_pagamento"].sum()
faturamento_total
# %%

## faturamento por pedido
#pedidos que mais gastaram
faturamento_por_pedido = lista_pagamentos.groupby(by="ID_do_pedido")["valor_do_pagamento"].sum().sort_values(ascending=False)
faturamento_por_pedido

# %%

# ticket médio dos produtos, sem frete

ticket_medio_produtos = lista_de_pedidos.groupby("ID_do_pedido")["preço"].sum().mean()
ticket_medio_produtos

# %%
# ticket médio pago pelo cliente, com frete e ajustes do pagamento
ticket_medio_pago = (
    lista_pagamentos
    .groupby("ID_do_pedido")["valor_do_pagamento"]
    .sum()
    .mean()
)

ticket_medio_pago
# %%

#Pedido com maior valor
pedido_max = lista_pagamentos.groupby("ID_do_pedido")["valor_do_pagamento"].sum().sort_values(ascending=False).head(1)
pedido_max

# %%

#Pedido com menor valor
pedido_min = lista_pagamentos.groupby("ID_do_pedido")["valor_do_pagamento"].sum().sort_values().head(1)
pedido_min

# %%

#categorias com mais itens vendidos
lista_pedidos_categorias =lista_de_pedidos.merge(lista_produtos,how="left",on='ID_do_produto')
lista_pedidos_categorias_mais_vendidos = lista_pedidos_categorias.value_counts("categoria_do_produto").sort_values(ascending=False)
lista_pedidos_categorias_mais_vendidos.head(5)

# %%
#categorias que geram mais faturamento
lista_pedidos_categorias["faturamento_item"] = (
    lista_pedidos_categorias["preço"] 
    + lista_pedidos_categorias["valor_do_frete"]
)
faturamento_por_categoria = (lista_pedidos_categorias.groupby("categoria_do_produto")
                             ["faturamento_item"].sum().sort_values(ascending=False))

faturamento_por_categoria.head(10)

# %%

#Quantos pedidos únicos existem 
# quantidade de pedidos únicos
total_pedidos_unicos = lista_de_pedidos["ID_do_pedido"].nunique()

total_pedidos_unicos
# %%


