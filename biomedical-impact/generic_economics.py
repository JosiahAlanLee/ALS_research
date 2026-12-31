"""Illustrative US ALS repurposing thresholds. Run with Python 3.10+."""
import csv
import sys


def threshold(cost, grant, success, annual_years, share, wait, years, rate):
    """Cost and grant in present dollars. Receipts arrive at each year end."""
    if not (cost > 0 and 0 <= grant <= cost and 0 < success <= 1
            and annual_years > 0 and 0 < share <= 1 and wait >= 0
            and years > 0 and rate >= 0):
        raise ValueError("invalid scenario")
    factor = sum((1 + rate)**(-t) for t in range(wait + 1, wait + years + 1))
    return (cost - grant) / (success * annual_years * share * factor)


def main():
    baseline = dict(cost=10_000_000, grant=0, success=.25, annual_years=2000,
                    share=.10, wait=3, years=5, rate=.08)
    cases = {
        "illustration": {},
        "lower share": dict(share=.02),
        "higher share": dict(share=.50),
        "half volume": dict(annual_years=1000),
        "lower probability": dict(success=.10),
        "two more years": dict(wait=5),
        "partial grant": dict(grant=8_000_000),
        "partial grant and higher share": dict(grant=8_000_000, share=.50),
    }
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["scenario", *baseline, "required_usd_per_sponsor_patient_year"])
    for label, changes in cases.items():
        inputs = baseline | changes
        writer.writerow([label, *inputs.values(), round(threshold(**inputs), 2)])


if __name__ == "__main__":
    main()
