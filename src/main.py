import csv
import json

from dotenv import load_dotenv

from agent import pipeline


load_dotenv()


def main():
    results = []
    with open("news.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader: 
            summary = pipeline(row["text"])
            results.append(json.loads(summary))
    with open("result.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False)

if __name__ == "__main__":
    main()