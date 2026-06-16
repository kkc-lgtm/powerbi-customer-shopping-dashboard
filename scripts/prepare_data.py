from __future__ import annotations

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "customer_shopping_behavior.csv"
PROCESSED = ROOT / "data" / "processed"
OUTPUTS = ROOT / "outputs"


def age_band(age: int) -> str:
    if age < 25:
        return "18-24"
    if age < 35:
        return "25-34"
    if age < 45:
        return "35-44"
    if age < 55:
        return "45-54"
    return "55+"


def purchase_segment(previous_purchases: int) -> str:
    if previous_purchases >= 40:
        return "High repeat"
    if previous_purchases >= 20:
        return "Medium repeat"
    return "Low repeat"


def main() -> None:
    PROCESSED.mkdir(parents=True, exist_ok=True)
    OUTPUTS.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(RAW)
    df.columns = [column.strip().lower().replace(" ", "_").replace("(", "").replace(")", "") for column in df.columns]

    df = df.rename(
        columns={
            "customer_id": "customer_id",
            "item_purchased": "item",
            "purchase_amount_usd": "purchase_amount",
            "review_rating": "review_rating",
            "subscription_status": "subscription_status",
            "shipping_type": "shipping_type",
            "discount_applied": "discount_applied",
            "promo_code_used": "promo_code_used",
            "previous_purchases": "previous_purchases",
            "payment_method": "payment_method",
            "frequency_of_purchases": "purchase_frequency",
        }
    )

    yes_no_columns = ["subscription_status", "discount_applied", "promo_code_used"]
    for column in yes_no_columns:
        df[column] = df[column].map({"Yes": True, "No": False})

    df["age_band"] = df["age"].apply(age_band)
    df["repeat_segment"] = df["previous_purchases"].apply(purchase_segment)
    df["order_id"] = range(1, len(df) + 1)
    df["has_discount_or_promo"] = df["discount_applied"] | df["promo_code_used"]
    df["review_rating_missing"] = df["review_rating"].isna()
    df["review_rating"] = df["review_rating"].fillna(df["review_rating"].mean()).round(1)

    ordered_columns = [
        "order_id",
        "customer_id",
        "age",
        "age_band",
        "gender",
        "item",
        "category",
        "purchase_amount",
        "location",
        "size",
        "color",
        "season",
        "review_rating",
        "review_rating_missing",
        "subscription_status",
        "shipping_type",
        "discount_applied",
        "promo_code_used",
        "has_discount_or_promo",
        "previous_purchases",
        "repeat_segment",
        "payment_method",
        "purchase_frequency",
    ]
    df = df[ordered_columns]
    df.to_csv(PROCESSED / "customer_shopping_clean.csv", index=False)

    summary = pd.DataFrame(
        [
            {"metric": "orders", "value": len(df)},
            {"metric": "customers", "value": df["customer_id"].nunique()},
            {"metric": "total_revenue", "value": round(df["purchase_amount"].sum(), 2)},
            {"metric": "average_order_value", "value": round(df["purchase_amount"].mean(), 2)},
            {"metric": "average_review_rating", "value": round(df["review_rating"].mean(), 2)},
            {"metric": "subscription_rate", "value": round(df["subscription_status"].mean(), 4)},
            {"metric": "discount_or_promo_rate", "value": round(df["has_discount_or_promo"].mean(), 4)},
            {"metric": "categories", "value": df["category"].nunique()},
            {"metric": "locations", "value": df["location"].nunique()},
        ]
    )
    summary.to_csv(OUTPUTS / "kpi_summary.csv", index=False)

    def export_group(name: str, group_cols: list[str]) -> None:
        grouped = (
            df.groupby(group_cols)
            .agg(
                orders=("order_id", "count"),
                revenue=("purchase_amount", "sum"),
                average_order_value=("purchase_amount", "mean"),
                average_rating=("review_rating", "mean"),
            )
            .reset_index()
            .sort_values("revenue", ascending=False)
        )
        grouped["revenue"] = grouped["revenue"].round(2)
        grouped["average_order_value"] = grouped["average_order_value"].round(2)
        grouped["average_rating"] = grouped["average_rating"].round(2)
        grouped.to_csv(OUTPUTS / name, index=False)

    export_group("revenue_by_category.csv", ["category"])
    export_group("revenue_by_season.csv", ["season"])
    export_group("revenue_by_location.csv", ["location"])
    export_group("revenue_by_age_band.csv", ["age_band"])
    export_group("revenue_by_payment_method.csv", ["payment_method"])
    export_group("revenue_by_repeat_segment.csv", ["repeat_segment"])

    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
