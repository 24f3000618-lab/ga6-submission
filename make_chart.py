import altair as alt
import pandas as pd

# Data
years = [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]
sales = [100, 120, 140, 160, 180, 200, 220, 240, 260]

df = pd.DataFrame({'Year': years, 'Sales': sales})

# Chart
chart = alt.Chart(df).mark_line(point=True).encode(
    x='Year:O',
    y='Sales:Q'
).properties(
    title='Sales Over Years'
)

# Save
chart.save('/tmp/sandbox/repo/chart.html')

