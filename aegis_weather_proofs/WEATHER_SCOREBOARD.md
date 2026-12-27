# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `27` (`19224` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `6917` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 6917 | **1.47 °C** | 1.49 °C | 1.87 °C | 1.66 °C | 1.54 °C |
| **2 m Dewpoint Temp** | 6917 | **1.79 °C** | 1.81 °C | 2.25 °C | 2.25 °C | 1.63 °C |
| **Relative Humidity** | 6917 | **8.28 %** | 8.5 % | 10.14 % | 10.53 % | 8.26 % |
| **Barometric Pressure** | 6914 | **1.25 hPa** | 1.3 hPa | 1.98 hPa | 1.29 hPa | 1.11 hPa |
| **10 m Wind Speed** | 6917 | **1.38 m/s** | 1.39 m/s | 1.67 m/s | 1.49 m/s | 1.55 m/s |
| **24h Rain-Gauge Depth** | 1753 | **2.45 mm** | 2.4 mm | 2.41 mm | 3.21 mm | 3.06 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 4806 | 4078 | Active (`2026-12-27T06:00:00Z`) | **1.37** / 1.75 / 1.57 / 1.48 °C | **1.94** / 2.11 / 2.41 / 2.42 mm | **1.3** / 1.57 / 1.41 / 1.49 m/s |
| **3-Day (+72h)** | 4806 | 2839 | Active (`2026-12-27T06:00:00Z`) | **1.62** / 2.05 / 1.8 / 1.62 °C | **3.19** / 2.85 / 4.36 / 3.97 mm | **1.49** / 1.81 / 1.61 / 1.63 m/s |
| **7-Day (+168h)** | 4806 | 0 | Maturing `2026-12-27T06:00:00Z` | Pending | Pending | Pending |
| **14-Day (+336h)** | 4806 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

