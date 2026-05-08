print("\nMultilingual Customer Feedback Analyzer\n")

# Read reviews
with open("reviews.txt", "r", encoding="utf-8") as file:
    reviews = file.readlines()

positive_keywords = ["good", "excellent", "great", "amazing", "love"]
negative_keywords = ["bad", "poor", "worst", "hate", "slow"]

positive = 0
negative = 0

themes = {
    "delivery": 0,
    "quality": 0,
    "price": 0,
    "support": 0
}

print("Analyzing Reviews...\n")

for review in reviews:
    text = review.lower()

    # Sentiment analysis
    if any(word in text for word in positive_keywords):
        positive += 1

    if any(word in text for word in negative_keywords):
        negative += 1

    # Theme clustering
    for theme in themes:
        if theme in text:
            themes[theme] += 1

# Generate insights
print("========== PRODUCT INSIGHTS ==========\n")

print(f"Positive Reviews: {positive}")
print(f"Negative Reviews: {negative}\n")

print("Theme Analysis:")
for theme, count in themes.items():
    print(f"- {theme.title()}: {count}")

# Save insights
with open("insights.txt", "w", encoding="utf-8") as file:
    file.write("Customer Feedback Insights\n")
    file.write(f"Positive Reviews: {positive}\n")
    file.write(f"Negative Reviews: {negative}\n")

print("\nInsights saved to insights.txt")
print("======================================")