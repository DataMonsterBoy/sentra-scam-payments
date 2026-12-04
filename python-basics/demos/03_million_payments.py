# Demo 3: read every payment in the Sentra dataset, straight from the zip file.
# Put this file in the same folder as sentra_data.zip (or in python-basics/).

import csv
import io
import os
import time
import zipfile

zip_path = "/Users/daniel.wyatt/complydev/sentra-scam-payments/sentra_data.zip"  # Change to the path on your laptop!
start = time.time()
count = 0
total = 0
biggest = 0
channels = {}

with zipfile.ZipFile(zip_path) as z:
    with z.open("data/payments.csv") as raw:
        for row in csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8")):
            count += 1
            amount = float(row["amount_ghs"])
            total += amount
            biggest = max(biggest, amount)
            channels[row["channel"]] = channels.get(row["channel"], 0) + 1
            if count % 100_000 == 0:
                print(f"Read {count:,} payments...")

seconds = time.time() - start
print()
print(f"My laptop read {count:,} payments in {seconds:.1f} seconds!")
print(f"Total sent: GHS {total:,.0f}")
print(f"Biggest payment: GHS {biggest:,.2f}")
print("Payments by channel:")
for channel, n in channels.items():
    print(f"  {channel}: {n:,}")
