# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `42` (`29904` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `15268` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 15268 | **1.62 °C** | 1.64 °C | 2.02 °C | 1.84 °C | 1.7 °C |
| **2 m Dewpoint Temp** | 15268 | **1.94 °C** | 1.98 °C | 2.35 °C | 2.47 °C | 1.81 °C |
| **Relative Humidity** | 15268 | **8.67 %** | 8.98 % | 10.22 % | 11.2 % | 8.83 % |
| **Barometric Pressure** | 15265 | **1.6 hPa** | 1.66 hPa | 2.39 hPa | 1.78 hPa | 1.58 hPa |
| **10 m Wind Speed** | 15268 | **1.43 m/s** | 1.44 m/s | 1.71 m/s | 1.55 m/s | 1.59 m/s |
| **24h Rain-Gauge Depth** | 3865 | **2.33 mm** | 2.25 mm | 2.42 mm | 2.8 mm | 2.6 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 7476 | 6921 | Active (`2026-12-31T00:00:00Z`) | **1.36** / 1.73 / 1.56 / 1.46 °C | **1.77** / 1.97 / 2.22 / 2.16 mm | **1.27** / 1.53 / 1.39 / 1.48 m/s |
| **3-Day (+72h)** | 7476 | 5504 | Active (`2026-12-31T00:00:00Z`) | **1.63** / 2.08 / 1.82 / 1.64 °C | **2.65** / 2.53 / 3.21 / 2.99 mm | **1.45** / 1.76 / 1.56 / 1.59 m/s |
| **7-Day (+168h)** | 7476 | 2843 | Active (`2026-12-31T00:00:00Z`) | **2.24** / 2.6 / 2.57 / 2.41 °C | **3.08** / 3.32 / 3.42 / 2.95 mm | **1.78** / 2.06 / 1.91 / 1.86 m/s |
| **14-Day (+336h)** | 7476 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

