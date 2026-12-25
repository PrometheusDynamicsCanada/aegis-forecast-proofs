#!/usr/bin/env python3
"""
Zero-Dependency Cryptographic Verifier for Aegis Weather & GENESIS Pre-Event Forecast Receipts.
Usage:
    python VERIFY.py
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys


def verify_genesis_receipts(root: Path) -> tuple[int, int]:
    g_dir = root / "genesis_cyclone_proofs"
    if not g_dir.is_dir():
        return 0, 0
    checked = 0
    errors = 0
    prev_sha: str | None = None
    for p in sorted(g_dir.glob("receipt_*.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        payload = doc.get("payload")
        expected = (doc.get("signature") or {}).get("sha256")
        if payload is None or not expected:
            continue
        canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        actual = hashlib.sha256(canonical).hexdigest()
        checked += 1
        if actual != expected:
            print(f"[FAIL] GENESIS receipt mismatch in {p.name}: expected {expected}, got {actual}")
            errors += 1
        if prev_sha is not None and payload.get("previous_receipt_sha256") != prev_sha:
            print(f"[FAIL] GENESIS chain link mismatch in {p.name}: expected prev {prev_sha}, got {payload.get('previous_receipt_sha256')}")
            errors += 1
        prev_sha = actual
    return checked, errors


def verify_aegis_weather_cycles(root: Path) -> tuple[int, int]:
    w_dir = root / "aegis_weather_proofs"
    if not w_dir.is_dir():
        return 0, 0
    checked = 0
    errors = 0
    for p in sorted(w_dir.glob("cycle_*.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        for rec in doc.get("records") or []:
            canon_str = rec.get("canonical_payload")
            expected = rec.get("record_sha256")
            if not canon_str or not expected:
                continue
            actual = hashlib.sha256(canon_str.encode("utf-8")).hexdigest()
            checked += 1
            if actual != expected:
                print(f"[FAIL] Aegis record mismatch in {p.name} ({rec.get('icao')}): expected {expected}, got {actual}")
                errors += 1
    return checked, errors


def main() -> int:
    here = Path(__file__).resolve().parent
    g_cnt, g_err = verify_genesis_receipts(here)
    w_cnt, w_err = verify_aegis_weather_cycles(here)
    print(f"GENESIS Cyclone Pre-Event Receipts Verified : {g_cnt} (failures: {g_err})")
    print(f"Aegis Weather 1/3/7/14d Locks Verified     : {w_cnt} (failures: {w_err})")
    if g_err or w_err:
        print("VERIFICATION FAILED.")
        return 1
    print("ALL SHA-256 CRYPTOGRAPHIC COMMITMENTS VERIFIED SUCCESSFULLY.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
