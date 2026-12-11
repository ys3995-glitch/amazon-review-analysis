# Amazon Review Analysis

A Python project for STAT 5293, following the GitHub workflow introduced in Lectures 22–23.

## Overview

This script analyzes Amazon customer review ratings by product category. It calculates review counts and average ratings, and generates a grouped bar chart of the 1–5 star rating distribution.

## Files

- `review_analysis.py`: Data analysis and visualization script.
- `requirements.txt`: Required Python packages.

## Input Data

Provide a local CSV file named `reviews_sample.csv` containing:

- `product_category`
- `star_rating`

Ratings outside 1–5 and rows with missing categories are excluded.

Dataset source:
https://www.kaggle.com/datasets/cynthiarempel/amazon-us-customer-reviews-dataset

The dataset is not included in this repository.

## Installation

```bash
python -m pip install -r requirements.txt
```

## Usage

```bash
python review_analysis.py reviews_sample.csv
```

## Outputs

The script prints summary statistics and saves these files in `reports/`:

- `category_summary.csv`
- `star_rating_distribution.png`
