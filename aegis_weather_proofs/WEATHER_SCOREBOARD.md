# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `39` (`27768` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `13672` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 13672 | **1.6 °C** | 1.62 °C | 1.98 °C | 1.85 °C | 1.69 °C |
| **2 m Dewpoint Temp** | 13672 | **1.95 °C** | 1.98 °C | 2.36 °C | 2.48 °C | 1.81 °C |
| **Relative Humidity** | 13672 | **8.7 %** | 8.99 % | 10.2 % | 11.21 % | 8.74 % |
| **Barometric Pressure** | 13669 | **1.59 hPa** | 1.63 hPa | 2.35 hPa | 1.78 hPa | 1.52 hPa |
| **10 m Wind Speed** | 13672 | **1.44 m/s** | 1.45 m/s | 1.72 m/s | 1.55 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 3460 | **2.39 mm** | 2.29 mm | 2.42 mm | 2.89 mm | 2.68 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 6942 | 6389 | Active (`2026-12-30T06:00:00Z`) | **1.36** / 1.73 / 1.57 / 1.47 °C | **1.76** / 1.98 / 2.22 / 2.18 mm | **1.28** / 1.53 / 1.39 / 1.48 m/s |
| **3-Day (+72h)** | 6942 | 4972 | Active (`2026-12-30T06:00:00Z`) | **1.62** / 2.07 / 1.83 / 1.64 °C | **2.76** / 2.59 / 3.35 / 3.1 mm | **1.46** / 1.77 / 1.57 / 1.6 m/s |
| **7-Day (+168h)** | 6942 | 2311 | Active (`2026-12-30T06:00:00Z`) | **2.25** / 2.53 / 2.65 / 2.41 °C | **3.34** / 3.29 / 3.77 / 3.16 mm | **1.84** / 2.12 / 1.96 / 1.86 m/s |
| **14-Day (+336h)** | 6942 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

