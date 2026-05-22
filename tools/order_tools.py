import pandas as pd


orders_df = pd.read_csv("data/orders.csv")

def get_order(order_id):

    order = orders_df[
        orders_df["order_id"] == order_id
    ]

    if order.empty:
        return None

    return order.to_dict(orient="records")[0]