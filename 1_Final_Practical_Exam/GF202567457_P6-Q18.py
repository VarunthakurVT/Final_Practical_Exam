"""Delhi air-quality forecast (Open-Meteo) - Python 3.14.7"""
import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import requests

API_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"
API_PARAMS = {
    "latitude": 28.61,
    "longitude": 77.21,
    "hourly": "pm2_5,pm10",
    "forecast_days": 2,
    "timezone": "Asia/Kolkata",
}

# Fallback data (used ONLY if the API cannot be reached)
FALLBACK_JSON = {
    "hourly": {
        "time": [
            "2026-11-28T06:00", "2026-11-28T09:00", "2026-11-28T12:00",
            "2026-11-28T15:00", "2026-11-28T18:00", "2026-11-28T21:00",
            "2026-11-29T09:00", "2026-11-29T15:00",
        ],
        "pm2_5": [142.0, 118.5, 74.2, 58.9, 96.3, 151.8, 110.4, 55.0],
        "pm10": [210.0, 180.2, 121.5, 99.0, 150.6, 230.4, 170.0, 92.3],
    }
}

# AQI bands for PM2.5 (upper edges; pd.cut uses right-closed intervals)
AQI_BINS = [0, 30, 60, 90, 120, float("inf")]
AQI_LABELS = ["Good", "Satisfactory", "Moderate", "Poor", "Very Poor"]
BAND_COLORS = ["#2e7d32", "#9ccc65", "#fdd835", "#fb8c00", "#d32f2f"]
SAFE_PM25_LIMIT = 60  # outdoor play allowed when PM2.5 <= 60


def fetch_data():
    """Task 1: call the API with timeout/error handling; fall back to sample JSON."""
    try:
        response = requests.get(API_URL, params=API_PARAMS, timeout=10)
        response.raise_for_status()          # raises HTTPError for 4xx/5xx
        payload = response.json()            # raises JSONDecodeError if body is bad
        if "hourly" not in payload:          # sanity check on structure
            raise KeyError("'hourly' missing in API response")
        print("[INFO] Live data fetched from Open-Meteo API.")
        return payload, "LIVE API"
    except (json.JSONDecodeError, KeyError) as err:       # corrupt / unexpected response
        print(f"[WARNING] Bad API response ({err}). Using fallback JSON.")
    except requests.exceptions.RequestException as err:   # timeout, connection, HTTP
        print(f"[WARNING] API unreachable ({type(err).__name__}). Using fallback JSON.")
    return FALLBACK_JSON, "FALLBACK JSON"


def build_dataframe(payload):
    """Task 2: build a datetime-indexed DataFrame and add AQI bands with pd.cut."""
    df = pd.DataFrame(payload["hourly"])
    df["time"] = pd.to_datetime(df["time"])
    df = df.set_index("time").dropna()       # drop hours with missing readings
    df["aqi_band"] = pd.cut(df["pm2_5"], bins=AQI_BINS,
                            labels=AQI_LABELS, include_lowest=True)
    return df


def analyze(df):
    """Task 3: find safe daytime hours (08-17, PM2.5<=60) and PM2.5/PM10 ratio."""
    df = df.copy()
    df["pm_ratio"] = (df["pm2_5"] / df["pm10"]).round(3)

    daytime = df.between_time("08:00", "17:00")          # hours in school window
    suitable = daytime[daytime["pm2_5"] <= SAFE_PM25_LIMIT]
    hourly_avg = df.groupby(df.index.hour)[["pm2_5", "pm10", "pm_ratio"]].mean().round(3)

    print("\n=== Full table (with AQI band and PM2.5/PM10 ratio) ===")
    print(df.to_string())
    print("\n=== Hourly averages across forecast (groupby hour) ===")
    print(hourly_avg.to_string())
    print("\n=== Hours suitable for outdoor play (08:00-17:00, PM2.5 <= 60) ===")
    print(suitable.to_string() if not suitable.empty else "None")

    overall_max = df["pm2_5"].idxmax()
    print(f"\nMax PM2.5 overall   : {df['pm2_5'].max()} at {overall_max} ({df.loc[overall_max, 'aqi_band']})")
    if not daytime.empty:
        day_max = daytime["pm2_5"].idxmax()
        day_min = daytime["pm2_5"].idxmin()
        print(f"Max PM2.5 (08-17h)  : {daytime['pm2_5'].max()} at {day_max} ({daytime.loc[day_max, 'aqi_band']})")
        print(f"Min PM2.5 (08-17h)  : {daytime['pm2_5'].min()} at {day_min} ({daytime.loc[day_min, 'aqi_band']})")
    ratio_max = df["pm_ratio"].idxmax()
    print(
        f"PM2.5/PM10 ratio    : min {df['pm_ratio'].min():.3f}, "
        f"max {df['pm_ratio'].max():.3f} (at {ratio_max}), "
        f"avg {df['pm_ratio'].mean():.3f}"
    )
    return df, suitable


def plot(df, source):
    """Task 4: plot PM2.5 and PM10 with shaded AQI bands using axhspan."""
    top = max(df["pm10"].max(), 130) * 1.12
    edges = [0, 30, 60, 90, 120, top]
    fig, ax = plt.subplots(figsize=(11, 6.2))
    for lo, hi, name, colour in zip(edges[:-1], edges[1:], AQI_LABELS, BAND_COLORS):
        ax.axhspan(lo, hi, color=colour, alpha=0.2, label=f"{name} band")
    ax.plot(df.index, df["pm2_5"], marker="o", color="navy", label="PM2.5")
    ax.plot(df.index, df["pm10"], marker="s", color="black", linestyle="--", label="PM10")
    ax.set_ylim(0, top)
    ax.set_xlabel("Date / Time (IST)")
    ax.set_ylabel("Concentration (µg/m³)")
    ax.set_title(f"Delhi PM2.5 & PM10 Forecast with AQI Bands ({source})", pad=38)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=4, fontsize=8, frameon=True)
    fig.autofmt_xdate()
    plt.tight_layout()
    out_path = Path(__file__).resolve().parent / "delhi_aqi_plot.png"
    plt.savefig(out_path, dpi=150)
    plt.show()


def main():
    payload, source = fetch_data()
    df = build_dataframe(payload)
    df, _ = analyze(df)
    plot(df, source)


if __name__ == "__main__":
    main()