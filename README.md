# Steam Market Intelligence: Genre Opportunities & Pricing Strategy

**Author:** Costinas Remus  
**Tools:** Python · MySQL · SQL · Power BI  
**Data Source:** Steam Web API (live data, 1,950 games across 2010–2024)

---

## The Business Question

> *"If a mid-sized gaming publisher wants to release a new PC game, which genre should they target — and what price point gives them the best chance of strong player reception?"*

This project simulates a real market entry report for a fictional gaming publisher looking to greenlight their next title. Every insight is backed by data pulled directly from Steam's live API.

---

## Dashboard Preview

![Steam Market Intelligence Dashboard](dashboard_preview.png)

---

## Tools & Technologies

| Tool | Purpose |
|------|---------|
| Python | Connected to Steam Web API, fetched live game data |
| MySQL | Stored and structured 1,950 games in a relational database |
| SQL | Wrote 6+ analytical queries to extract business insights |
| Power BI | Built interactive dashboard to visualize findings |
| GitHub | Version control and project documentation |

---

## Data Pipeline

```
Steam Web API → Python (requests) → MySQL Database → SQL Analysis → Power BI Dashboard
```

Data was collected using Steam's `IStoreService/GetAppList` endpoint across three different release eras (2010–2015, 2017–2019, 2021–2023) to ensure a representative, mixed sample of 1,950 games. A rate limit of 1 second per request was implemented to respect Steam's API guidelines.

---

## Key Findings

### 1. Genre Opportunity
**Action, Adventure, Indie, RPG** is the highest-rated genre combination with a **96.8% positive review rate**, yet remains significantly less saturated than pure Action titles (127 games). Genres like **Indie, Simulation** and **Adventure, Indie, Simulation** also show 94–96% satisfaction with minimal competition — representing clear market gaps.

### 2. Pricing Sweet Spot
Games priced **$5–$10** achieve the highest player satisfaction rate at **94.8% positive reviews** — outperforming both free games (85.3%) and premium titles above $30 (44.3%). The data suggests players respond best to mid-range pricing that signals quality without raising expectations too high.

### 3. Market Trend
Player satisfaction hit a significant low in **2017** (68.4%) as the market flooded with low-quality titles, followed by a strong recovery in **2019** (92.5%). The market has stabilized in recent years (2022–2024) at around 88–89%, suggesting a healthier, more quality-focused environment.

---

## Final Recommendation

> *A publisher entering the Steam market should target an **Indie/Adventure/RPG title priced between $5–$10**. This combination sits at the intersection of high player satisfaction and low market saturation — maximizing the chance of a well-received launch while avoiding the oversaturated Action genre.*

---

## How to Run This Project

### Requirements
- Python 3.x
- MySQL 8.0+
- Power BI Desktop
- Steam API Key (free at steamcommunity.com/dev/apikey)

### Steps

**1. Set up the database**
```sql
CREATE DATABASE steam_analysis;
```

**2. Install Python dependencies**
```bash
pip install requests mysql-connector-python
```

**3. Configure the script**

Open `steam_fetch.py` and replace:
```python
API_KEY = "YOUR_STEAM_API_KEY"
password = "YOUR_MYSQL_PASSWORD"
```

**4. Run the data collection script**
```bash
python steam_fetch.py
```

**5. Open the dashboard**

Open `steam_market_intelligence.pbix` in Power BI Desktop.

---

## What I Learned

- How to connect to a **live REST API** and handle pagination, rate limiting, and error handling in Python
- How to design and populate a **relational database** from scratch using real-world data
- How to write **analytical SQL queries** that answer genuine business questions rather than just retrieve data
- How to translate raw data into a **visual business narrative** using Power BI
- The importance of **data sampling strategy** — fetching games across multiple eras to avoid recency or legacy bias in the dataset

---

## Project Structure

```
steam-market-intelligence/
│
├── steam_fetch.py              # Python script to fetch data from Steam API
├── steam_market_intelligence.pbix  # Power BI dashboard file
├── steam_market_intelligence.pdf   # Static dashboard export
├── genre_analysis.csv          # Genre satisfaction analysis
├── price_analysis.csv          # Price range analysis
├── year_trends.csv             # Year-over-year market trends
├── market_opportunity.csv      # Market opportunity matrix
└── README.md                   # Project documentation
```

---

*Built as a portfolio project by Costinas Remus — Junior Data Analyst*  
*GitHub: github.com/remus-costinas*
