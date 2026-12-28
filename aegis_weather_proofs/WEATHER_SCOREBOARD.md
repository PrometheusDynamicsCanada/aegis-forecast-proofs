# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `30` (`21360` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `8872` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 8872 | **1.52 °C** | 1.53 °C | 1.95 °C | 1.71 °C | 1.59 °C |
| **2 m Dewpoint Temp** | 8872 | **1.89 °C** | 1.91 °C | 2.38 °C | 2.35 °C | 1.71 °C |
| **Relative Humidity** | 8872 | **8.59 %** | 8.83 % | 10.39 % | 10.84 % | 8.56 % |
| **Barometric Pressure** | 8869 | **1.39 hPa** | 1.44 hPa | 2.07 hPa | 1.52 hPa | 1.25 hPa |
| **10 m Wind Speed** | 8872 | **1.4 m/s** | 1.41 m/s | 1.7 m/s | 1.51 m/s | 1.56 m/s |
| **24h Rain-Gauge Depth** | 2245 | **2.25 mm** | 2.22 mm | 2.24 mm | 2.92 mm | 2.75 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 5340 | 4789 | Active (`2026-12-28T06:00:00Z`) | **1.36** / 1.73 / 1.57 / 1.47 °C | **1.81** / 1.98 / 2.24 / 2.28 mm | **1.28** / 1.55 / 1.4 / 1.47 m/s |
| **3-Day (+72h)** | 5340 | 3372 | Active (`2026-12-28T06:00:00Z`) | **1.62** / 2.05 / 1.81 / 1.63 °C | **2.93** / 2.61 / 3.98 / 3.6 mm | **1.49** / 1.81 / 1.6 / 1.61 m/s |
| **7-Day (+168h)** | 5340 | 711 | Active (`2026-12-28T06:00:00Z`) | **2.1** / 2.89 / 2.23 / 2.21 °C | **2.04** / 2.25 / 2.41 / 1.81 mm | **1.77** / 2.16 / 1.81 / 1.85 m/s |
| **14-Day (+336h)** | 5340 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

