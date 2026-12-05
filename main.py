"""Entry for make.fun's "Turn $25 Into More in 7 Days" bounty.

The program writes one line to /output/entry.txt: a concrete plan
that spends the whole $25 on thrift-store blazers, lists them for
resale the same night, names a seven-day target, and states the
fallback if nothing sells in 48 hours. UTF-8, no trailing newline.
The gate accepts 1 to 240 characters, and every dollar is accounted.
"""

ENTRY = "Buy 10 thrift-store blazers at $2 each ($20) plus $5 in listing fees, photograph and list them tonight on eBay at $19.99 each; sell 6 by day 7 for about $120, and if none sell in 48 hours, halve the price and relist as bundles."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
