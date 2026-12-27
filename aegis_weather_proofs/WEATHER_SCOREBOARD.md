# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `26` (`18512` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `6823` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 6823 | **1.47 °C** | 1.49 °C | 1.87 °C | 1.66 °C | 1.53 °C |
| **2 m Dewpoint Temp** | 6823 | **1.78 °C** | 1.81 °C | 2.25 °C | 2.25 °C | 1.63 °C |
| **Relative Humidity** | 6823 | **8.26 %** | 8.48 % | 10.15 % | 10.5 % | 8.22 % |
| **Barometric Pressure** | 6820 | **1.25 hPa** | 1.3 hPa | 1.99 hPa | 1.3 hPa | 1.11 hPa |
| **10 m Wind Speed** | 6823 | **1.38 m/s** | 1.39 m/s | 1.67 m/s | 1.49 m/s | 1.55 m/s |
| **24h Rain-Gauge Depth** | 1727 | **2.44 mm** | 2.38 mm | 2.39 mm | 3.21 mm | 3.06 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 4628 | 4031 | Active (`2026-12-27T00:00:00Z`) | **1.37** / 1.75 / 1.56 / 1.47 °C | **1.91** / 2.09 / 2.4 / 2.43 mm | **1.3** / 1.57 / 1.41 / 1.49 m/s |
| **3-Day (+72h)** | 4628 | 2792 | Active (`2026-12-27T00:00:00Z`) | **1.62** / 2.05 / 1.8 / 1.62 °C | **3.19** / 2.82 / 4.39 / 3.97 mm | **1.49** / 1.81 / 1.61 / 1.64 m/s |
| **7-Day (+168h)** | 4628 | 0 | Maturing `2026-12-27T06:00:00Z` | Pending | Pending | Pending |
| **14-Day (+336h)** | 4628 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

