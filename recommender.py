"""سیستم پیشنهاددهنده فیلم (ترکیبی: محتوامحور + فیلترینگ مشارکتی)
فقط با کتابخانه استاندارد پایتون. داده‌ها نمونه و ساختگی هستند."""
import sys
from math import sqrt
import sys
import arabic_reshaper
from bidi.algorithm import get_display

def fa(text):
    reshaped_text = arabic_reshaper.reshape(str(text))
    return get_display(reshaped_text)

# فیلم -> ژانرها
MOVIES = {
    "Inception": {"SciFi", "Action", "Thriller"},
    "Interstellar": {"SciFi", "Drama", "Adventure"},
    "The Matrix": {"SciFi", "Action"},
    "The Dark Knight": {"Action", "Crime", "Thriller"},
    "Se7en": {"Crime", "Thriller", "Mystery"},
    "Titanic": {"Romance", "Drama"},
    "The Notebook": {"Romance", "Drama"},
    "Toy Story": {"Animation", "Comedy", "Adventure"},
    "Up": {"Animation", "Adventure", "Drama"},
    "The Hangover": {"Comedy"},
}

# کاربر -> امتیازها (۱ تا ۵)
RATINGS = {
    "Ali":   {"Inception": 5, "The Matrix": 5, "The Dark Knight": 4, "Titanic": 2},
    "Sara":  {"Titanic": 5, "The Notebook": 5, "Up": 4, "Inception": 2},
    "Reza":  {"Inception": 4, "Interstellar": 5, "The Matrix": 4, "Se7en": 4},
    "Mina":  {"Toy Story": 5, "Up": 5, "The Hangover": 3, "Interstellar": 4},
    "Nima":  {"The Dark Knight": 5, "Se7en": 5, "Inception": 4, "The Hangover": 2},
}

def cosine(a, b):
    """شباهت کسینوسی دو بردار به شکل دیکشنری"""
    dot = sum(a[k] * b[k] for k in a.keys() & b.keys())
    norm = sqrt(sum(v * v for v in a.values())) * sqrt(sum(v * v for v in b.values()))
    return dot / norm if norm else 0.0

def content_scores(user):
    """علاقه کاربر به ژانرها؛ امتیاز بالای ۳ مثبت و زیر ۳ منفی است"""
    profile = {}
    for movie, r in RATINGS[user].items():
        for g in MOVIES[movie]:
            profile[g] = profile.get(g, 0) + (r - 3)
    return {m: max(0.0, cosine(profile, dict.fromkeys(g, 1)))
            for m, g in MOVIES.items() if m not in RATINGS[user]}

def collaborative_scores(user):
    """میانگین وزنی امتیاز کاربران دیگر، با وزن شباهت"""
    sims = {u: cosine(RATINGS[user], r) for u, r in RATINGS.items() if u != user}
    scores = {}
    for m in MOVIES:
        if m in RATINGS[user]:
            continue
        raters = [u for u in sims if m in RATINGS[u]]
        total = sum(sims[u] for u in raters)
        if total:
            scores[m] = sum(sims[u] * RATINGS[u][m] for u in raters) / total / 5
    return scores

def recommend(user, n=3, alpha=0.5):
    """alpha سهم روش محتوامحور است"""
    c, f = content_scores(user), collaborative_scores(user)
    final = {m: alpha * c[m] + (1 - alpha) * f.get(m, 0) for m in c}
    return sorted(final.items(), key=lambda x: -x[1])[:n]

def show(user):
    print("\n" + "=" * 55)
    print(fa(f"کاربر: {user}"))

    print(fa("امتیازهای قبلی:"))
    for movie, rating in RATINGS[user].items():
        print(f"  {movie}: {rating}")

    print("\n" + fa("پیشنهادهای فیلم:"))

    for i, (movie, score) in enumerate(recommend(user), 1):
        genres = "، ".join(sorted(MOVIES[movie]))

        print(f"  {i}. {movie}")
        print(f"     {fa('امتیاز پیشنهاد:')} {score:.2f}")
        print(f"     {fa('ژانر:')} {fa(genres)}")

    print("=" * 55)

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")

    print("\n" + "=" * 55)
    print(fa("سیستم هوشمند پیشنهاددهنده فیلم"))
    print("=" * 55)

    for user in RATINGS:
        show(user)
