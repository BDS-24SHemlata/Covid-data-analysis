from src.analysis import (
    load_data,
    clean_data,
    plot_global_trend,
    plot_top_countries,
    plot_death_rate,
    plot_recovery_rate
)

if __name__ == "__main__":
    df = load_data()
    df = clean_data(df)
    plot_global_trend(df)
    plot_top_countries(df)
    plot_death_rate(df)
    plot_recovery_rate(df)
    print("\n🎉 COVID-19 Analysis Complete!")