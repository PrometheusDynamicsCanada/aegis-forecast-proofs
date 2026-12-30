# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `39` (`27768` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `13576` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 13576 | **1.6 °C** | 1.62 °C | 1.98 °C | 1.84 °C | 1.69 °C |
| **2 m Dewpoint Temp** | 13576 | **1.95 °C** | 1.98 °C | 2.36 °C | 2.48 °C | 1.81 °C |
| **Relative Humidity** | 13576 | **8.69 %** | 8.98 % | 10.21 % | 11.2 % | 8.75 % |
| **Barometric Pressure** | 13573 | **1.59 hPa** | 1.63 hPa | 2.35 hPa | 1.77 hPa | 1.52 hPa |
| **10 m Wind Speed** | 13576 | **1.44 m/s** | 1.45 m/s | 1.72 m/s | 1.55 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 3436 | **2.41 mm** | 2.31 mm | 2.44 mm | 2.91 mm | 2.7 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 6942 | 6357 | Active (`2026-12-30T06:00:00Z`) | **1.36** / 1.73 / 1.57 / 1.47 °C | **1.77** / 1.99 / 2.23 / 2.19 mm | **1.27** / 1.53 / 1.39 / 1.48 m/s |
| **3-Day (+72h)** | 6942 | 4940 | Active (`2026-12-30T06:00:00Z`) | **1.62** / 2.07 / 1.83 / 1.64 °C | **2.78** / 2.6 / 3.36 / 3.12 mm | **1.46** / 1.77 / 1.57 / 1.6 m/s |
| **7-Day (+168h)** | 6942 | 2279 | Active (`2026-12-30T06:00:00Z`) | **2.24** / 2.52 / 2.65 / 2.42 °C | **3.38** / 3.33 / 3.82 / 3.2 mm | **1.84** / 2.11 / 1.96 / 1.86 m/s |
| **14-Day (+336h)** | 6942 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

