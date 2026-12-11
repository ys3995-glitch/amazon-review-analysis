"""Analyze star ratings in an Amazon reviews CSV file."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_file", help="Path to the reviews CSV file")
    args = parser.parse_args()

    df = pd.read_csv(args.input_file)
    df["star_rating"] = pd.to_numeric(
        df["star_rating"], errors="coerce"
    )
    df = df.dropna(subset=["product_category"])
    df = df[df["star_rating"].isin([1, 2, 3, 4, 5])].copy()

    if df.empty:
        raise ValueError("No valid reviews found.")

    summary = df.groupby("product_category")["star_rating"].agg(
        review_count="size",
        average_rating="mean"
    )
    print(summary)

    counts = pd.crosstab(
        df["star_rating"], df["product_category"]
    ).reindex([1, 2, 3, 4, 5], fill_value=0)

    output_dir = Path("reports")
    output_dir.mkdir(exist_ok=True)
    summary.to_csv(output_dir / "category_summary.csv")

    ax = counts.plot.bar(figsize=(12, 6), rot=0)
    ax.set_title("Star Rating Distribution by Product Category")
    ax.set_xlabel("Star Rating")
    ax.set_ylabel("Review Count")
    ax.legend(title="Product Category")
    plt.tight_layout()
    plt.savefig(
        output_dir / "star_rating_distribution.png", dpi=300
    )
    plt.close()


if __name__ == "__main__":
    main()
