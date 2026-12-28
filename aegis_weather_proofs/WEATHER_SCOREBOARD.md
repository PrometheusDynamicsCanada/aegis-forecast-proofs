# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `31` (`22072` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `9403` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 9403 | **1.53 °C** | 1.55 °C | 1.95 °C | 1.74 °C | 1.61 °C |
| **2 m Dewpoint Temp** | 9403 | **1.9 °C** | 1.93 °C | 2.39 °C | 2.37 °C | 1.73 °C |
| **Relative Humidity** | 9403 | **8.66 %** | 8.91 % | 10.41 % | 10.92 % | 8.6 % |
| **Barometric Pressure** | 9400 | **1.43 hPa** | 1.48 hPa | 2.1 hPa | 1.57 hPa | 1.3 hPa |
| **10 m Wind Speed** | 9403 | **1.41 m/s** | 1.42 m/s | 1.7 m/s | 1.52 m/s | 1.56 m/s |
| **24h Rain-Gauge Depth** | 2380 | **2.25 mm** | 2.22 mm | 2.23 mm | 2.91 mm | 2.68 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 5518 | 4966 | Active (`2026-12-28T06:00:00Z`) | **1.36** / 1.73 / 1.57 / 1.47 °C | **1.77** / 1.96 / 2.2 / 2.23 mm | **1.28** / 1.55 / 1.4 / 1.47 m/s |
| **3-Day (+72h)** | 5518 | 3549 | Active (`2026-12-28T06:00:00Z`) | **1.63** / 2.05 / 1.81 / 1.64 °C | **2.9** / 2.59 / 3.92 / 3.5 mm | **1.49** / 1.8 / 1.6 / 1.61 m/s |
| **7-Day (+168h)** | 5518 | 888 | Active (`2026-12-28T06:00:00Z`) | **2.11** / 2.76 / 2.37 / 2.26 °C | **2.31** / 2.29 / 2.81 / 1.93 mm | **1.79** / 2.15 / 1.89 / 1.84 m/s |
| **14-Day (+336h)** | 5518 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

