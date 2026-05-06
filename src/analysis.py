import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def load_data():
    df = pd.read_csv("data/covid_19_clean_complete.csv")
    df.columns = df.columns.str.strip()
    print(f"✅ Data loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"\n📊 Columns: {list(df.columns)}")
    return df

def clean_data(df):
    df = df.copy()
    df['Date'] = pd.to_datetime(df['Date'])
    numeric_cols = ['Confirmed', 'Deaths', 'Recovered', 'Active']
    df[numeric_cols] = df[numeric_cols].fillna(0)
    print(f"✅ Data cleaned!")
    return df

def plot_global_trend(df):
    global_trend = df.groupby('Date')[['Confirmed', 'Deaths', 'Recovered']].sum()
    plt.figure(figsize=(14, 6))
    plt.plot(global_trend.index, global_trend['Confirmed'], label='Confirmed', color='steelblue')
    plt.plot(global_trend.index, global_trend['Deaths'], label='Deaths', color='tomato')
    plt.plot(global_trend.index, global_trend['Recovered'], label='Recovered', color='green')
    plt.title('Global COVID-19 Trend')
    plt.xlabel('Date')
    plt.ylabel('Count')
    plt.legend()
    plt.tight_layout()
    plt.savefig('outputs/global_trend.png')
    plt.show()
    print("✅ Global trend plot saved!")

def plot_top_countries(df):
    latest = df[df['Date'] == df['Date'].max()]
    top = latest.groupby('Country/Region')['Confirmed'].sum().nlargest(10)
    plt.figure(figsize=(12, 5))
    sns.barplot(x=top.values, y=top.index, palette='Reds_r')
    plt.title('Top 10 Countries by Confirmed Cases')
    plt.xlabel('Confirmed Cases')
    plt.tight_layout()
    plt.savefig('outputs/top_countries.png')
    plt.show()
    print("✅ Top countries plot saved!")

def plot_death_rate(df):
    latest = df[df['Date'] == df['Date'].max()]
    country_data = latest.groupby('Country/Region')[['Confirmed', 'Deaths']].sum()
    country_data = country_data[country_data['Confirmed'] > 1000]
    country_data['Death_Rate'] = (country_data['Deaths'] / country_data['Confirmed']) * 100
    top_death = country_data['Death_Rate'].nlargest(10)
    plt.figure(figsize=(12, 5))
    sns.barplot(x=top_death.values, y=top_death.index, palette='OrRd')
    plt.title('Top 10 Countries by Death Rate (%)')
    plt.xlabel('Death Rate (%)')
    plt.tight_layout()
    plt.savefig('outputs/death_rate.png')
    plt.show()
    print("✅ Death rate plot saved!")

def plot_recovery_rate(df):
    latest = df[df['Date'] == df['Date'].max()]
    country_data = latest.groupby('Country/Region')[['Confirmed', 'Recovered']].sum()
    country_data = country_data[country_data['Confirmed'] > 1000]
    country_data['Recovery_Rate'] = (country_data['Recovered'] / country_data['Confirmed']) * 100
    top_recovery = country_data['Recovery_Rate'].nlargest(10)
    plt.figure(figsize=(12, 5))
    sns.barplot(x=top_recovery.values, y=top_recovery.index, palette='Greens_r')
    plt.title('Top 10 Countries by Recovery Rate (%)')
    plt.xlabel('Recovery Rate (%)')
    plt.tight_layout()
    plt.savefig('outputs/recovery_rate.png')
    plt.show()
    print("✅ Recovery rate plot saved!")