import pandas as pd

def largest_orders(orders: pd.DataFrame) -> pd.DataFrame:
    customers = orders.groupby(['customer_number']).count().reset_index()
    highest_customer = customers[customers['order_number'] == customers['order_number'].max()]
    return highest_customer[['customer_number']]