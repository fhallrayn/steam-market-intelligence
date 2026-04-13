import requests
import mysql.connector
import time

API_KEY = "1D724CDAEE04759B9A0EB56DB4A94F76"

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="monitor75",
    database="steam_analysis"
)
cursor = db.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS games (
        appid INT PRIMARY KEY,
        name VARCHAR(255),
        price DECIMAL(10,2),
        positive_reviews INT,
        negative_reviews INT,
        genres VARCHAR(255),
        release_date VARCHAR(50)
    )
""")
db.commit()

# 3 different eras to get a mixed dataset
eras = [
    {"last_appid": 100000,  "label": "Early era (2010-2015)"},
    {"last_appid": 800000,  "label": "Mid era (2017-2019)"},
    {"last_appid": 1800000, "label": "Recent era (2021-2023)"},
]

total_count = 0

for era in eras:
    print(f"\nFetching {era['label']}...")
    response = requests.get(
        f"https://api.steampowered.com/IStoreService/GetAppList/v1/?key={API_KEY}&max_results=700&include_games=true&include_dlc=false&include_software=false&last_appid={era['last_appid']}",
        timeout=10
    )

    if response.status_code != 200:
        print(f"Failed to fetch app list: {response.status_code}")
        continue

    apps = response.json().get("response", {}).get("apps", [])
    print(f"Got {len(apps)} apps to process...")

    era_count = 0
    for app in apps:
        if era_count >= 650:
            break
        appid = app["appid"]
        try:
            detail_url = f"https://store.steampowered.com/api/appdetails?appids={appid}&cc=us&l=en"
            r = requests.get(detail_url, timeout=10)
            if r.status_code != 200:
                continue
            data = r.json()
            if not data[str(appid)]["success"]:
                continue
            game = data[str(appid)]["data"]
            if game.get("type") != "game":
                continue
            name = game.get("name", "")
            price = game.get("price_overview", {}).get("final", 0) / 100
            genres = ", ".join([g["description"] for g in game.get("genres", [])])
            release_date = game.get("release_date", {}).get("date", "")
            review_url = f"https://store.steampowered.com/appreviews/{appid}?json=1"
            rev = requests.get(review_url, timeout=10).json()
            positive = rev.get("query_summary", {}).get("total_positive", 0)
            negative = rev.get("query_summary", {}).get("total_negative", 0)
            cursor.execute("""
                INSERT IGNORE INTO games (appid, name, price, positive_reviews, negative_reviews, genres, release_date)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (appid, name, price, positive, negative, genres, release_date))
            db.commit()
            era_count += 1
            total_count += 1
            print(f"[{total_count}] Saved: {name} ({era['label']})")
            time.sleep(1.0)
        except Exception as e:
            continue

    print(f"Era complete — {era_count} games saved.")

print(f"\nAll done! {total_count} games saved to MySQL across all eras.")
cursor.close()
db.close()