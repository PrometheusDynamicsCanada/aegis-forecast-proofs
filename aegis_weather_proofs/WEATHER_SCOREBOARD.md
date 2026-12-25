# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `20` (`14240` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `4965` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 4965 | **1.45 °C** | 1.47 °C | 1.86 °C | 1.63 °C | 1.54 °C |
| **2 m Dewpoint Temp** | 4965 | **1.71 °C** | 1.72 °C | 2.16 °C | 2.18 °C | 1.59 °C |
| **Relative Humidity** | 4965 | **8.12 %** | 8.29 % | 10.04 % | 10.29 % | 8.2 % |
| **Barometric Pressure** | 4964 | **1.27 hPa** | 1.28 hPa | 1.93 hPa | 1.31 hPa | 1.1 hPa |
| **10 m Wind Speed** | 4965 | **1.37 m/s** | 1.37 m/s | 1.65 m/s | 1.48 m/s | 1.52 m/s |
| **24h Rain-Gauge Depth** | 1260 | **2.71 mm** | 2.67 mm | 2.72 mm | 3.52 mm | 3.31 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 3560 | 3191 | Active (`2026-12-25T18:00:00Z`) | **1.35** / 1.75 / 1.54 / 1.49 °C | **2.05** / 2.25 / 2.51 / 2.54 mm | **1.29** / 1.55 / 1.4 / 1.47 m/s |
| **3-Day (+72h)** | 3560 | 1774 | Active (`2026-12-25T18:00:00Z`) | **1.62** / 2.06 / 1.78 / 1.63 °C | **3.88** / 3.56 / 5.34 / 4.69 mm | **1.51** / 1.84 / 1.61 / 1.62 m/s |
| **7-Day (+168h)** | 3560 | 0 | Maturing `2026-12-27T06:00:00Z` | Pending | Pending | Pending |
| **14-Day (+336h)** | 3560 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

