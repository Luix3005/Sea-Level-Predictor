import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

df = pd.read_csv('epa-sea-level.csv')


def draw_plot():
    plt.figure(figsize=(12, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Primeira regressão linear com todos os dados
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    # Valores para a linha: anos de 1880 até 2050
    years_all = pd.Series(range(df['Year'].min(), 2051))
    sea_level_pred_all = res_all.intercept + res_all.slope * years_all
    plt.plot(years_all, sea_level_pred_all, 'r', label='Fit all data')

    # Segunda regressão linear de 2000 até o fim
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'],
                            df_recent['CSIRO Adjusted Sea Level'])
    years_recent = pd.Series(range(2000, 2051))
    sea_level_pred_recent = res_recent.intercept + res_recent.slope * years_recent
    plt.plot(years_recent, sea_level_pred_recent, 'g', label='Fit from 2000')

    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()

    plt.tight_layout()
    plt.savefig('sea_level_plot.png')
    return plt.gcf()
