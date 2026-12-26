# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `23` (`16376` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `5793` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 5793 | **1.46 °C** | 1.48 °C | 1.86 °C | 1.64 °C | 1.54 °C |
| **2 m Dewpoint Temp** | 5793 | **1.74 °C** | 1.76 °C | 2.21 °C | 2.21 °C | 1.6 °C |
| **Relative Humidity** | 5793 | **8.16 %** | 8.34 % | 10.06 % | 10.37 % | 8.18 % |
| **Barometric Pressure** | 5792 | **1.27 hPa** | 1.31 hPa | 2.0 hPa | 1.31 hPa | 1.1 hPa |
| **10 m Wind Speed** | 5793 | **1.38 m/s** | 1.39 m/s | 1.67 m/s | 1.49 m/s | 1.54 m/s |
| **24h Rain-Gauge Depth** | 1479 | **2.58 mm** | 2.53 mm | 2.56 mm | 3.43 mm | 3.26 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 4094 | 3516 | Active (`2026-12-26T06:00:00Z`) | **1.36** / 1.74 / 1.54 / 1.48 °C | **1.99** / 2.2 / 2.52 / 2.53 mm | **1.3** / 1.56 / 1.41 / 1.49 m/s |
| **3-Day (+72h)** | 4094 | 2277 | Active (`2026-12-26T06:00:00Z`) | **1.62** / 2.05 / 1.8 / 1.63 °C | **3.49** / 3.11 / 4.84 / 4.39 mm | **1.5** / 1.82 / 1.62 / 1.63 m/s |
| **7-Day (+168h)** | 4094 | 0 | Maturing `2026-12-27T06:00:00Z` | Pending | Pending | Pending |
| **14-Day (+336h)** | 4094 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

