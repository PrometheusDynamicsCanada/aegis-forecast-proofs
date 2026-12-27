# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `30` (`21360` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `8516` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 8516 | **1.52 °C** | 1.53 °C | 1.94 °C | 1.71 °C | 1.58 °C |
| **2 m Dewpoint Temp** | 8516 | **1.87 °C** | 1.9 °C | 2.37 °C | 2.33 °C | 1.7 °C |
| **Relative Humidity** | 8516 | **8.57 %** | 8.81 % | 10.39 % | 10.79 % | 8.53 % |
| **Barometric Pressure** | 8513 | **1.37 hPa** | 1.42 hPa | 2.07 hPa | 1.48 hPa | 1.22 hPa |
| **10 m Wind Speed** | 8516 | **1.4 m/s** | 1.41 m/s | 1.69 m/s | 1.5 m/s | 1.55 m/s |
| **24h Rain-Gauge Depth** | 2155 | **2.27 mm** | 2.24 mm | 2.26 mm | 2.96 mm | 2.8 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 5340 | 4611 | Active (`2026-12-27T18:00:00Z`) | **1.37** / 1.74 / 1.58 / 1.47 °C | **1.84** / 2.0 / 2.3 / 2.32 mm | **1.29** / 1.56 / 1.4 / 1.48 m/s |
| **3-Day (+72h)** | 5340 | 3372 | Active (`2026-12-27T18:00:00Z`) | **1.62** / 2.05 / 1.81 / 1.63 °C | **2.93** / 2.61 / 3.98 / 3.6 mm | **1.49** / 1.81 / 1.6 / 1.61 m/s |
| **7-Day (+168h)** | 5340 | 533 | Active (`2026-12-27T18:00:00Z`) | **2.15** / 3.05 / 2.25 / 2.19 °C | **1.89** / 2.36 / 2.17 / 1.78 mm | **1.74** / 2.16 / 1.78 / 1.84 m/s |
| **14-Day (+336h)** | 5340 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

