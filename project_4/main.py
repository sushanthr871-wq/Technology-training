
import pandas as pd

innings = pd.read_csv(r'C:\Users\susha\OneDrive\Desktop\technology projects\project_4\roll_42\ipl_innings.csv')
players = pd.read_csv(r'C:\Users\susha\OneDrive\Desktop\technology projects\project_4\roll_42\ipl_players.csv')

print(innings.columns)
print(players.columns)

inn_merge = pd.merge(
    innings, players,
    on='player_id',
    how='left'
)

print("\nMERGED DATA")
print(inn_merge)

total_runs = inn_merge.groupby(
    ['team', 'player_id', 'player_name'],
    as_index=False
)['runs'].sum()

total_runs = total_runs.rename(
    columns={'runs': 'total_runs'}
)

print("\nPLAYER TOTAL RUNS")
print(total_runs)

inn_runs = innings["runs"].sum()
player_runs = total_runs["total_runs"].sum()

print("\nRUNS RECONCILIATION")
print("Innings runs:", inn_runs)
print("Player runs:", player_runs)
print("Are equal:", inn_runs == player_runs)
ranked=total_runs.sort_values(["team","total_runs","player_id"],ascending=[True,False,True])
print("\nRANKED TOTAL RUNS")
print(ranked)
winning_players = ranked.groupby("team").head(1)
print("\nWINNING PLAYERS")
print(winning_players)
winning_players=winning_players[["team","player_id","player_name","total_runs"]].sort_values("team").reset_index(drop=True)
print("\nWINNING PLAYERS (FINAL)")
print(winning_players)
print("\nMax runs scored by a player.")
print(total_runs["total_runs"].max())
print("\nPlayer(s) with max runs scored.")
print(total_runs.loc[total_runs["total_runs"] == total_runs["total_runs"].max()])
