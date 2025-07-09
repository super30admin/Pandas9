# Pandas9

1 Problem 1 : Game Play Analysis I ( https://leetcode.com/problems/game-play-analysis-i/ )

------------------------------------------------


Write a solution to find the first login date for each player.

Return the result table in any order.

The result format is in the following example.

 
------------------------------------------------
import pandas as pd

def game_analysis(activity: pd.DataFrame) -> pd.DataFrame:
    return activity.groupby('player_id', as_index=False)['event_date'].min().rename(columns={'event_date': 'first_login'})


------------------------------------------------




2 Problem 2 : Customers Placing the Largest Number of Orders ( https://leetcode.com/problems/customer-placing-the-largest-number-of-orders/ ) 

------------------------------------------------
rite a solution to find the customer_number for the customer who has placed the largest number of orders.

The test cases are generated so that exactly one customer will have placed more orders than any other customer.

The result format is in the following example.


------------------------------------------------
import pandas as pd

def largest_orders(orders: pd.DataFrame) -> pd.DataFrame:
    order_counts = orders.groupby('customer_number').size()
    max_orders = order_counts.max()
    top_customer = order_counts[order_counts == max_orders].index[0]
    return pd.DataFrame({'customer_number': [top_customer]})


------------------------------------------------

