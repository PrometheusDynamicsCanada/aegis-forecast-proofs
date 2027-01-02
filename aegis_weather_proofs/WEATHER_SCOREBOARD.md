# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `49` (`34888` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `19861` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 19861 | **1.66 °C** | 1.67 °C | 2.08 °C | 1.87 °C | 1.74 °C |
| **2 m Dewpoint Temp** | 19861 | **1.95 °C** | 2.0 °C | 2.4 °C | 2.48 °C | 1.82 °C |
| **Relative Humidity** | 19861 | **8.72 %** | 9.06 % | 10.38 % | 11.2 % | 8.97 % |
| **Barometric Pressure** | 19852 | **1.68 hPa** | 1.74 hPa | 2.46 hPa | 1.85 hPa | 1.67 hPa |
| **10 m Wind Speed** | 19861 | **1.44 m/s** | 1.46 m/s | 1.74 m/s | 1.55 m/s | 1.6 m/s |
| **24h Rain-Gauge Depth** | 5029 | **2.1 mm** | 2.06 mm | 2.2 mm | 2.57 mm | 2.48 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 8722 | 8511 | Active (`2027-01-02T06:00:00Z`) | **1.37** / 1.73 / 1.58 / 1.48 °C | **1.62** / 1.78 / 2.11 / 2.04 mm | **1.27** / 1.53 / 1.38 / 1.47 m/s |
| **3-Day (+72h)** | 8722 | 7094 | Active (`2027-01-02T06:00:00Z`) | **1.64** / 2.09 / 1.83 / 1.64 °C | **2.34** / 2.31 / 2.84 / 2.76 mm | **1.45** / 1.79 / 1.54 / 1.58 m/s |
| **7-Day (+168h)** | 8722 | 4256 | Active (`2027-01-02T06:00:00Z`) | **2.28** / 2.77 / 2.52 / 2.42 °C | **2.68** / 2.85 / 3.05 / 2.88 mm | **1.77** / 2.09 / 1.88 / 1.9 m/s |
| **14-Day (+336h)** | 8722 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

