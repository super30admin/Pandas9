import pandas as pd

#soln 1
def largest_orders(orders: pd.DataFrame) -> pd.DataFrame:
    df=orders.groupby('customer_number')['order_number'].size().reset_index(name='order_count')
    max=df['order_count'].max()
    df=df[df['order_count']==max]
    return df[['customer_number']]

#Soln 2
    df=orders.groupby('customer_number')['order_number'].size().reset_index(name='order_count')
    df.sort_values(by='order_count',ascending=False,inplace=True)
    return df[['customer_number']][:1]