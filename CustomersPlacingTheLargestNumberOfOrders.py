'''
2 Problem 2 : Customers Placing the Largest Number of Orders ( https://leetcode.com/problems/customer-placing-the-largest-number-of-orders/ )
'''

import pandas as pd

def largest_orders(orders: pd.DataFrame) -> pd.DataFrame:
    orders = orders.groupby('customer_number')['order_number'].count().reset_index()
    res = orders[orders['order_number']==orders['order_number'].max()]
    return res[['customer_number']]