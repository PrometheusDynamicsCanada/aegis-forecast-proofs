# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `20` (`14240` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `4963` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 4963 | **1.45 °C** | 1.47 °C | 1.86 °C | 1.63 °C | 1.54 °C |
| **2 m Dewpoint Temp** | 4963 | **1.71 °C** | 1.72 °C | 2.16 °C | 2.17 °C | 1.59 °C |
| **Relative Humidity** | 4963 | **8.12 %** | 8.29 % | 10.04 % | 10.29 % | 8.2 % |
| **Barometric Pressure** | 4962 | **1.27 hPa** | 1.28 hPa | 1.93 hPa | 1.31 hPa | 1.1 hPa |
| **10 m Wind Speed** | 4963 | **1.37 m/s** | 1.37 m/s | 1.65 m/s | 1.48 m/s | 1.52 m/s |
| **24h Rain-Gauge Depth** | 1260 | **2.71 mm** | 2.67 mm | 2.72 mm | 3.52 mm | 3.31 mm |

