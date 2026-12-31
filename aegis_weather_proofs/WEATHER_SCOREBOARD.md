# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `43` (`30616` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `15754` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 15754 | **1.63 °C** | 1.65 °C | 2.03 °C | 1.85 °C | 1.71 °C |
| **2 m Dewpoint Temp** | 15754 | **1.94 °C** | 1.98 °C | 2.36 °C | 2.47 °C | 1.82 °C |
| **Relative Humidity** | 15754 | **8.68 %** | 8.99 % | 10.22 % | 11.21 % | 8.87 % |
| **Barometric Pressure** | 15748 | **1.59 hPa** | 1.66 hPa | 2.39 hPa | 1.78 hPa | 1.58 hPa |
| **10 m Wind Speed** | 15754 | **1.43 m/s** | 1.44 m/s | 1.71 m/s | 1.55 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 3976 | **2.29 mm** | 2.22 mm | 2.38 mm | 2.75 mm | 2.56 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 7654 | 7083 | Active (`2026-12-31T06:00:00Z`) | **1.36** / 1.73 / 1.57 / 1.47 °C | **1.74** / 1.94 / 2.19 / 2.12 mm | **1.27** / 1.53 / 1.39 / 1.47 m/s |
| **3-Day (+72h)** | 7654 | 5666 | Active (`2026-12-31T06:00:00Z`) | **1.63** / 2.09 / 1.82 / 1.64 °C | **2.61** / 2.49 / 3.15 / 2.95 mm | **1.45** / 1.76 / 1.56 / 1.59 m/s |
| **7-Day (+168h)** | 7654 | 3005 | Active (`2026-12-31T06:00:00Z`) | **2.25** / 2.63 / 2.55 / 2.41 °C | **2.98** / 3.2 / 3.32 / 2.86 mm | **1.77** / 2.05 / 1.9 / 1.87 m/s |
| **14-Day (+336h)** | 7654 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

