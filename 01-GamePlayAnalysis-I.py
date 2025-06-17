# Problem 1 : Game Play Analysis I ( https://leetcode.com/problems/game-play-analysis-i/ )

import pandas as pd

# solution 1: using a for loop
def game_analysis(activity: pd.DataFrame) -> pd.DataFrame:
    dict = {}
    for i in range(len(activity)):
        p_id = activity['player_id'][i]
        e_date = activity['event_date'][i]
        if p_id in dict:
            if e_date < dict[p_id]:
                dict[p_id] = e_date
        else:
            dict[p_id] = e_date

# solution 2: using pandas built-in functions
def game_analysis(activity: pd.DataFrame) -> pd.DataFrame:
    activity = activity.groupby('player_id')['event_date'].min().reset_index()
    return activity[['player_id', 'event_date']].rename(columns={'event_date':'first_login'})

# groupby returns a groupby object, which is a special type of object that allows you to perform operations on groups of data.
# The reset_index() method is used to convert the groupby object back into a DataFrame