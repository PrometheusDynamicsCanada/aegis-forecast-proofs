# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `19` (`13528` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `4253` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 4253 | **1.43 °C** | 1.45 °C | 1.82 °C | 1.62 °C | 1.53 °C |
| **2 m Dewpoint Temp** | 4253 | **1.69 °C** | 1.71 °C | 2.15 °C | 2.15 °C | 1.59 °C |
| **Relative Humidity** | 4253 | **8.14 %** | 8.32 % | 10.07 % | 10.26 % | 8.23 % |
| **Barometric Pressure** | 4252 | **1.25 hPa** | 1.26 hPa | 1.91 hPa | 1.29 hPa | 1.07 hPa |
| **10 m Wind Speed** | 4253 | **1.35 m/s** | 1.36 m/s | 1.63 m/s | 1.47 m/s | 1.51 m/s |
| **24h Rain-Gauge Depth** | 1080 | **2.68 mm** | 2.65 mm | 2.73 mm | 3.37 mm | 3.18 mm |

