# 🎬 Netflix Content Analysis

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0-150458?logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7-11557c)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Complete-E50914)

> **Exploratory data analysis of Netflix's global content library** — uncovering trends in content type, geography, genres, ratings, and growth over time.

---

## 📌 Overview

Netflix has grown from a DVD rental service to the world's largest streaming platform. This project dives into **8,000+ titles** to answer questions like:

- How has Netflix's library evolved over the years?
- Which countries produce the most content?
- What genres dominate, and for which content type?
- What's the typical runtime of a Netflix movie?
- Which age ratings are most common?

---

## 📊 Key Findings

| Finding | Detail |
|---------|--------|
| 🎥 Movies dominate | ~70% of all titles are movies |
| 📈 Peak growth | Most content added in 2019 |
| 🌍 US leads | USA produces far more content than any other country |
| 🎭 Top genre | International Movies & Dramas are most common |
| ⏱ Avg movie length | ~99 minutes |
| 🔞 Most common rating | TV-MA — Netflix skews toward mature audiences |

---

## 📁 Project Structure

```
netflix-analysis/
│
├── data/
│   └── netflix_titles.csv         # Source dataset (download from Kaggle)
│
├── notebooks/
│   └── netflix_analysis.ipynb     # Full walkthrough with narrative & visuals
│
├── outputs/
│   ├── 01_content_overview.png    # Movies vs TV Shows split
│   ├── 02_top_countries.png       # Top 15 producing countries
│   ├── 03_genre_heatmap.png       # Genre × content type heatmap
│   ├── 04_movie_duration.png      # Movie duration histogram
│   └── 05_ratings.png             # Ratings distribution
│
├── analysis.py                    # Standalone script (reproduces all charts)
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/vishnumutha1410/netflix-analysis.git
cd netflix-analysis
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Download the dataset
Get **Netflix Movies and TV Shows** from Kaggle:  
👉 https://www.kaggle.com/datasets/shivamb/netflix-shows

Place `netflix_titles.csv` inside the `data/` folder.

### 4. Run the analysis

**Option A — Python script** (generates all charts to `outputs/`):
```bash
python analysis.py
```

**Option B — Jupyter Notebook** (interactive, with narrative):
```bash
jupyter notebook notebooks/netflix_analysis.ipynb
```

---

## 📸 Sample Visualizations

### Content Split & Growth Over Time
![Content Overview](outputs/01_content_overview.png)

### Top 15 Content-Producing Countries
![Top Countries](outputs/02_top_countries.png)

### Genre × Content Type Heatmap
![Genre Heatmap](outputs/03_genre_heatmap.png)

### Movie Duration Distribution
![Movie Duration](outputs/04_movie_duration.png)

---

## 🛠 Tech Stack

- **Python 3.10+**
- **Pandas** — data wrangling and aggregation
- **Matplotlib** — custom Netflix-themed charts
- **Seaborn** — heatmaps and distribution plots
- **Jupyter** — interactive notebook environment

---

## 💡 Future Work

- [ ] NLP sentiment analysis on movie descriptions
- [ ] ML classifier to predict content ratings
- [ ] Compare Netflix catalog against IMDb scores
- [ ] Time-series forecast of content additions
- [ ] Interactive dashboard with Plotly/Dash

---

## 📄 Dataset

- **Source**: [Netflix Movies and TV Shows — Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows)
- **Collected**: As of mid-2021
- **Size**: ~8,800 rows × 12 columns

---

## 📝 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 🙋‍♂️ Author

**Your Name**  
[GitHub](https://github.com/YOUR_USERNAME) · [LinkedIn](https://linkedin.com/in/YOUR_PROFILE)

---

*If you found this useful, please ⭐ the repo!*
"# netflix-analysis" 
