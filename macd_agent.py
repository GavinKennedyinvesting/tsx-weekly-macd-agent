import csv
from pathlib import Path

def main():
    files = list(Path(".").glob("*.csv"))

    if not files:
        print("No CSV files found.")
        return

    for file in files:
        print(f"\nReading: {file.name}")

        with file.open(
            "r", encoding="utf-8-sig", newline=""
        ) as f:
            reader = csv.DictReader(f)

            print("Columns:", reader.fieldnames)

            rows = list(reader)
            print("Number of records:", len(rows))

            for row in rows[:5]:
                print(row)

if __name__ == "__main__":
    main()
