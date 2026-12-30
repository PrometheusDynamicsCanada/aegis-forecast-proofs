# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `40` (`28480` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `14203` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 14203 | **1.61 °C** | 1.62 °C | 1.99 °C | 1.84 °C | 1.69 °C |
| **2 m Dewpoint Temp** | 14203 | **1.94 °C** | 1.98 °C | 2.36 °C | 2.48 °C | 1.81 °C |
| **Relative Humidity** | 14203 | **8.69 %** | 8.98 % | 10.21 % | 11.2 % | 8.77 % |
| **Barometric Pressure** | 14200 | **1.59 hPa** | 1.64 hPa | 2.37 hPa | 1.77 hPa | 1.55 hPa |
| **10 m Wind Speed** | 14203 | **1.43 m/s** | 1.45 m/s | 1.71 m/s | 1.55 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 3595 | **2.37 mm** | 2.27 mm | 2.43 mm | 2.85 mm | 2.66 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 7120 | 6566 | Active (`2026-12-30T12:00:00Z`) | **1.36** / 1.73 / 1.56 / 1.46 °C | **1.76** / 1.98 / 2.21 / 2.17 mm | **1.27** / 1.53 / 1.39 / 1.48 m/s |
| **3-Day (+72h)** | 7120 | 5149 | Active (`2026-12-30T12:00:00Z`) | **1.62** / 2.06 / 1.83 / 1.64 °C | **2.72** / 2.58 / 3.29 / 3.06 mm | **1.46** / 1.77 / 1.57 / 1.59 m/s |
| **7-Day (+168h)** | 7120 | 2488 | Active (`2026-12-30T12:00:00Z`) | **2.23** / 2.53 / 2.62 / 2.39 °C | **3.23** / 3.31 / 3.59 / 3.14 mm | **1.82** / 2.09 / 1.95 / 1.87 m/s |
| **14-Day (+336h)** | 7120 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

