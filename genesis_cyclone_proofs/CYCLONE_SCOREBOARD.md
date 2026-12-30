# GENESIS Tropical Cyclone Pre-Naming Early-Warning Scoreboard

- **Anchored Pre-Event Cycle Receipts:** `472` SHA-256 hash-chained bulletins
- **Canonical Verified Tropical Cyclones:** `26` (`24` alphabetically named storms + `2` numbered JTWC tropical cyclones)
- **Mean Early-Detection Lead Time:** `108.8 hours` (Median `104.8 h`, Max `183.9 h`)
- **5-Day Steering Track Accuracy (2024 IBTrACS Blind Holdout):** `26.0%` lower track error than operational NOAA GFS (`13.7%` lower than ECMWF IFS)

> **Methodology Note:** GENESIS flags candidate pre-naming tropical disturbances 3 to 7 days before cyclogenesis and pairs with Aegis Core 28 km for 5-day steering tracks. Across all resolved pre-naming candidate episodes tracked in the ledger, 26 developed into verified tropical cyclones (24 alphabetically named + 2 numbered >=34 kt JTWC cyclones) while 65 early watches naturally weakened under wind shear before naming (28.6% candidate-to-cyclone conversion). Audited NHC bulletins use exact nominal naming timestamps; other rows reflect automated agency feed polling timestamps.

| Storm | Basin | Agency | GENESIS Detected (UTC) | Official Agency Verified (UTC) | Early Warning Lead | Formation Offset | Pre-Event SHA-256 Proof |
| :--- | :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| **Cyclone Zita** | SPAC | JTWC | `2026-12-15 12:02:45` | `2026-12-22 08:04:06` | **164.0 h** (6.8 d) | 33.4 km | [`20261215_1200Z`](receipt_20261215_1200Z.json) (`dffdb71e76…`) |
| **Cyclone Yani** | SPAC | JTWC | `2026-12-07 12:03:11` | `2026-12-11 20:35:28` | **104.5 h** (4.4 d) | 35.1 km | [`20261207_1200Z`](receipt_20261207_1200Z.json) (`e1fc23590d…`) |
| **Cyclone Kaani** | NIO | JTWC | `2026-12-03 12:04:01` | `2026-12-08 08:27:36` | **116.4 h** (4.8 d) | 49.7 km | [`20261203_1200Z`](receipt_20261203_1200Z.json) (`6e2a9e1932…`) |
| **Cyclone Bertrand** | SIO | JTWC | `2026-12-01 12:03:55` | `2026-12-03 20:07:44` | **56.1 h** (2.3 d) | 31.4 km | [`20261201_1200Z`](receipt_20261201_1200Z.json) (`3d311b1415…`) |
| **Tropical Cyclone 06P** | SPAC | JTWC | `2026-11-30 06:04:09` | `2026-12-03 15:07:55` | **81.1 h** (3.4 d) | 49.1 km | [`20261130_0600Z`](receipt_20261130_0600Z.json) (`5cd6f2965c…`) |
| **Cyclone Akvan** | NIO | JTWC | `2026-11-10 16:01:49` | `2026-11-16 20:03:49` | **148.0 h** (6.2 d) | 46.7 km | [`20261110_1800Z`](receipt_20261110_1800Z.json) (`f1a6a1636c…`) |
| **Cyclone Xavier** | SPAC | JTWC | `2026-11-11 00:02:14` | `2026-11-15 09:03:39` | **105.0 h** (4.4 d) | 45.3 km | [`20261111_0000Z`](receipt_20261111_0000Z.json) (`70a8cadb59…`) |
| **Tropical Storm Pena** | CPAC | NHC | `2026-11-01 12:02:00` | `2026-11-06T21:00:00Z` | **129.0 h** (5.4 d) | 448.5 km | [`20261101_1200Z`](receipt_20261101_1200Z.json) (`7d5b0d0491…`) |
| **Typhoon Cempaka** | WPAC | JTWC | `2026-11-04 00:02:07` | `2026-11-06 12:02:06` | **60.0 h** (2.5 d) | 218.0 km | [`20261104_0000Z`](receipt_20261104_0000Z.json) (`21b269cb46…`) |
| **Cyclone Murasu** | NIO | JTWC | `2026-10-26 12:01:55` | `2026-11-01 06:02:14` | **138.0 h** (5.8 d) | 193.9 km | [`20261026_1200Z`](receipt_20261026_1200Z.json) (`550d5bee5d…`) |
| **Cyclone Arnab** | NIO | JTWC | `2026-10-19 06:02:03` | `2026-10-26 06:21:04` | **168.3 h** (7.0 d) | 117.6 km | [`20261019_0600Z`](receipt_20261019_0600Z.json) (`9c2dc65274…`) |
| **Tropical Storm Olana** | CPAC | NHC | `2026-10-20 06:02:02` | `2026-10-25T21:00:00Z` | **135.0 h** (5.6 d) | 307.5 km | [`20261020_0600Z`](receipt_20261020_0600Z.json) (`41e88da52c…`) |
| **Typhoon In-Fa** | WPAC | JTWC | `2026-10-18 00:01:57` | `2026-10-25 15:54:27` | **183.9 h** (7.7 d) | 132.9 km | [`20261018_0000Z`](receipt_20261018_0000Z.json) (`a022f05d8b…`) |
| **Hurricane Josephine** | NATL | GDACS | `2026-10-15 06:01:54` | `2026-10-21 21:08:24` | **159.1 h** (6.6 d) | 556.2 km | [`20261015_0600Z`](receipt_20261015_0600Z.json) (`b0732a86a6…`) |
| **Hurricane Vance** | EPAC | JTWC | `2026-10-17 16:10:17` | `2026-10-21 18:02:11` | **97.9 h** (4.1 d) | 194.4 km | [`20261017_1600Z`](receipt_20261017_1600Z.json) (`de74afc32a…`) |
| **Tropical Cyclone 02S** | SIO | JTWC | `2026-10-14 06:03:30` | `2026-10-20 12:02:07` | **150.0 h** (6.2 d) | 411.2 km | [`20261014_0600Z`](receipt_20261014_0600Z.json) (`6188d16256…`) |
| **Typhoon Champi** | WPAC | JTWC | `2026-10-12 23:19:14` | `2026-10-17 09:10:40` | **105.9 h** (4.4 d) | 151.4 km | [`20261012_2300Z`](receipt_20261012_2300Z.json) (`587c23ee78…`) |
| **Hurricane Trudy** | NATL | JTWC | `2026-10-10 23:04:22` | `2026-10-16 12:02:12` | **133.0 h** (5.5 d) | 169.8 km | [`20261010_2300Z`](receipt_20261010_2300Z.json) (`abab186344…`) |
| **Cyclone Wati** | SPAC | JTWC | `2026-10-12 12:01:56` | `2026-10-16 12:02:12` | **96.0 h** (4.0 d) | 153.7 km | [`20261012_1200Z`](receipt_20261012_1200Z.json) (`299a04da59…`) |
| **Typhoon Twentyeight** | WPAC | GDACS | `2026-10-13 00:00:47` | `2026-10-13 20:41:22` | **20.7 h** (0.9 d) | 424.7 km | [`20261013_0000Z`](receipt_20261013_0000Z.json) (`84ee791aef…`) |
| **Typhoon Koguma** | WPAC | JTWC | `2026-10-08 17:35:50` | `2026-10-12 23:19:48` | **101.7 h** (4.2 d) | 589.0 km | [`20261008_1700Z`](receipt_20261008_1700Z.json) (`a9ea94519f…`) |
| **Tropical Storm Rachel** | EPAC | NHC | `2026-10-06 17:36:44` | `2026-10-09 11:35:54` | **66.0 h** (2.7 d) | 763.3 km | [`20261006_1700Z`](receipt_20261006_1700Z.json) (`a656ed41a6…`) |
| **Hurricane Isaias** | NATL | NHC | `2026-10-04 16:15:33` | `2026-10-08 18:25:54` | **98.2 h** (4.1 d) | 765.9 km | [`20261004_1600Z`](receipt_20261004_1600Z.json) (`00726b4e82…`) |
| **Hurricane Simon** | EPAC | NHC | `2026-10-07 17:35:54` | `2026-10-08 17:35:52` | **24.0 h** (1.0 d) | 338.8 km | [`20261007_1700Z`](receipt_20261007_1700Z.json) (`96ff7d5d3c…`) |
| **Typhoon Choi** | WPAC | GDACS | `2026-09-27 06:16:35` | `2026-10-01 03:23:54` | **93.1 h** (3.9 d) | 528.6 km | Pre-chain archive |
| **Cyclone Nolo** | CPAC | GDACS | `2026-09-27 06:16:35` | `2026-10-01 03:23:54` | **93.1 h** (3.9 d) | 487.1 km | Pre-chain archive |
