"""
1. We need to find the customer with the most orders so group by customer_number.
2. Then find the count of orders for each customer.
3. Finally return the customer with the most orders.

Approach 2: Using mode
1. Mode is the most frequent value in a dataset.
2. We can use mode() to find the most frequent customer_number.
3. Finally return the customer with the most orders.
 
"""

import pandas as pd

# Approach 1: Using groupby and size
def largest_orders(orders: pd.DataFrame) -> pd.DataFrame:
    counts = orders.groupby('customer_number').size()
    return pd.DataFrame({'customer_number': [counts.idxmax()]})

# Approach 2: Using mode
def largest_orders(orders: pd.DataFrame) -> pd.DataFrame:
    return orders['customer_number'].mode().to_frame()


