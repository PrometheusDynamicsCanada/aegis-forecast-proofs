# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `34` (`24208` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `10474` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 10474 | **1.55 °C** | 1.57 °C | 1.95 °C | 1.79 °C | 1.63 °C |
| **2 m Dewpoint Temp** | 10474 | **1.92 °C** | 1.96 °C | 2.39 °C | 2.41 °C | 1.76 °C |
| **Relative Humidity** | 10474 | **8.74 %** | 8.98 % | 10.4 % | 11.05 % | 8.69 % |
| **Barometric Pressure** | 10471 | **1.52 hPa** | 1.56 hPa | 2.19 hPa | 1.67 hPa | 1.4 hPa |
| **10 m Wind Speed** | 10474 | **1.44 m/s** | 1.45 m/s | 1.73 m/s | 1.55 m/s | 1.58 m/s |
| **24h Rain-Gauge Depth** | 2650 | **2.36 mm** | 2.3 mm | 2.35 mm | 2.98 mm | 2.67 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 6052 | 5323 | Active (`2026-12-29T00:00:00Z`) | **1.35** / 1.72 / 1.57 / 1.47 °C | **1.79** / 2.0 / 2.23 / 2.19 mm | **1.29** / 1.55 / 1.4 / 1.48 m/s |
| **3-Day (+72h)** | 6052 | 3906 | Active (`2026-12-29T00:00:00Z`) | **1.63** / 2.05 / 1.83 / 1.64 °C | **2.99** / 2.68 / 3.93 / 3.42 mm | **1.49** / 1.81 / 1.6 / 1.61 m/s |
| **7-Day (+168h)** | 6052 | 1245 | Active (`2026-12-29T00:00:00Z`) | **2.18** / 2.6 / 2.56 / 2.33 °C | **2.82** / 2.78 / 3.2 / 2.41 mm | **1.91** / 2.24 / 2.01 / 1.89 m/s |
| **14-Day (+336h)** | 6052 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

