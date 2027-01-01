# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `47` (`33464` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `17749` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 17749 | **1.65 °C** | 1.66 °C | 2.06 °C | 1.86 °C | 1.72 °C |
| **2 m Dewpoint Temp** | 17749 | **1.95 °C** | 1.99 °C | 2.37 °C | 2.49 °C | 1.82 °C |
| **Relative Humidity** | 17749 | **8.72 %** | 9.04 % | 10.31 % | 11.22 % | 8.93 % |
| **Barometric Pressure** | 17740 | **1.61 hPa** | 1.67 hPa | 2.38 hPa | 1.8 hPa | 1.6 hPa |
| **10 m Wind Speed** | 17749 | **1.43 m/s** | 1.44 m/s | 1.72 m/s | 1.54 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 4495 | **2.16 mm** | 2.1 mm | 2.24 mm | 2.63 mm | 2.51 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 8366 | 7807 | Active (`2027-01-01T06:00:00Z`) | **1.37** / 1.73 / 1.58 / 1.47 °C | **1.69** / 1.85 / 2.17 / 2.06 mm | **1.26** / 1.53 / 1.38 / 1.47 m/s |
| **3-Day (+72h)** | 8366 | 6390 | Active (`2027-01-01T06:00:00Z`) | **1.64** / 2.1 / 1.82 / 1.64 °C | **2.43** / 2.35 / 2.96 / 2.81 mm | **1.45** / 1.77 / 1.54 / 1.58 m/s |
| **7-Day (+168h)** | 8366 | 3552 | Active (`2027-01-01T06:00:00Z`) | **2.29** / 2.71 / 2.55 / 2.41 °C | **2.71** / 2.91 / 3.06 / 2.94 mm | **1.76** / 2.06 / 1.88 / 1.88 m/s |
| **14-Day (+336h)** | 8366 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

