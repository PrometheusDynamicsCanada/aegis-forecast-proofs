# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `32` (`22784` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `9940` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 9940 | **1.54 °C** | 1.56 °C | 1.95 °C | 1.77 °C | 1.62 °C |
| **2 m Dewpoint Temp** | 9940 | **1.91 °C** | 1.94 °C | 2.39 °C | 2.39 °C | 1.75 °C |
| **Relative Humidity** | 9940 | **8.68 %** | 8.92 % | 10.38 % | 10.97 % | 8.63 % |
| **Barometric Pressure** | 9937 | **1.48 hPa** | 1.52 hPa | 2.15 hPa | 1.62 hPa | 1.35 hPa |
| **10 m Wind Speed** | 9940 | **1.43 m/s** | 1.44 m/s | 1.72 m/s | 1.54 m/s | 1.57 m/s |
| **24h Rain-Gauge Depth** | 2515 | **2.29 mm** | 2.24 mm | 2.27 mm | 2.91 mm | 2.66 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 5696 | 5145 | Active (`2026-12-28T18:00:00Z`) | **1.35** / 1.72 / 1.57 / 1.47 °C | **1.78** / 1.98 / 2.2 / 2.2 mm | **1.29** / 1.55 / 1.4 / 1.48 m/s |
| **3-Day (+72h)** | 5696 | 3728 | Active (`2026-12-28T18:00:00Z`) | **1.63** / 2.05 / 1.83 / 1.64 °C | **2.94** / 2.62 / 3.9 / 3.44 mm | **1.49** / 1.81 / 1.6 / 1.61 m/s |
| **7-Day (+168h)** | 5696 | 1067 | Active (`2026-12-28T18:00:00Z`) | **2.15** / 2.66 / 2.5 / 2.3 °C | **2.44** / 2.44 / 2.84 / 2.12 mm | **1.87** / 2.21 / 1.97 / 1.88 m/s |
| **14-Day (+336h)** | 5696 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

