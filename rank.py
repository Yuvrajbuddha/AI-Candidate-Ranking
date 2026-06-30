import json
import pandas as pd
from tqdm import tqdm

from scorer import calculate_score
from reasoning import generate_reasoning

INPUT_FILE = "candidates.jsonl"
OUTPUT_FILE = "output/submission.csv"


def main():

    candidates = []

    print("Reading candidates...")

    with open(INPUT_FILE, "r", encoding="utf-8") as file:

        for line in tqdm(file):

            candidate = json.loads(line)

            score = calculate_score(candidate)

            candidates.append({
                "candidate_id": candidate["candidate_id"],
                "score": score,
                "reasoning": generate_reasoning(candidate)
            })

    print("Sorting candidates...")

    candidates.sort(
        key=lambda x: (-x["score"], x["candidate_id"])
    )

    top100 = candidates[:100]

    rows = []

    for rank, candidate in enumerate(top100, start=1):

        rows.append({
            "candidate_id": candidate["candidate_id"],
            "rank": rank,
            "score": round(candidate["score"], 2),
            "reasoning": candidate["reasoning"]
        })

    df = pd.DataFrame(
        rows,
        columns=[
            "candidate_id",
            "rank",
            "score",
            "reasoning"
        ]
    )

    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print("\nSubmission created successfully!")
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    main()