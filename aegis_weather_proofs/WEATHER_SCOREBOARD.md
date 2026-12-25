# Aegis Weather — Prospective Global Airport Verification Scoreboard

- **Production Cycles Anchored:** `19` (`13528` SHA-256 locked forecasts across `178` global WMO/ICAO airports; `3901` settled against physical runway sensors)
- **Verification Protocol:** Every 1-Day (+24h), 3-Day (+72h), 7-Day (+168h), and 14-Day (+336h) forecast is cryptographically hashed via `SHA-256` at issuance (`t0`) prior to valid time and graded against official WMO/ICAO airport instruments.

## Prospective Multi-Model Accuracy (Mean Absolute Error — Lower is Better)

| Variable | Settled N | Aegis Adaptive (Dynamic) | Aegis + GFS (50/50) | Aegis Core | NOAA GFS | ECMWF IFS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2 m Air Temperature** | 3901 | **1.39 °C** | 1.44 °C | 1.82 °C | 1.61 °C | 1.53 °C |
| **2 m Dewpoint Temp** | 3901 | **1.59 °C** | 1.7 °C | 2.13 °C | 2.14 °C | 1.57 °C |
| **Relative Humidity** | 3901 | **7.8 %** | 8.25 % | 10.06 % | 10.19 % | 8.17 % |
| **Barometric Pressure** | 3900 | **1.14 hPa** | 1.24 hPa | 1.92 hPa | 1.25 hPa | 1.05 hPa |
| **10 m Wind Speed** | 3901 | **1.32 m/s** | 1.34 m/s | 1.61 m/s | 1.46 m/s | 1.49 m/s |
| **24h Rain-Gauge Depth** | 990 | **2.44 mm** | 2.6 mm | 2.71 mm | 3.27 mm | 2.97 mm |

