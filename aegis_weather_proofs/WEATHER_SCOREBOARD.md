# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `27` (`19224` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `7448` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 7448 | **1.5 °C** | 1.52 °C | 1.92 °C | 1.69 °C | 1.56 °C |
| **2 m Dewpoint Temp** | 7448 | **1.83 °C** | 1.86 °C | 2.32 °C | 2.29 °C | 1.66 °C |
| **Relative Humidity** | 7448 | **8.42 %** | 8.65 % | 10.25 % | 10.62 % | 8.37 % |
| **Barometric Pressure** | 7445 | **1.3 hPa** | 1.35 hPa | 2.03 hPa | 1.37 hPa | 1.14 hPa |
| **10 m Wind Speed** | 7448 | **1.39 m/s** | 1.4 m/s | 1.68 m/s | 1.5 m/s | 1.55 m/s |
| **24h Rain-Gauge Depth** | 1888 | **2.39 mm** | 2.35 mm | 2.37 mm | 3.13 mm | 2.99 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 4806 | 4255 | Active (`2026-12-27T06:00:00Z`) | **1.38** / 1.75 / 1.58 / 1.48 °C | **1.91** / 2.08 / 2.37 / 2.4 mm | **1.3** / 1.57 / 1.41 / 1.48 m/s |
| **3-Day (+72h)** | 4806 | 3016 | Active (`2026-12-27T06:00:00Z`) | **1.63** / 2.06 / 1.81 / 1.63 °C | **3.1** / 2.76 / 4.22 / 3.89 mm | **1.5** / 1.81 / 1.61 / 1.63 m/s |
| **7-Day (+168h)** | 4806 | 177 | Active (`2026-12-27T06:00:00Z`) | **2.41** / 3.76 / 2.43 / 2.25 °C | **1.92** / 2.57 / 2.83 / 2.0 mm | **1.89** / 2.17 / 2.02 / 1.94 m/s |
| **14-Day (+336h)** | 4806 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

