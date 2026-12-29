# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `37` (`26344` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `12604` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 12604 | **1.59 °C** | 1.6 °C | 1.97 °C | 1.83 °C | 1.68 °C |
| **2 m Dewpoint Temp** | 12604 | **1.94 °C** | 1.98 °C | 2.38 °C | 2.47 °C | 1.8 °C |
| **Relative Humidity** | 12604 | **8.69 %** | 8.96 % | 10.26 % | 11.12 % | 8.73 % |
| **Barometric Pressure** | 12601 | **1.57 hPa** | 1.62 hPa | 2.32 hPa | 1.76 hPa | 1.49 hPa |
| **10 m Wind Speed** | 12604 | **1.44 m/s** | 1.45 m/s | 1.72 m/s | 1.56 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 3190 | **2.45 mm** | 2.36 mm | 2.49 mm | 2.98 mm | 2.74 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 6586 | 6033 | Active (`2026-12-29T18:00:00Z`) | **1.35** / 1.72 / 1.56 / 1.47 °C | **1.78** / 2.03 / 2.26 / 2.23 mm | **1.28** / 1.54 / 1.4 / 1.48 m/s |
| **3-Day (+72h)** | 6586 | 4616 | Active (`2026-12-29T18:00:00Z`) | **1.62** / 2.06 / 1.82 / 1.64 °C | **2.87** / 2.65 / 3.53 / 3.25 mm | **1.47** / 1.78 / 1.58 / 1.6 m/s |
| **7-Day (+168h)** | 6586 | 1955 | Active (`2026-12-29T18:00:00Z`) | **2.24** / 2.52 / 2.67 / 2.44 °C | **3.5** / 3.51 / 3.91 / 3.11 mm | **1.88** / 2.15 / 2.01 / 1.89 m/s |
| **14-Day (+336h)** | 6586 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

