"""
Netflix Content Analysis — analysis.py
======================================
Run this script to reproduce all findings and charts.

Requirements:
    pip install pandas matplotlib seaborn wordcloud
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from collections import Counter
import warnings
warnings.filterwarnings("ignore")

# ── Seaborn theme ────────────────────────────────────────────────────────────
sns.set_theme(style="darkgrid", palette="muted")
NETFLIX_RED = "#E50914"
BG = "#141414"
TEXT = "#FFFFFF"

# ── 1. Load data ─────────────────────────────────────────────────────────────
print("📂  Loading dataset …")
df = pd.read_csv("data/netflix_titles.csv")

print(f"   Rows: {len(df):,}  |  Columns: {df.columns.tolist()}")

# ── 2. Clean ─────────────────────────────────────────────────────────────────
print("🧹  Cleaning …")
df.dropna(subset=["type", "release_year", "country"], inplace=True)
df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), errors="coerce")
df["year_added"] = df["date_added"].dt.year
df["duration_num"] = pd.to_numeric(
    df["duration"].str.extract(r"(\d+)")[0], errors="coerce"
)

# ── 3. Summary stats ─────────────────────────────────────────────────────────
print("\n📊  Summary")
print(df["type"].value_counts().to_string())
print(f"\nYear range: {int(df['release_year'].min())} – {int(df['release_year'].max())}")
print(f"Unique countries: {df['country'].nunique()}")

# ── 4. Movies vs TV Shows ─────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5), facecolor=BG)
fig.suptitle("Netflix Content Overview", color=TEXT, fontsize=16, fontweight="bold")

counts = df["type"].value_counts()
axes[0].pie(
    counts, labels=counts.index, autopct="%1.1f%%",
    colors=[NETFLIX_RED, "#888888"], textprops={"color": TEXT},
    startangle=140, wedgeprops={"edgecolor": BG, "linewidth": 3}
)
axes[0].set_facecolor(BG)
axes[0].set_title("Content Split", color=TEXT)

yearly = df.groupby(["year_added", "type"]).size().unstack(fill_value=0)
yearly.plot(ax=axes[1], color=[NETFLIX_RED, "#888888"], linewidth=2.5)
axes[1].set_facecolor(BG)
axes[1].set_title("Titles Added per Year", color=TEXT)
axes[1].tick_params(colors=TEXT)
axes[1].yaxis.label.set_color(TEXT)
axes[1].xaxis.label.set_color(TEXT)
axes[1].legend(facecolor="#222", labelcolor=TEXT)
for spine in axes[1].spines.values():
    spine.set_edgecolor("#333")

plt.tight_layout()
plt.savefig("outputs/01_content_overview.png", dpi=150, bbox_inches="tight", facecolor=BG)
print("✅  Saved outputs/01_content_overview.png")
plt.close()

# ── 5. Top countries ─────────────────────────────────────────────────────────
country_counts = (
    df["country"]
    .str.split(", ").explode()
    .str.strip()
    .value_counts()
    .head(15)
)

fig, ax = plt.subplots(figsize=(12, 6), facecolor=BG)
bars = ax.barh(country_counts.index[::-1], country_counts.values[::-1],
               color=NETFLIX_RED, edgecolor="none")
ax.set_facecolor(BG)
ax.tick_params(colors=TEXT)
ax.set_title("Top 15 Content-Producing Countries", color=TEXT, fontsize=14, fontweight="bold")
ax.set_xlabel("Number of Titles", color=TEXT)
for spine in ax.spines.values():
    spine.set_edgecolor("#333")
for bar in bars:
    ax.text(bar.get_width() + 5, bar.get_y() + bar.get_height() / 2,
            str(int(bar.get_width())), va="center", color=TEXT, fontsize=9)
plt.tight_layout()
plt.savefig("outputs/02_top_countries.png", dpi=150, bbox_inches="tight", facecolor=BG)
print("✅  Saved outputs/02_top_countries.png")
plt.close()

# ── 6. Genre heatmap (top genres × content type) ─────────────────────────────
genre_exploded = df.assign(
    genre=df["listed_in"].str.split(", ")
).explode("genre")
genre_exploded["genre"] = genre_exploded["genre"].str.strip()

top_genres = genre_exploded["genre"].value_counts().head(12).index
heat_data = (
    genre_exploded[genre_exploded["genre"].isin(top_genres)]
    .groupby(["genre", "type"])
    .size()
    .unstack(fill_value=0)
)

fig, ax = plt.subplots(figsize=(10, 7), facecolor=BG)
sns.heatmap(heat_data, annot=True, fmt="d", cmap="Reds", ax=ax,
            linewidths=0.5, linecolor="#222",
            cbar_kws={"shrink": 0.8})
ax.set_facecolor(BG)
ax.set_title("Genre × Content Type Heatmap", color=TEXT, fontsize=14, fontweight="bold", pad=12)
ax.tick_params(colors=TEXT)
ax.set_xlabel("", color=TEXT)
ax.set_ylabel("", color=TEXT)
plt.tight_layout()
plt.savefig("outputs/03_genre_heatmap.png", dpi=150, bbox_inches="tight", facecolor=BG)
print("✅  Saved outputs/03_genre_heatmap.png")
plt.close()

# ── 7. Movie duration distribution ───────────────────────────────────────────
movies = df[(df["type"] == "Movie") & df["duration_num"].notna()]

fig, ax = plt.subplots(figsize=(11, 5), facecolor=BG)
ax.hist(movies["duration_num"], bins=40, color=NETFLIX_RED, edgecolor="#1a1a1a", alpha=0.9)
ax.axvline(movies["duration_num"].median(), color="#FFD700", linestyle="--",
           linewidth=1.8, label=f"Median: {int(movies['duration_num'].median())} min")
ax.set_facecolor(BG)
ax.set_title("Movie Duration Distribution", color=TEXT, fontsize=14, fontweight="bold")
ax.set_xlabel("Duration (minutes)", color=TEXT)
ax.set_ylabel("Count", color=TEXT)
ax.tick_params(colors=TEXT)
ax.legend(facecolor="#222", labelcolor=TEXT)
for spine in ax.spines.values():
    spine.set_edgecolor("#333")
plt.tight_layout()
plt.savefig("outputs/04_movie_duration.png", dpi=150, bbox_inches="tight", facecolor=BG)
print("✅  Saved outputs/04_movie_duration.png")
plt.close()

# ── 8. Ratings breakdown ─────────────────────────────────────────────────────
rating_order = ["G", "TV-Y", "TV-Y7", "TV-Y7-FV", "PG", "TV-G",
                "TV-PG", "PG-13", "TV-14", "R", "TV-MA", "NR", "UR"]
rating_counts = df["rating"].value_counts().reindex(rating_order).dropna()

fig, ax = plt.subplots(figsize=(13, 5), facecolor=BG)
colors = [NETFLIX_RED if r in ["TV-MA", "R"] else "#555" for r in rating_counts.index]
bars = ax.bar(rating_counts.index, rating_counts.values, color=colors, edgecolor="none")
ax.set_facecolor(BG)
ax.set_title("Content Ratings Distribution", color=TEXT, fontsize=14, fontweight="bold")
ax.tick_params(colors=TEXT)
ax.set_ylabel("Count", color=TEXT)
for spine in ax.spines.values():
    spine.set_edgecolor("#333")
for bar in bars:
    if bar.get_height() > 0:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 15,
                str(int(bar.get_height())), ha="center", color=TEXT, fontsize=9)
plt.tight_layout()
plt.savefig("outputs/05_ratings.png", dpi=150, bbox_inches="tight", facecolor=BG)
print("✅  Saved outputs/05_ratings.png")
plt.close()

print("\n🎉  All charts saved to outputs/")

# ── 9. Key Insights (printed) ─────────────────────────────────────────────────
print("\n" + "="*52)
print("  KEY INSIGHTS")
print("="*52)
print(f"  Movies make up {counts['Movie']/counts.sum()*100:.1f}% of all titles")
print(f"  Most content added in: {int(df['year_added'].value_counts().idxmax())}")
print(f"  #1 producing country: {country_counts.index[0]}")
print(f"  Avg movie length: {movies['duration_num'].mean():.0f} min")
print(f"  Most common rating: {df['rating'].value_counts().idxmax()}")
print("="*52)
