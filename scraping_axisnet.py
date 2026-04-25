from google_play_scraper import reviews, Sort
import pandas as pd

all_reviews = []
continuation_token = None

while len(all_reviews) < 10000:
    result, continuation_token = reviews(
        'com.axis.net',   # ID AXISnet
        lang='id',
        country='id',
        sort=Sort.NEWEST,
        count=min(1000, 10000 - len(all_reviews)),
        continuation_token=continuation_token
    )
    if not result:
        break
    all_reviews.extend(result)
    print(f"Sudah mengambil {len(all_reviews)} review...")

result = all_reviews

data = []

for r in result:
    data.append({
        'review': r['content'],
        'rating': r['score'],
        'date': r['at']
    })

df = pd.DataFrame(data)
df.to_csv('axisnet_reviews.csv', index=False)

print("Scraping selesai! Data tersimpan di axisnet_reviews.csv")