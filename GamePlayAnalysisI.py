'''
Pandas9

1 Problem 1 : Game Play Analysis I ( https://leetcode.com/problems/game-play-analysis-i/ )
'''

import pandas as pd

def game_analysis(activity: pd.DataFrame) -> pd.DataFrame:
    activity = activity.groupby('player_id')['event_date'].min().reset_index()
    return activity[['player_id', 'event_date']].rename(columns={'event_date':'first_login'})