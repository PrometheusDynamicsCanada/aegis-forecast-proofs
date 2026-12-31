# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `44` (`31328` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `15805` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 15805 | **1.63 °C** | 1.65 °C | 2.03 °C | 1.85 °C | 1.71 °C |
| **2 m Dewpoint Temp** | 15805 | **1.94 °C** | 1.98 °C | 2.36 °C | 2.47 °C | 1.82 °C |
| **Relative Humidity** | 15805 | **8.69 %** | 8.99 % | 10.23 % | 11.21 % | 8.88 % |
| **Barometric Pressure** | 15799 | **1.59 hPa** | 1.66 hPa | 2.39 hPa | 1.78 hPa | 1.59 hPa |
| **10 m Wind Speed** | 15805 | **1.43 m/s** | 1.45 m/s | 1.71 m/s | 1.55 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 4000 | **2.3 mm** | 2.23 mm | 2.39 mm | 2.76 mm | 2.57 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 7832 | 7100 | Active (`2026-12-31T12:00:00Z`) | **1.36** / 1.73 / 1.57 / 1.47 °C | **1.75** / 1.95 / 2.19 / 2.12 mm | **1.27** / 1.53 / 1.39 / 1.47 m/s |
| **3-Day (+72h)** | 7832 | 5683 | Active (`2026-12-31T12:00:00Z`) | **1.63** / 2.09 / 1.82 / 1.64 °C | **2.62** / 2.51 / 3.15 / 2.96 mm | **1.46** / 1.77 / 1.55 / 1.58 m/s |
| **7-Day (+168h)** | 7832 | 3022 | Active (`2026-12-31T12:00:00Z`) | **2.26** / 2.64 / 2.55 / 2.41 °C | **3.0** / 3.21 / 3.34 / 2.9 mm | **1.78** / 2.05 / 1.9 / 1.87 m/s |
| **14-Day (+336h)** | 7832 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

