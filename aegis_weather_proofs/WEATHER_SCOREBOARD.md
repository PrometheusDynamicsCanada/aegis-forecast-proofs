# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `34` (`24208` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `11005` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 11005 | **1.56 °C** | 1.58 °C | 1.95 °C | 1.8 °C | 1.64 °C |
| **2 m Dewpoint Temp** | 11005 | **1.93 °C** | 1.96 °C | 2.38 °C | 2.43 °C | 1.76 °C |
| **Relative Humidity** | 11005 | **8.73 %** | 8.97 % | 10.35 % | 11.09 % | 8.71 % |
| **Barometric Pressure** | 11002 | **1.53 hPa** | 1.57 hPa | 2.22 hPa | 1.7 hPa | 1.44 hPa |
| **10 m Wind Speed** | 11005 | **1.44 m/s** | 1.45 m/s | 1.73 m/s | 1.55 m/s | 1.58 m/s |
| **24h Rain-Gauge Depth** | 2785 | **2.43 mm** | 2.36 mm | 2.44 mm | 3.0 mm | 2.7 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 6052 | 5500 | Active (`2026-12-29T00:00:00Z`) | **1.35** / 1.72 / 1.57 / 1.47 °C | **1.81** / 2.03 / 2.26 / 2.21 mm | **1.29** / 1.55 / 1.4 / 1.48 m/s |
| **3-Day (+72h)** | 6052 | 4083 | Active (`2026-12-29T00:00:00Z`) | **1.63** / 2.05 / 1.84 / 1.64 °C | **3.01** / 2.73 / 3.81 / 3.34 mm | **1.48** / 1.8 / 1.59 / 1.6 m/s |
| **7-Day (+168h)** | 6052 | 1422 | Active (`2026-12-29T00:00:00Z`) | **2.2** / 2.57 / 2.6 / 2.35 °C | **3.21** / 3.19 / 3.57 / 2.76 mm | **1.91** / 2.23 / 2.0 / 1.88 m/s |
| **14-Day (+336h)** | 6052 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

