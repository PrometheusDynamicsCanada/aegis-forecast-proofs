# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `46` (`32752` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `16870` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 16870 | **1.64 °C** | 1.66 °C | 2.05 °C | 1.85 °C | 1.71 °C |
| **2 m Dewpoint Temp** | 16870 | **1.95 °C** | 1.99 °C | 2.37 °C | 2.49 °C | 1.82 °C |
| **Relative Humidity** | 16870 | **8.7 %** | 9.0 % | 10.27 % | 11.21 % | 8.91 % |
| **Barometric Pressure** | 16861 | **1.61 hPa** | 1.67 hPa | 2.39 hPa | 1.79 hPa | 1.6 hPa |
| **10 m Wind Speed** | 16870 | **1.43 m/s** | 1.44 m/s | 1.72 m/s | 1.54 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 4270 | **2.23 mm** | 2.16 mm | 2.31 mm | 2.69 mm | 2.53 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 8188 | 7455 | Active (`2026-12-31T18:00:00Z`) | **1.36** / 1.73 / 1.56 / 1.46 °C | **1.73** / 1.9 / 2.2 / 2.07 mm | **1.27** / 1.53 / 1.39 / 1.47 m/s |
| **3-Day (+72h)** | 8188 | 6038 | Active (`2026-12-31T18:00:00Z`) | **1.63** / 2.09 / 1.82 / 1.63 °C | **2.52** / 2.43 / 3.04 / 2.86 mm | **1.45** / 1.77 / 1.55 / 1.58 m/s |
| **7-Day (+168h)** | 8188 | 3377 | Active (`2026-12-31T18:00:00Z`) | **2.28** / 2.68 / 2.54 / 2.41 °C | **2.8** / 3.01 / 3.13 / 2.94 mm | **1.76** / 2.05 / 1.89 / 1.88 m/s |
| **14-Day (+336h)** | 8188 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

