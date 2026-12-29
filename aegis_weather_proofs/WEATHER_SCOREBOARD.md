# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `36` (`25632` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `12073` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 12073 | **1.59 °C** | 1.6 °C | 1.97 °C | 1.83 °C | 1.68 °C |
| **2 m Dewpoint Temp** | 12073 | **1.94 °C** | 1.97 °C | 2.38 °C | 2.45 °C | 1.79 °C |
| **Relative Humidity** | 12073 | **8.69 %** | 8.95 % | 10.29 % | 11.08 % | 8.7 % |
| **Barometric Pressure** | 12070 | **1.56 hPa** | 1.6 hPa | 2.29 hPa | 1.74 hPa | 1.48 hPa |
| **10 m Wind Speed** | 12073 | **1.45 m/s** | 1.46 m/s | 1.73 m/s | 1.56 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 3055 | **2.49 mm** | 2.4 mm | 2.53 mm | 3.02 mm | 2.78 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 6408 | 5856 | Active (`2026-12-29T18:00:00Z`) | **1.36** / 1.73 / 1.57 / 1.47 °C | **1.81** / 2.06 / 2.27 / 2.23 mm | **1.28** / 1.54 / 1.4 / 1.48 m/s |
| **3-Day (+72h)** | 6408 | 4439 | Active (`2026-12-29T18:00:00Z`) | **1.62** / 2.06 / 1.83 / 1.64 °C | **2.95** / 2.72 / 3.62 / 3.3 mm | **1.47** / 1.79 / 1.58 / 1.61 m/s |
| **7-Day (+168h)** | 6408 | 1778 | Active (`2026-12-29T18:00:00Z`) | **2.25** / 2.54 / 2.68 / 2.45 °C | **3.61** / 3.62 / 4.04 / 3.25 mm | **1.91** / 2.18 / 2.03 / 1.9 m/s |
| **14-Day (+336h)** | 6408 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

