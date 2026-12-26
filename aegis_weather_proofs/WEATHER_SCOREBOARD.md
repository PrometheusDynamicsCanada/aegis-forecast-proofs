# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `25` (`17800` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `6561` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 6561 | **1.46 °C** | 1.48 °C | 1.87 °C | 1.65 °C | 1.53 °C |
| **2 m Dewpoint Temp** | 6561 | **1.77 °C** | 1.8 °C | 2.24 °C | 2.24 °C | 1.62 °C |
| **Relative Humidity** | 6561 | **8.24 %** | 8.43 % | 10.14 % | 10.44 % | 8.19 % |
| **Barometric Pressure** | 6560 | **1.26 hPa** | 1.31 hPa | 2.0 hPa | 1.3 hPa | 1.1 hPa |
| **10 m Wind Speed** | 6561 | **1.38 m/s** | 1.39 m/s | 1.67 m/s | 1.49 m/s | 1.55 m/s |
| **24h Rain-Gauge Depth** | 1663 | **2.51 mm** | 2.45 mm | 2.46 mm | 3.29 mm | 3.11 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 4450 | 3900 | Active (`2026-12-26T18:00:00Z`) | **1.36** / 1.75 / 1.56 / 1.47 °C | **1.96** / 2.15 / 2.45 / 2.46 mm | **1.3** / 1.57 / 1.41 / 1.49 m/s |
| **3-Day (+72h)** | 4450 | 2661 | Active (`2026-12-26T18:00:00Z`) | **1.61** / 2.04 / 1.8 / 1.62 °C | **3.31** / 2.93 / 4.52 / 4.05 mm | **1.49** / 1.81 / 1.61 / 1.64 m/s |
| **7-Day (+168h)** | 4450 | 0 | Maturing `2026-12-27T06:00:00Z` | Pending | Pending | Pending |
| **14-Day (+336h)** | 4450 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

