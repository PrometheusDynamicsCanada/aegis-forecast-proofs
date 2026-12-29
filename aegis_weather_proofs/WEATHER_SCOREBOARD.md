# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `35` (`24920` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `11434` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 11434 | **1.57 °C** | 1.59 °C | 1.96 °C | 1.81 °C | 1.66 °C |
| **2 m Dewpoint Temp** | 11434 | **1.92 °C** | 1.96 °C | 2.38 °C | 2.43 °C | 1.77 °C |
| **Relative Humidity** | 11434 | **8.7 %** | 8.96 % | 10.33 % | 11.07 % | 8.7 % |
| **Barometric Pressure** | 11431 | **1.54 hPa** | 1.58 hPa | 2.25 hPa | 1.7 hPa | 1.45 hPa |
| **10 m Wind Speed** | 11434 | **1.45 m/s** | 1.46 m/s | 1.73 m/s | 1.56 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 2857 | **2.43 mm** | 2.35 mm | 2.43 mm | 3.0 mm | 2.71 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 6230 | 5643 | Active (`2026-12-29T06:00:00Z`) | **1.36** / 1.73 / 1.57 / 1.47 °C | **1.8** / 2.02 / 2.26 / 2.2 mm | **1.29** / 1.55 / 1.4 / 1.48 m/s |
| **3-Day (+72h)** | 6230 | 4226 | Active (`2026-12-29T06:00:00Z`) | **1.62** / 2.05 / 1.83 / 1.64 °C | **2.96** / 2.69 / 3.74 / 3.34 mm | **1.48** / 1.8 / 1.59 / 1.61 m/s |
| **7-Day (+168h)** | 6230 | 1565 | Active (`2026-12-29T06:00:00Z`) | **2.21** / 2.55 / 2.62 / 2.39 °C | **3.26** / 3.24 / 3.66 / 2.83 mm | **1.92** / 2.23 / 2.02 / 1.9 m/s |
| **14-Day (+336h)** | 6230 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

