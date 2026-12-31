# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `44` (`31328` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `16333` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 16333 | **1.64 °C** | 1.65 °C | 2.04 °C | 1.85 °C | 1.71 °C |
| **2 m Dewpoint Temp** | 16333 | **1.95 °C** | 1.98 °C | 2.37 °C | 2.47 °C | 1.82 °C |
| **Relative Humidity** | 16333 | **8.7 %** | 9.01 % | 10.25 % | 11.21 % | 8.89 % |
| **Barometric Pressure** | 16324 | **1.6 hPa** | 1.66 hPa | 2.39 hPa | 1.79 hPa | 1.6 hPa |
| **10 m Wind Speed** | 16333 | **1.43 m/s** | 1.45 m/s | 1.72 m/s | 1.54 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 4135 | **2.26 mm** | 2.19 mm | 2.35 mm | 2.71 mm | 2.55 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 7832 | 7276 | Active (`2026-12-31T12:00:00Z`) | **1.36** / 1.73 / 1.57 / 1.46 °C | **1.73** / 1.93 / 2.18 / 2.09 mm | **1.27** / 1.53 / 1.39 / 1.47 m/s |
| **3-Day (+72h)** | 7832 | 5859 | Active (`2026-12-31T12:00:00Z`) | **1.64** / 2.09 / 1.82 / 1.63 °C | **2.58** / 2.48 / 3.09 / 2.91 mm | **1.45** / 1.77 / 1.55 / 1.58 m/s |
| **7-Day (+168h)** | 7832 | 3198 | Active (`2026-12-31T12:00:00Z`) | **2.26** / 2.66 / 2.53 / 2.41 °C | **2.89** / 3.1 / 3.21 / 2.92 mm | **1.77** / 2.05 / 1.89 / 1.87 m/s |
| **14-Day (+336h)** | 7832 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

