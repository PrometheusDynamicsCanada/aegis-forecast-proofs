# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `23` (`16376` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `5851` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 5851 | **1.46 °C** | 1.48 °C | 1.86 °C | 1.65 °C | 1.54 °C |
| **2 m Dewpoint Temp** | 5851 | **1.74 °C** | 1.76 °C | 2.21 °C | 2.21 °C | 1.6 °C |
| **Relative Humidity** | 5851 | **8.17 %** | 8.36 % | 10.07 % | 10.38 % | 8.19 % |
| **Barometric Pressure** | 5850 | **1.27 hPa** | 1.31 hPa | 1.99 hPa | 1.31 hPa | 1.1 hPa |
| **10 m Wind Speed** | 5851 | **1.37 m/s** | 1.38 m/s | 1.66 m/s | 1.49 m/s | 1.54 m/s |
| **24h Rain-Gauge Depth** | 1483 | **2.6 mm** | 2.55 mm | 2.58 mm | 3.45 mm | 3.28 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 4094 | 3545 | Active (`2026-12-26T12:00:00Z`) | **1.36** / 1.74 / 1.55 / 1.48 °C | **2.01** / 2.22 / 2.54 / 2.54 mm | **1.3** / 1.56 / 1.41 / 1.48 m/s |
| **3-Day (+72h)** | 4094 | 2306 | Active (`2026-12-26T12:00:00Z`) | **1.62** / 2.05 / 1.81 / 1.63 °C | **3.51** / 3.14 / 4.86 / 4.41 mm | **1.49** / 1.81 / 1.62 / 1.63 m/s |
| **7-Day (+168h)** | 4094 | 0 | Maturing `2026-12-27T06:00:00Z` | Pending | Pending | Pending |
| **14-Day (+336h)** | 4094 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

