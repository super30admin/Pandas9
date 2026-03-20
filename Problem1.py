"""
1. We need to find the first login date for each player so first group by player_id.
2. Then find the minimum date for each player.
3. Finally rename the column to first_login.
"""

import pandas as pd

def game_analysis(activity: pd.DataFrame) -> pd.DataFrame:
    df = activity.groupby('player_id')['event_date'].min().reset_index()
    return df.rename(columns = {'event_date':'first_login'})