import pandas as pd
import numpy as np
import plotly.express as px
from dash import Dash, html, dcc, Input, Output

# TODO: update the path to your dataset
df = pd.read_csv("player_stats.csv", encoding='latin1')
df.head()

# Shape, columns, and types
print("SHAPE OF THE DATASET")
print(df.shape, "\n")

print("INFORMATION ON THE DATASET")
print(df.info(), "\n")

print("DATA TYPES WITHIN THE DATASET")
print(df.dtypes, "\n")

# Pandas summary statistics
print("DESCRIPTION OF THE DATASET")
print(df.describe(include='all'), "\n")

print("COUNT OF NULL VALUES IN THE DATASET")
print(df.isnull().sum(),"\n")

# NumPy-based statistics (example)
print(np.mean(df['height']))
print(np.median(df['height']))
print(np.std(df['height']))


print(np.mean(df['age']))
print(np.median(df['age']))
print(np.std(df['age']))

fig_ages_scatter = px.scatter(df, x="age", y="ball_control")
fig_ages_hist = px.histogram(df, x="age", y="ball_control", histfunc="avg")
fig_age_distribution = px.histogram(df, x="age")

app = Dash(__name__)
app.title = "Soccer Player Dashboard"

app.layout = html.Div(
    style={"maxWidth": "980px", "margin": "24px auto", "fontFamily": "Arial"},
    children=[
        html.H1("Soccer Player Dashboard", style={"textAlign": "center"}),

        html.P("Soccer player Ball Control versus Age scatter plot", style={"textAlign": "center"}),
        dcc.Graph(figure=fig_ages_scatter),
        html.P("Insight: Ball control seems to get better towards the age of 30, with it being lower at younger and higher ages", style={"textAlign": "left"}),

        html.P("Soccer player Avg Ball Control versus Age", style={"textAlign": "center"}),
        dcc.Graph(figure=fig_ages_hist),
        html.P("Insight: Ball control average also seems pretty flat with drops at the younger and older ages. There's also a small peak at 37.", style={"textAlign": "left"}),

        html.P("Soccer player Age Distribution", style={"textAlign": "center"}),
        dcc.Graph(figure=fig_age_distribution),
        html.P("Insight: The age distribution has a peak at 23. We also see a skew towards this younger age of 23.", style={"textAlign": "left"}),

    ]
)

# Run the app (uncomment to run)
app.run(debug=True)