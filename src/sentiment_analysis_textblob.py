import os
from textblob import TextBlob

# تحديد مسارات المجلدات
base_path = "txt_sentoken"
pos_dir = os.path.join(base_path, "pos")
neg_dir = os.path.join(base_path, "neg")

def analyze_folder(path, label):
    results = []
    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
            blob = TextBlob(text)
            sentiment = blob.sentiment
            results.append({
                "file": filename,
                "label": label,
                "polarity": sentiment.polarity,
                "subjectivity": sentiment.subjectivity
            })
    return results

print("Analyzing positive reviews...")
positive = analyze_folder(pos_dir, "positive")

print("Analyzing negative reviews...")
negative = analyze_folder(neg_dir, "negative")

all_reviews = positive + negative

print("\nSample results:")
for r in all_reviews[:10]:
    print(f"{r['label'].upper()} | {r['file']} | Polarity: {r['polarity']:.3f} | Subjectivity: {r['subjectivity']:.3f}")

avg_pos = sum(r['polarity'] for r in positive) / len(positive)
avg_neg = sum(r['polarity'] for r in negative) / len(negative)

print("\nAverage sentiment values:")
print(f"Positive average polarity: {avg_pos:.3f}")
print(f"Negative average polarity: {avg_neg:.3f}")
