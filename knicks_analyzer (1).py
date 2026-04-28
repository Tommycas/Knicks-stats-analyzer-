"""
Name:  [Your Name]
Email: [Your Email]
Program analyzes New York Knicks 2024-25 season stats using pandas and plotly.
"""

import pandas as pd
import plotly.express as px

# ── Player Data ───────────────────────────────────────────────────────────────

player_data = {
    'player':   ['Jalen Brunson', 'Karl-Anthony Towns', 'OG Anunoby',
                 'Mikal Bridges', 'Josh Hart', 'Precious Achiuwa', 'Cam Payne'],
    'points':   [25.1, 24.8, 14.9, 13.4, 9.2, 7.1, 6.4],
    'rebounds': [3.6,  13.5,  4.8,  4.2,  8.8, 5.9, 2.1],
    'assists':  [7.4,   3.1,  1.6,  2.8,  4.2, 0.8, 3.8],
    'fg_pct':   [47.3,  51.2, 46.1, 44.8, 45.3, 52.1, 41.2],
    'role':     ['Star', 'Star', 'Starter', 'Starter', 'Starter', 'Bench', 'Bench']
}

df = pd.DataFrame(player_data)

# ── Basic Stats with Pandas ───────────────────────────────────────────────────

print("=" * 40)
print("   KNICKS 2024-25 PLAYER STATS")
print("=" * 40)
print(df.to_string(index=False))

print("\n" + "=" * 40)
print("   KEY LEADERS")
print("=" * 40)
print(f"Avg Points per player : {df['points'].mean():.1f}")
print(f"Top scorer            : {df.loc[df['points'].idxmax(), 'player']} ({df['points'].max()} PPG)")
print(f"Top rebounder         : {df.loc[df['rebounds'].idxmax(), 'player']} ({df['rebounds'].max()} RPG)")
print(f"Top assist leader     : {df.loc[df['assists'].idxmax(), 'player']} ({df['assists'].max()} APG)")
print(f"Best FG%              : {df.loc[df['fg_pct'].idxmax(), 'player']} ({df['fg_pct'].max()}%)")

print("\n" + "=" * 40)
print("   AVERAGES BY ROLE")
print("=" * 40)
role_stats = df.groupby('role')[['points', 'rebounds', 'assists']].mean().round(1)
print(role_stats)

# ── Charts with Plotly ────────────────────────────────────────────────────────

# Chart 1 — Points per game bar chart
fig1 = px.bar(df,
              x='player',
              y='points',
              color='role',
              title='Knicks 2024-25 — Points Per Game by Player',
              labels={'player': 'Player', 'points': 'Points Per Game', 'role': 'Role'},
              color_discrete_map={'Star': '#006BB6', 'Starter': '#F58426', 'Bench': '#BEC0C2'})
fig1.show()
fig1.write_html('knicks_points.html')

# Chart 2 — Rebounds per game bar chart
fig2 = px.bar(df,
              x='player',
              y='rebounds',
              color='role',
              title='Knicks 2024-25 — Rebounds Per Game by Player',
              labels={'player': 'Player', 'rebounds': 'Rebounds Per Game', 'role': 'Role'},
              color_discrete_map={'Star': '#006BB6', 'Starter': '#F58426', 'Bench': '#BEC0C2'})
fig2.show()
fig2.write_html('knicks_rebounds.html')

# Chart 3 — Assists per game bar chart
fig3 = px.bar(df,
              x='player',
              y='assists',
              color='role',
              title='Knicks 2024-25 — Assists Per Game by Player',
              labels={'player': 'Player', 'assists': 'Assists Per Game', 'role': 'Role'},
              color_discrete_map={'Star': '#006BB6', 'Starter': '#F58426', 'Bench': '#BEC0C2'})
fig3.show()
fig3.write_html('knicks_assists.html')

# Chart 4 — Scatter plot: Points vs Rebounds
fig4 = px.scatter(df,
                  x='points',
                  y='rebounds',
                  text='player',
                  color='role',
                  title='Knicks 2024-25 — Points vs Rebounds',
                  labels={'points': 'Points Per Game', 'rebounds': 'Rebounds Per Game'},
                  color_discrete_map={'Star': '#006BB6', 'Starter': '#F58426', 'Bench': '#BEC0C2'})
fig4.update_traces(textposition='top center')
fig4.show()
fig4.write_html('knicks_scatter.html')

print("\nAll charts saved as HTML files!")
print("knicks_points.html, knicks_rebounds.html, knicks_assists.html, knicks_scatter.html")
