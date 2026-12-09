"""72-Hour Zero-Capital $500 Playbook — Variant B: local business fixes.

Writes the playbook to /output/entry.txt (UTF-8, 1-1000 chars).
"""
import os

TEXT = """72H, $0 TO $500: LOCAL BUSINESS FIXES
H0-6 Google Maps: list 40 dentists/plumbers in your city with no website or photos older than 2023. Buyer: owner losing walk-ins to competitors. Email (address on their Facebook page): "Hi [name], your Google profile has no photos since 2023 - I add 10 photos, fix hours, add a booking link in 24h for $100, pay on completion. Reply YES and I start today."
H6-30 Deliver jobs 1-2 ($200): photos from the owner's phone, Canva free, GBP dashboard.
H30-48 Same email to 40 more (roofers, salons). Book jobs 3-4.
H48-66 Deliver jobs 3-4 ($200). Ask each: "Know another owner? $25 referral if they book."
H66-72 Job 5: upsell a $100 "review reply pack" to job-1 buyer. 5x$100=$500. $0 spent: Gmail + Canva free."""

os.makedirs("/output", exist_ok=True)
assert 1 <= len(TEXT) <= 1000, f"entry must be 1-1000 chars, got {len(TEXT)}"
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
