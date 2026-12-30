# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `38` (`27056` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `13141` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 13141 | **1.59 °C** | 1.61 °C | 1.97 °C | 1.84 °C | 1.69 °C |
| **2 m Dewpoint Temp** | 13141 | **1.94 °C** | 1.98 °C | 2.37 °C | 2.47 °C | 1.8 °C |
| **Relative Humidity** | 13141 | **8.68 %** | 8.97 % | 10.23 % | 11.16 % | 8.76 % |
| **Barometric Pressure** | 13138 | **1.58 hPa** | 1.62 hPa | 2.33 hPa | 1.77 hPa | 1.5 hPa |
| **10 m Wind Speed** | 13141 | **1.44 m/s** | 1.45 m/s | 1.72 m/s | 1.56 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 3325 | **2.39 mm** | 2.29 mm | 2.42 mm | 2.91 mm | 2.69 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 6764 | 6212 | Active (`2026-12-30T06:00:00Z`) | **1.35** / 1.72 / 1.56 / 1.47 °C | **1.76** / 1.99 / 2.22 / 2.19 mm | **1.28** / 1.53 / 1.4 / 1.48 m/s |
| **3-Day (+72h)** | 6764 | 4795 | Active (`2026-12-30T06:00:00Z`) | **1.62** / 2.05 / 1.82 / 1.64 °C | **2.78** / 2.59 / 3.42 / 3.16 mm | **1.46** / 1.77 / 1.57 / 1.6 m/s |
| **7-Day (+168h)** | 6764 | 2134 | Active (`2026-12-30T06:00:00Z`) | **2.23** / 2.51 / 2.66 / 2.44 °C | **3.33** / 3.3 / 3.79 / 3.07 mm | **1.86** / 2.13 / 1.98 / 1.88 m/s |
| **14-Day (+336h)** | 6764 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

