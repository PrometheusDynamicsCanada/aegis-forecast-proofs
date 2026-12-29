# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `37` (`26344` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `12550` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 12550 | **1.58 °C** | 1.6 °C | 1.97 °C | 1.83 °C | 1.68 °C |
| **2 m Dewpoint Temp** | 12550 | **1.94 °C** | 1.98 °C | 2.38 °C | 2.46 °C | 1.8 °C |
| **Relative Humidity** | 12550 | **8.69 %** | 8.96 % | 10.27 % | 11.12 % | 8.72 % |
| **Barometric Pressure** | 12547 | **1.56 hPa** | 1.61 hPa | 2.31 hPa | 1.74 hPa | 1.49 hPa |
| **10 m Wind Speed** | 12550 | **1.44 m/s** | 1.45 m/s | 1.72 m/s | 1.56 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 3184 | **2.45 mm** | 2.36 mm | 2.49 mm | 2.98 mm | 2.74 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 6586 | 6015 | Active (`2026-12-29T18:00:00Z`) | **1.35** / 1.72 / 1.56 / 1.47 °C | **1.79** / 2.03 / 2.26 / 2.23 mm | **1.28** / 1.54 / 1.4 / 1.48 m/s |
| **3-Day (+72h)** | 6586 | 4598 | Active (`2026-12-29T18:00:00Z`) | **1.62** / 2.06 / 1.82 / 1.64 °C | **2.87** / 2.66 / 3.53 / 3.26 mm | **1.47** / 1.78 / 1.58 / 1.6 m/s |
| **7-Day (+168h)** | 6586 | 1937 | Active (`2026-12-29T18:00:00Z`) | **2.23** / 2.51 / 2.66 / 2.42 °C | **3.52** / 3.52 / 3.92 / 3.12 mm | **1.88** / 2.15 / 2.0 / 1.88 m/s |
| **14-Day (+336h)** | 6586 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

