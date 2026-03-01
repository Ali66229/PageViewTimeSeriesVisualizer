# medical_data_visualizer.py

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1️⃣ Import the data
df = pd.read_csv("medical_examination.csv")

# 2️⃣ Add 'overweight' column
# BMI = weight / (height in meters)^2
df['BMI'] = df['weight'] / ((df['height'] / 100) ** 2)
df['overweight'] = (df['BMI'] > 25).astype(int)
df.drop(columns=['BMI'], inplace=True)

# 3️⃣ Normalize data: 0 = good, 1 = bad
df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
df['gluc'] = (df['gluc'] > 1).astype(int)

def draw_cat_plot():
    # 4️⃣ Create DataFrame for cat plot using pd.melt
    df_cat = pd.melt(df, 
                     id_vars=['cardio'], 
                     value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'])

    # Rename 'variable' to 'feature' for seaborn
    df_cat = df_cat.rename(columns={'variable': 'feature', 'value': 'value'})

    # 5️⃣ Draw the categorical plot
    fig = sns.catplot(
        data=df_cat,
        x='feature',
        hue='value',
        col='cardio',
        kind='count'
    )

    fig = fig.fig  # get the matplotlib figure
    return fig

def draw_heat_map():
    # 6️⃣ Clean the data
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]

    # 7️⃣ Calculate the correlation matrix
    corr = df_heat.corr()

    # 8️⃣ Generate mask for upper triangle
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 9️⃣ Set up the matplotlib figure
    fig, ax = plt.subplots(figsize=(12, 10))

    # 10️⃣ Draw the heatmap
    sns.heatmap(
        corr,
        annot=True,
        fmt=".1f",
        mask=mask,
        cmap='coolwarm',
        center=0,
        square=True,
        linewidths=0.5,
        cbar_kws={"shrink": 0.5}
    )

    return fig