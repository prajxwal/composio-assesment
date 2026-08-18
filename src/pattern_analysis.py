"""
Stage 3: Statistical Pattern Analysis
Performs exact code-based aggregation and clustering on the 100-app dataset.
Outputs exact percentage distributions, groupby matrices, blocker breakdowns,
and triage matrices (Easy Wins vs Strategic Outreach vs High Barriers) into data/pattern_analysis.json.
"""

import json
from pathlib import Path
import pandas as pd
from collections import Counter

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

def run_pattern_analysis():
    input_path = DATA_DIR / "research_data.json"
    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    df = pd.DataFrame(data)
    total_apps = len(df)
    
    print("=" * 70)
    print(f"COMPOSIO TAKE-HOME: EMPIRICAL PATTERN ANALYSIS (N={total_apps})")
    print("=" * 70)

    # 1. Data Source Distribution
    source_counts = df["data_source"].value_counts()
    source_pct = (source_counts / total_apps * 100).round(1)
    print("\n1. DATA SOURCE ORIGIN:")
    for k, v in source_counts.items():
        print(f"  - {k:<20}: {v:2d} ({source_pct[k]:.1f}%)")

    # 2. Auth Method Frequency & Multi-Auth Prevalence
    all_auths = [auth for sublist in df["auth_methods"] for auth in sublist]
    auth_counter = Counter(all_auths)
    auth_df = pd.DataFrame(auth_counter.items(), columns=["auth_method", "count"]).sort_values("count", ascending=False)
    auth_df["pct_of_apps"] = (auth_df["count"] / total_apps * 100).round(1)
    
    df["auth_count"] = df["auth_methods"].apply(len)
    multi_auth_count = (df["auth_count"] > 1).sum()
    
    print("\n2. AUTH METHOD PREVALENCE (Apps can support multiple):")
    for _, row in auth_df.iterrows():
        print(f"  - {row['auth_method']:<15}: {row['count']:2d} apps ({row['pct_of_apps']:.1f}%)")
    print(f"  * Multi-auth apps: {multi_auth_count} ({multi_auth_count/total_apps*100:.1f}%)")

    # 3. Self-Serve vs Gated Distribution
    access_counts = df["self_serve"].value_counts()
    access_pct = (access_counts / total_apps * 100).round(1)
    print("\n3. ACCESS PATHWAY (Self-Serve vs Gated):")
    for k, v in access_counts.items():
        print(f"  - {k:<15}: {v:2d} ({access_pct[k]:.1f}%)")

    # 4. Cross-Tabulation: Self-Serve vs Gated by Category
    cat_access = pd.crosstab(df["category"], df["self_serve"], margins=True, margins_name="Total")
    cat_access_pct = pd.crosstab(df["category"], df["self_serve"], normalize="index").multiply(100).round(1)
    print("\n4. CATEGORY ACCESS MATRIX (% Self-Serve vs Gated):")
    print(cat_access_pct)

    # 5. Buildability Verdict & Blocker Breakdown
    build_counts = df["buildability"].value_counts()
    print("\n5. BUILDABILITY STATUS TODAY:")
    for k, v in build_counts.items():
        print(f"  - {k:<15}: {v:2d} ({v/total_apps*100:.1f}%)")

    blocked_df = df[df["buildability"] == "blocked"]
    print(f"\n   Hard-Blocked Apps (N={len(blocked_df)}):")
    for _, row in blocked_df.iterrows():
        print(f"     * [{row['category']}] {row['app_name']}: {row['blocker']}")

    # Gated reasons breakdown
    gated_df = df[df["self_serve"] == "gated"]
    print(f"\n   Gated Access Apps (N={len(gated_df)}):")
    for _, row in gated_df.iterrows():
        print(f"     * [{row['category']}] {row['app_name']}: {row['gate_reason']}")

    # 6. Existing MCP Ecosystem Status
    mcp_counts = df["existing_mcp"].value_counts()
    mcp_sources = df[df["existing_mcp"]]["mcp_source"].value_counts()
    print("\n6. EXISTING MCP STATUS:")
    print(f"  - Has MCP Server: {mcp_counts.get(True, 0)} ({mcp_counts.get(True, 0)/total_apps*100:.1f}%)")
    print(f"  - No MCP Server:  {mcp_counts.get(False, 0)} ({mcp_counts.get(False, 0)/total_apps*100:.1f}%)")

    # 7. Triage / Opportunity Clustering
    catalog_wins = df[df["data_source"] == "composio_catalog"]["app_name"].tolist()
    easy_wins = df[(df["data_source"] == "web_research") & (df["self_serve"] == "self_serve") & (df["buildability"] == "ready")]["app_name"].tolist()
    paid_tier_wins = df[(df["self_serve"] == "gated") & (df["buildability"] == "ready")]["app_name"].tolist()
    partner_gated = df[df["buildability"] == "blocked"]["app_name"].tolist()

    # Save comprehensive stats to JSON
    stats_payload = {
        "total_apps": total_apps,
        "source_distribution": source_counts.to_dict(),
        "source_percentages": source_pct.to_dict(),
        "auth_distribution": auth_df.to_dict(orient="records"),
        "multi_auth_count": int(multi_auth_count),
        "multi_auth_percentage": round(multi_auth_count / total_apps * 100, 1),
        "access_distribution": access_counts.to_dict(),
        "access_percentages": access_pct.to_dict(),
        "category_access_matrix": cat_access_pct.to_dict(orient="index"),
        "buildability_counts": build_counts.to_dict(),
        "mcp_counts": {
            "has_mcp": int(mcp_counts.get(True, 0)),
            "no_mcp": int(mcp_counts.get(False, 0)),
            "sources": mcp_sources.to_dict()
        },
        "clusters": {
            "composio_catalog_ready": {
                "count": len(catalog_wins),
                "apps": catalog_wins
            },
            "easy_wins_self_serve": {
                "count": len(easy_wins),
                "apps": easy_wins,
                "description": "Public REST/GraphQL with instant self-serve API keys/OAuth. Prime candidates for next Composio toolkits."
            },
            "commercial_gated": {
                "count": len(paid_tier_wins),
                "apps": paid_tier_wins,
                "description": "Standard REST APIs but require paid plan or admin toggle for credentials."
            },
            "high_barrier_partner": {
                "count": len(partner_gated),
                "apps": partner_gated,
                "description": "Contact-sales gates, bespoke merchant approval, or closed proprietary interfaces."
            }
        }
    }

    out_path = DATA_DIR / "pattern_analysis.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(stats_payload, f, indent=2, ensure_ascii=False)
    print(f"\nSaved {out_path}")

if __name__ == "__main__":
    run_pattern_analysis()
