# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `42` (`29904` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `14743` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 14743 | **1.61 °C** | 1.63 °C | 2.0 °C | 1.84 °C | 1.69 °C |
| **2 m Dewpoint Temp** | 14743 | **1.94 °C** | 1.98 °C | 2.36 °C | 2.48 °C | 1.81 °C |
| **Relative Humidity** | 14743 | **8.67 %** | 8.97 % | 10.2 % | 11.19 % | 8.77 % |
| **Barometric Pressure** | 14740 | **1.6 hPa** | 1.66 hPa | 2.38 hPa | 1.78 hPa | 1.57 hPa |
| **10 m Wind Speed** | 14743 | **1.43 m/s** | 1.45 m/s | 1.71 m/s | 1.55 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 3730 | **2.34 mm** | 2.26 mm | 2.43 mm | 2.81 mm | 2.63 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 7476 | 6746 | Active (`2026-12-31T00:00:00Z`) | **1.35** / 1.72 / 1.56 / 1.46 °C | **1.77** / 1.97 / 2.22 / 2.17 mm | **1.27** / 1.53 / 1.39 / 1.48 m/s |
| **3-Day (+72h)** | 7476 | 5329 | Active (`2026-12-31T00:00:00Z`) | **1.62** / 2.07 / 1.82 / 1.64 °C | **2.68** / 2.55 / 3.24 / 3.02 mm | **1.45** / 1.76 / 1.56 / 1.59 m/s |
| **7-Day (+168h)** | 7476 | 2668 | Active (`2026-12-31T00:00:00Z`) | **2.24** / 2.56 / 2.6 / 2.4 °C | **3.1** / 3.32 / 3.45 / 3.05 mm | **1.81** / 2.08 / 1.93 / 1.87 m/s |
| **14-Day (+336h)** | 7476 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

