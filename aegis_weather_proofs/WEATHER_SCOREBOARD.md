# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `29` (`20648` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `7985` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 7985 | **1.51 °C** | 1.52 °C | 1.94 °C | 1.7 °C | 1.57 °C |
| **2 m Dewpoint Temp** | 7985 | **1.86 °C** | 1.89 °C | 2.36 °C | 2.3 °C | 1.69 °C |
| **Relative Humidity** | 7985 | **8.5 %** | 8.73 % | 10.34 % | 10.68 % | 8.45 % |
| **Barometric Pressure** | 7982 | **1.34 hPa** | 1.4 hPa | 2.06 hPa | 1.43 hPa | 1.17 hPa |
| **10 m Wind Speed** | 7985 | **1.39 m/s** | 1.4 m/s | 1.69 m/s | 1.5 m/s | 1.55 m/s |
| **24h Rain-Gauge Depth** | 2023 | **2.33 mm** | 2.29 mm | 2.31 mm | 3.03 mm | 2.89 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 5162 | 4434 | Active (`2026-12-27T18:00:00Z`) | **1.37** / 1.74 / 1.58 / 1.47 °C | **1.88** / 2.04 / 2.34 / 2.37 mm | **1.29** / 1.56 / 1.4 / 1.48 m/s |
| **3-Day (+72h)** | 5162 | 3195 | Active (`2026-12-27T18:00:00Z`) | **1.63** / 2.06 / 1.81 / 1.63 °C | **3.01** / 2.68 / 4.09 / 3.74 mm | **1.5** / 1.81 / 1.6 / 1.62 m/s |
| **7-Day (+168h)** | 5162 | 356 | Active (`2026-12-27T18:00:00Z`) | **2.18** / 3.32 / 2.22 / 2.17 °C | **1.77** / 2.43 / 2.07 / 1.83 mm | **1.7** / 2.12 / 1.73 / 1.79 m/s |
| **14-Day (+336h)** | 5162 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

