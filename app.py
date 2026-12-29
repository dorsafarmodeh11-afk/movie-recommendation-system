
import streamlit as st
from recommender import RATINGS, MOVIES, recommend

# تنظیمات صفحه
st.set_page_config(
    page_title="سیستم پیشنهاددهنده فیلم",
    page_icon="🎬",
    layout="centered"
)

# طراحی و راست چین کردن صفحه
st.markdown("""
<style>
html, body, [class*="css"] {
    direction: rtl;
    text-align: right;
}
.main {
    direction: rtl;
}
.movie-card {
    direction: rtl;
    text-align: right;
    padding: 18px;
    margin: 12px 0;
    border: 1px solid #cccccc;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# عنوان برنامه
st.title("🎬 سیستم هوشمند پیشنهاددهنده فیلم")

st.markdown("""
این سیستم با استفاده از دو روش یادگیری ماشین،
فیلم‌های مناسب هر کاربر را پیشنهاد می‌دهد:
""")

st.markdown("""
- روش محتوامحور (Content-Based)
- فیلترینگ مشارکتی (Collaborative Filtering)
""")

st.divider()

# انتخاب کاربر
st.subheader("انتخاب کاربر")

user = st.selectbox(
    "کاربر موردنظر را انتخاب کنید:",
    list(RATINGS.keys())
)

# نمایش امتیازهای قبلی
st.subheader("امتیازهای قبلی کاربر")

for movie, rating in RATINGS[user].items():
    st.write(f"🎞️ {movie} — امتیاز: {rating} از ۵")

st.divider()

# اجرای سیستم پیشنهاددهنده
if st.button("🎬 اجرای سیستم و دریافت پیشنهادها"):

    results = recommend(user, n=3, alpha=0.5)

    st.subheader("فیلم‌های پیشنهادی برای شما")

    if results:
        for i, (movie, score) in enumerate(results, 1):

            genres = "، ".join(sorted(MOVIES[movie]))

            st.markdown(
                f"""
                <div class="movie-card">
                    <h3>🎥 پیشنهاد شماره {i}: {movie}</h3>
                    <p>امتیاز پیشنهاد: {score:.2f}</p>
                    <p>ژانر: {genres}</p>
                </div>
                """,
                unsafe_allow_html=True
            )
    else:
        st.info("پیشنهادی برای این کاربر وجود ندارد.")

st.divider()

st.caption("پروژه دانشگاهی | پیاده‌سازی با زبان Python")
