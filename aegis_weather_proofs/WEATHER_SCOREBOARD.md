# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `48` (`34176` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `18271` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy — All Settled Horizons (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 18271 | **1.66 °C** | 1.67 °C | 2.07 °C | 1.87 °C | 1.72 °C |
| **2 m Dewpoint Temp** | 18271 | **1.95 °C** | 2.0 °C | 2.38 °C | 2.49 °C | 1.82 °C |
| **Relative Humidity** | 18271 | **8.72 %** | 9.04 % | 10.34 % | 11.19 % | 8.94 % |
| **Barometric Pressure** | 18262 | **1.63 hPa** | 1.69 hPa | 2.4 hPa | 1.82 hPa | 1.61 hPa |
| **10 m Wind Speed** | 18271 | **1.43 m/s** | 1.44 m/s | 1.73 m/s | 1.54 m/s | 1.6 m/s |
| **24h Rain-Gauge Depth** | 4624 | **2.13 mm** | 2.07 mm | 2.21 mm | 2.59 mm | 2.49 mm |

## Prospective Accuracy by Forecast Lead Time (1-Day, 3-Day, 7-Day, 14-Day)

| Horizon | Locked | Settled | Status / Next Maturation (UTC) | Temp MAE (Adaptive / Core / GFS / IFS) | 24h Rain MAE (Adaptive / Core / GFS / IFS) | Wind MAE (Adaptive / Core / GFS / IFS) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **1-Day (+24h)** | 8544 | 7981 | Active (`2027-01-01T12:00:00Z`) | **1.37** / 1.73 / 1.58 / 1.47 °C | **1.66** / 1.82 / 2.14 / 2.06 mm | **1.26** / 1.53 / 1.38 / 1.47 m/s |
| **3-Day (+72h)** | 8544 | 6564 | Active (`2027-01-01T12:00:00Z`) | **1.64** / 2.09 / 1.83 / 1.64 °C | **2.39** / 2.32 / 2.9 / 2.77 mm | **1.45** / 1.77 / 1.54 / 1.58 m/s |
| **7-Day (+168h)** | 8544 | 3726 | Active (`2027-01-01T12:00:00Z`) | **2.3** / 2.73 / 2.56 / 2.41 °C | **2.66** / 2.88 / 3.01 / 2.92 mm | **1.76** / 2.06 / 1.88 / 1.89 m/s |
| **14-Day (+336h)** | 8544 | 0 | Maturing `2027-01-03T06:00:00Z` | Pending | Pending | Pending |

