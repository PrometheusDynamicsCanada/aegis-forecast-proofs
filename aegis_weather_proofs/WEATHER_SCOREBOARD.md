# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `33` (`23496` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `10312` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 10312 | **1.55 °C** | 1.56 °C | 1.94 °C | 1.78 °C | 1.62 °C |
| **2 m Dewpoint Temp** | 10312 | **1.92 °C** | 1.96 °C | 2.39 °C | 2.41 °C | 1.76 °C |
| **Relative Humidity** | 10312 | **8.72 %** | 8.96 % | 10.4 % | 11.04 % | 8.64 % |
| **Barometric Pressure** | 10309 | **1.51 hPa** | 1.55 hPa | 2.18 hPa | 1.66 hPa | 1.39 hPa |
| **10 m Wind Speed** | 10312 | **1.43 m/s** | 1.44 m/s | 1.72 m/s | 1.54 m/s | 1.57 m/s |
| **24h Rain-Gauge Depth** | 2617 | **2.36 mm** | 2.31 mm | 2.35 mm | 2.98 mm | 2.68 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 5874 | 5269 | Active (`2026-12-28T18:00:00Z`) | **1.35** / 1.72 / 1.57 / 1.47 °C | **1.8** / 2.01 / 2.24 / 2.18 mm | **1.29** / 1.55 / 1.4 / 1.48 m/s |
| **3-Day (+72h)** | 5874 | 3852 | Active (`2026-12-28T18:00:00Z`) | **1.63** / 2.05 / 1.83 / 1.63 °C | **3.0** / 2.68 / 3.94 / 3.44 mm | **1.49** / 1.8 / 1.6 / 1.61 m/s |
| **7-Day (+168h)** | 5874 | 1191 | Active (`2026-12-28T18:00:00Z`) | **2.17** / 2.6 / 2.55 / 2.31 °C | **2.79** / 2.78 / 3.18 / 2.39 mm | **1.9** / 2.22 / 2.0 / 1.87 m/s |
| **14-Day (+336h)** | 5874 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

