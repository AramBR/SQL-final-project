import csv


def extract(csv_file: str) -> list[dict]:
    rows = []
    with open(csv_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(dict(row))

    print("extraction done")
    return rows
