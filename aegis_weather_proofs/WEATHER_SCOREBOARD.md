# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `36` (`25632` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `11539` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 11539 | **1.58 °C** | 1.59 °C | 1.97 °C | 1.82 °C | 1.66 °C |
| **2 m Dewpoint Temp** | 11539 | **1.93 °C** | 1.96 °C | 2.38 °C | 2.44 °C | 1.77 °C |
| **Relative Humidity** | 11539 | **8.69 %** | 8.95 % | 10.31 % | 11.07 % | 8.7 % |
| **Barometric Pressure** | 11536 | **1.54 hPa** | 1.59 hPa | 2.26 hPa | 1.72 hPa | 1.46 hPa |
| **10 m Wind Speed** | 11539 | **1.45 m/s** | 1.46 m/s | 1.73 m/s | 1.56 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 2920 | **2.48 mm** | 2.39 mm | 2.5 mm | 3.02 mm | 2.76 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 6408 | 5678 | Active (`2026-12-29T06:00:00Z`) | **1.36** / 1.73 / 1.57 / 1.47 °C | **1.82** / 2.05 / 2.26 / 2.23 mm | **1.29** / 1.55 / 1.4 / 1.48 m/s |
| **3-Day (+72h)** | 6408 | 4261 | Active (`2026-12-29T06:00:00Z`) | **1.63** / 2.05 / 1.84 / 1.64 °C | **2.98** / 2.73 / 3.71 / 3.35 mm | **1.48** / 1.8 / 1.59 / 1.6 m/s |
| **7-Day (+168h)** | 6408 | 1600 | Active (`2026-12-29T06:00:00Z`) | **2.24** / 2.56 / 2.66 / 2.41 °C | **3.5** / 3.46 / 3.89 / 3.08 mm | **1.92** / 2.22 / 2.03 / 1.9 m/s |
| **14-Day (+336h)** | 6408 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

