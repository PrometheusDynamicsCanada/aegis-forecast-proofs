# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `22` (`15664` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `5317` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 5317 | **1.44 °C** | 1.46 °C | 1.85 °C | 1.62 °C | 1.53 °C |
| **2 m Dewpoint Temp** | 5317 | **1.73 °C** | 1.74 °C | 2.18 °C | 2.19 °C | 1.59 °C |
| **Relative Humidity** | 5317 | **8.11 %** | 8.29 % | 10.03 % | 10.3 % | 8.17 % |
| **Barometric Pressure** | 5316 | **1.27 hPa** | 1.29 hPa | 1.95 hPa | 1.31 hPa | 1.1 hPa |
| **10 m Wind Speed** | 5317 | **1.38 m/s** | 1.38 m/s | 1.66 m/s | 1.49 m/s | 1.53 m/s |
| **24h Rain-Gauge Depth** | 1348 | **2.71 mm** | 2.66 mm | 2.71 mm | 3.59 mm | 3.35 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 3916 | 3367 | Active (`2026-12-25T18:00:00Z`) | **1.35** / 1.74 / 1.54 / 1.48 °C | **2.07** / 2.27 / 2.62 / 2.61 mm | **1.3** / 1.56 / 1.41 / 1.48 m/s |
| **3-Day (+72h)** | 3916 | 1950 | Active (`2026-12-25T18:00:00Z`) | **1.6** / 2.04 / 1.77 / 1.62 °C | **3.82** / 3.46 / 5.25 / 4.64 mm | **1.51** / 1.84 / 1.63 / 1.63 m/s |
| **7-Day (+168h)** | 3916 | 0 | Maturing `2026-12-27T06:00:00Z` | Pending | Pending | Pending |
| **14-Day (+336h)** | 3916 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

