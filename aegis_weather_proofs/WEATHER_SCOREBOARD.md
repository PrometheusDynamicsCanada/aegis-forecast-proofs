# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `47` (`33464` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `17224` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 17224 | **1.64 °C** | 1.65 °C | 2.05 °C | 1.85 °C | 1.71 °C |
| **2 m Dewpoint Temp** | 17224 | **1.95 °C** | 1.99 °C | 2.36 °C | 2.48 °C | 1.82 °C |
| **Relative Humidity** | 17224 | **8.7 %** | 9.01 % | 10.28 % | 11.21 % | 8.93 % |
| **Barometric Pressure** | 17215 | **1.6 hPa** | 1.66 hPa | 2.37 hPa | 1.78 hPa | 1.59 hPa |
| **10 m Wind Speed** | 17224 | **1.43 m/s** | 1.44 m/s | 1.72 m/s | 1.54 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 4360 | **2.2 mm** | 2.13 mm | 2.28 mm | 2.65 mm | 2.51 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 8366 | 7632 | Active (`2027-01-01T00:00:00Z`) | **1.36** / 1.73 / 1.57 / 1.47 °C | **1.71** / 1.87 / 2.17 / 2.06 mm | **1.27** / 1.53 / 1.38 / 1.47 m/s |
| **3-Day (+72h)** | 8366 | 6215 | Active (`2027-01-01T00:00:00Z`) | **1.63** / 2.09 / 1.81 / 1.63 °C | **2.47** / 2.4 / 2.98 / 2.83 mm | **1.45** / 1.77 / 1.54 / 1.58 m/s |
| **7-Day (+168h)** | 8366 | 3377 | Active (`2027-01-01T06:00:00Z`) | **2.28** / 2.68 / 2.54 / 2.41 °C | **2.8** / 3.01 / 3.13 / 2.94 mm | **1.76** / 2.05 / 1.89 / 1.88 m/s |
| **14-Day (+336h)** | 8366 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

