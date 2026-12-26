# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `24` (`17088` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `6205` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 6205 | **1.47 °C** | 1.49 °C | 1.86 °C | 1.66 °C | 1.54 °C |
| **2 m Dewpoint Temp** | 6205 | **1.76 °C** | 1.78 °C | 2.22 °C | 2.22 °C | 1.61 °C |
| **Relative Humidity** | 6205 | **8.23 %** | 8.41 % | 10.14 % | 10.41 % | 8.2 % |
| **Barometric Pressure** | 6204 | **1.27 hPa** | 1.31 hPa | 2.0 hPa | 1.3 hPa | 1.1 hPa |
| **10 m Wind Speed** | 6205 | **1.37 m/s** | 1.38 m/s | 1.66 m/s | 1.49 m/s | 1.54 m/s |
| **24h Rain-Gauge Depth** | 1573 | **2.56 mm** | 2.51 mm | 2.53 mm | 3.37 mm | 3.19 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 4272 | 3722 | Active (`2026-12-26T12:00:00Z`) | **1.37** / 1.75 / 1.56 / 1.48 °C | **1.99** / 2.19 / 2.49 / 2.51 mm | **1.3** / 1.56 / 1.41 / 1.48 m/s |
| **3-Day (+72h)** | 4272 | 2483 | Active (`2026-12-26T12:00:00Z`) | **1.62** / 2.04 / 1.82 / 1.63 °C | **3.43** / 3.04 / 4.69 / 4.22 mm | **1.49** / 1.8 / 1.62 / 1.62 m/s |
| **7-Day (+168h)** | 4272 | 0 | Maturing `2026-12-27T06:00:00Z` | Pending | Pending | Pending |
| **14-Day (+336h)** | 4272 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

