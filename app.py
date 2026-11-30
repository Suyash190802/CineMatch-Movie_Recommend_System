import streamlit as st
import pandas as pd
import pickle
import requests
import html
import random
import textwrap

from pathlib import Path


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="CineMatch | Movie Discovery",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).resolve().parent

ALL_GENRES = [
    "Action", "Adventure", "Animation", "Comedy", "Crime", "Documentary",
    "Drama", "Family", "Fantasy", "History", "Horror", "Music", "Mystery",
    "Romance", "Science Fiction", "Thriller", "War", "Western",
]


def render_html(content):
    st.html(textwrap.dedent(content))


# ============================================================
# 2. CSS
# ============================================================

render_html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

.stApp { background:#090b12; color:#fff; font-family:'DM Sans',sans-serif; }
.block-container { max-width:1450px; padding-top:1rem; padding-bottom:2rem; }

header[data-testid="stHeader"], div[data-testid="stToolbar"],
div[data-testid="stDecoration"] { display:none !important; }
div[data-testid="stAppViewContainer"], section[data-testid="stMain"] { padding-top:0 !important; }
div[data-testid="stMainBlockContainer"] { padding-top:1rem !important; }

/* Animations */
@keyframes fadeUp { from {opacity:0; transform:translateY(16px);} to {opacity:1; transform:translateY(0);} }
@keyframes growBar { from {width:0;} }

/* Navbar */
.navbar { display:flex; justify-content:space-between; align-items:center; padding:15px 4px 30px; }
.brand { font-size:30px; font-weight:800; letter-spacing:-1px; }
.brand-accent { color:#e50914; }
.nav-label { color:#9ca3b5; font-size:11px; letter-spacing:2px; font-weight:700; }

/* Hero */
.hero { padding:50px 40px; border-radius:22px; border:1px solid #343040; margin-bottom:30px;
    background: radial-gradient(circle at 85% 20%, rgba(229,9,20,.25), transparent 38%),
                linear-gradient(120deg,#30121e,#171b29 72%); animation:fadeUp .6s ease both; }
.hero-badge { display:inline-block; color:#ff858b; background:rgba(229,9,20,.15);
    border:1px solid rgba(229,9,20,.2); border-radius:30px; padding:9px 15px;
    font-size:11px; font-weight:800; letter-spacing:1px; }
.hero-title { font-size:clamp(30px,4vw,46px); font-weight:800; letter-spacing:-1.5px;
    line-height:1.2; margin:22px 0 12px; }
.hero-description { color:#c0c5d1; font-size:16px; line-height:1.8; max-width:720px; }

.section-heading { font-size:25px; font-weight:800; margin-top:22px; margin-bottom:5px; }
.section-caption { color:#929bad; font-size:13px; margin-bottom:18px; }

/* Widget labels */
label, div[data-testid="stWidgetLabel"] p, div[data-testid="stCaptionContainer"] {
    color:#c0c5d1 !important; }

/* Select boxes / multiselect */
div[data-baseweb="select"] > div {
    background:#151a26 !important; border:1px solid #303748 !important;
    border-radius:9px; color:#fff !important; }
div[data-baseweb="select"] * { color:#fff; }
div[data-baseweb="select"] svg { fill:#c0c5d1; }
div[data-baseweb="select"] input { color:#fff !important; }
div[data-baseweb="select"] > div:focus-within { border-color:#e50914 !important; }
div[data-baseweb="tag"] { background:#e50914 !important; }
ul[role="listbox"], div[data-baseweb="popover"] > div { background:#151a26 !important; }
ul[role="listbox"] li { color:#fff !important; background:#151a26 !important; }
ul[role="listbox"] li:hover, ul[role="listbox"] li[aria-selected="true"] {
    background:#262d3d !important; }

/* Buttons (history chips, Save, Similar, Clear) */
div[data-testid="stButton"] button,
div[data-testid="stFormSubmitButton"] button,
div[data-testid="stDownloadButton"] button {
    background:#151a26 !important; color:#ffffff !important;
    border:1px solid #303748 !important; border-radius:9px;
    font-weight:600; transition:.2s ease; }
div[data-testid="stButton"] button *,
div[data-testid="stDownloadButton"] button * { color:#ffffff !important; }
div[data-testid="stButton"] button:hover,
div[data-testid="stDownloadButton"] button:hover {
    background:#222a3b !important; border-color:#e50914 !important; }
div[data-testid="stButton"] button[kind="primary"] {
    background:#e50914 !important; border-color:#e50914 !important; }
div[data-testid="stButton"] button[kind="primary"]:hover {
    background:#ff2633 !important; border-color:#ff2633 !important; }

/* Expanders (Poster Settings, About this movie) */
div[data-testid="stExpander"] details,
div[data-testid="stExpander"] summary {
    background:#111621 !important; color:#ffffff !important; border-radius:9px; }
div[data-testid="stExpander"] summary:hover { background:#1a2030 !important; }
div[data-testid="stExpander"] summary *,
div[data-testid="stExpander"] summary p { color:#ffffff !important; }
div[data-testid="stExpander"] summary svg { fill:#c0c5d1; color:#c0c5d1 !important; }

/* Checkbox + slider text */
div[data-testid="stCheckbox"] label p { color:#ffffff !important; }
div[data-testid="stSlider"] div[data-testid="stTickBarMin"],
div[data-testid="stSlider"] div[data-testid="stTickBarMax"] { color:#929bad; }

/* Cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background:#151a26; border:1px solid #303748; border-radius:14px; padding:9px;
    transition:border-color .2s ease, transform .2s ease; animation:fadeUp .5s ease both; }
div[data-testid="stVerticalBlockBorderWrapper"]:hover { border-color:#e50914; transform:translateY(-3px); }
div[data-testid="stImage"] img { border-radius:9px; object-fit:cover; }

.movie-title { font-size:15px; font-weight:700; line-height:1.5; min-height:45px; margin-top:12px; }
.match-row { display:flex; justify-content:space-between; color:#ffc857; font-size:12px;
    font-weight:700; margin-top:8px; }
.match-track { height:6px; background:#262d3d; border-radius:6px; overflow:hidden; margin-top:6px; }
.match-fill { height:100%; background:linear-gradient(90deg,#e50914,#ffc857);
    border-radius:6px; animation:growBar .9s ease both; }
.movie-meta { color:#aab2c3; font-size:12px; margin:8px 0; }

.poster-placeholder { width:100%; height:285px; box-sizing:border-box; border-radius:10px; padding:15px;
    background: radial-gradient(circle at 50% 30%, rgba(229,9,20,.3), transparent 60%),
                linear-gradient(145deg,#272d3c,#111521);
    display:flex; flex-direction:column; align-items:center; justify-content:center;
    text-align:center; overflow:hidden; }
.poster-icon { font-size:48px; margin-bottom:18px; }
.poster-name { font-size:17px; font-weight:800; line-height:1.5; }
.poster-caption { color:#aab2c3; font-size:10px; letter-spacing:1.5px; margin-top:15px; }

div[data-testid="stExpander"] { border:1px solid #303748; border-radius:9px; background:#111621; }
div[data-testid="stTabs"] button { font-weight:700; }

.empty-state { text-align:center; padding:35px 15px; margin-top:25px; background:#151a26;
    border:1px solid #303748; border-radius:15px; }
.empty-icon { font-size:40px; }
.empty-title { font-size:21px; font-weight:800; margin:12px 0; }
.empty-description { color:#929bad; font-size:13px; }

.stat-pill { display:inline-block; background:#151a26; border:1px solid #303748; color:#c0c5d1;
    border-radius:30px; padding:6px 14px; font-size:12px; margin:0 8px 8px 0; }

.footer { border-top:1px solid #303748; text-align:center; color:#929bad;
    padding:30px 10px; margin-top:55px; font-size:12px; line-height:2; }
.footer-brand { color:#fff; font-size:23px; font-weight:800; }
.footer-brand span { color:#e50914; }

@media (max-width:700px) {
    .hero { padding:30px 22px; } .nav-label { display:none; }
    .brand { font-size:25px; } .hero-description { font-size:14px; }
}
</style>
""")


# ============================================================
# 3. LOAD MODEL
# ============================================================

@st.cache_resource
def load_model():
    movies_path = BASE_DIR / "movies.pkl"
    similarity_path = BASE_DIR / "similarity.pkl"

    if not movies_path.exists():
        raise FileNotFoundError("movies.pkl not found in project directory.")
    if not similarity_path.exists():
        raise FileNotFoundError("similarity.pkl not found in project directory.")

    with open(movies_path, "rb") as f:
        movies = pickle.load(f)
    with open(similarity_path, "rb") as f:
        similarity_matrix = pickle.load(f)

    movies = movies.reset_index(drop=True)

    missing = {"title", "movie_id"} - set(movies.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    if similarity_matrix.shape != (len(movies), len(movies)):
        raise ValueError("Similarity matrix and movie dataset dimensions do not match.")

    return movies, similarity_matrix


try:
    df, similarity = load_model()
except Exception as error:
    st.error(f"Model loading failed: {error}")
    st.stop()


try:
    TMDB_API_KEY = st.secrets.get("TMDB_API_KEY", "")
except (FileNotFoundError, KeyError):
    TMDB_API_KEY = ""


# ============================================================
# 4. DATA HELPERS
# ============================================================

def safe_text(value, default="Not available"):
    if value is None:
        return default
    try:
        if pd.isna(value):
            return default
    except (TypeError, ValueError):
        pass
    value = str(value).strip()
    return value if value else default


@st.cache_data(show_spinner=False)
def available_genres():
    if "genres" not in df.columns:
        return []
    text = df["genres"].astype(str)
    return [g for g in ALL_GENRES if text.str.contains(g, case=False, regex=False).any()]


@st.cache_data(ttl=86400, show_spinner=False)
def fetch_poster(movie_id, movie_title, api_key):
    if not api_key:
        return None

    base_url = "https://api.themoviedb.org/3"
    details = {}

    try:
        response = requests.get(
            f"{base_url}/movie/{int(movie_id)}",
            params={"api_key": api_key}, timeout=4,
        )
        if response.status_code == 200:
            details = response.json()

        if not details.get("poster_path"):
            response = requests.get(
                f"{base_url}/search/movie",
                params={"api_key": api_key, "query": movie_title}, timeout=4,
            )
            if response.status_code != 200:
                return None

            results = response.json().get("results", [])
            match = next(
                (i for i in results
                 if i.get("title", "").casefold() == movie_title.casefold()
                 and i.get("poster_path")),
                None,
            ) or next((i for i in results if i.get("poster_path")), None)
            details = match or {}

        poster_path = details.get("poster_path")
        if not poster_path:
            return None

        image_response = requests.get(
            f"https://image.tmdb.org/t/p/w500{poster_path}", timeout=5
        )
        if image_response.status_code == 200:
            return image_response.content

    except (requests.RequestException, ValueError, TypeError, KeyError):
        return None

    return None


@st.cache_data(show_spinner=False)
def ranked_neighbours(movie_title, pool=40):
    """Top `pool` most similar movies as (row_index, score) tuples."""
    matches = df.index[df["title"] == movie_title]
    if len(matches) == 0:
        return []

    index = int(matches[0])
    scores = sorted(enumerate(similarity[index]), key=lambda x: x[1], reverse=True)

    return [
        (i, float(s)) for i, s in scores if i != index
    ][:pool]


def recommend(movie_title, count, genre_filter, sort_by, min_score):
    results = []
    for idx, score in ranked_neighbours(movie_title):
        if score < min_score:
            continue
        row = df.iloc[idx]
        if genre_filter:
            g = safe_text(row.get("genres"), "").lower()
            if not any(f.lower() in g for f in genre_filter):
                continue
        results.append((row, score))
        if len(results) == count:
            break

    if sort_by == "Title (A–Z)":
        results.sort(key=lambda x: safe_text(x[0].get("title")).lower())
    return results


# ============================================================
# 5. SESSION STATE + CALLBACKS
# ============================================================

movie_list = sorted(df["title"].dropna().astype(str).unique().tolist())
if not movie_list:
    st.error("No movies found in your dataset.")
    st.stop()

if "movie_select" not in st.session_state:
    st.session_state["movie_select"] = "Avatar" if "Avatar" in movie_list else movie_list[0]
st.session_state.setdefault("history", [])
st.session_state.setdefault("watchlist", [])


def pick_movie(title):
    st.session_state["movie_select"] = title


def surprise_me():
    st.session_state["movie_select"] = random.choice(movie_list)


def toggle_watchlist(title):
    wl = st.session_state["watchlist"]
    if title in wl:
        wl.remove(title)
    else:
        wl.append(title)


def clear_history():
    st.session_state["history"] = []


# ============================================================
# 6. UI COMPONENTS
# ============================================================

def display_poster(movie, use_tmdb):
    title = safe_text(movie.get("title"), "Unknown movie")

    if use_tmdb and TMDB_API_KEY:
        poster = fetch_poster(movie.get("movie_id"), title, TMDB_API_KEY)
        if poster:
            st.image(poster, use_container_width=True)
            return

    render_html(f"""
        <div class="poster-placeholder">
            <div class="poster-icon">🎬</div>
            <div class="poster-name">{html.escape(title)}</div>
            <div class="poster-caption">CINEMATCH MOVIE COLLECTION</div>
        </div>
    """)


def movie_card(movie, score, key_prefix, use_tmdb, show_score=True):
    title = safe_text(movie.get("title"), "Unknown movie")
    uid = f"{key_prefix}_{safe_text(movie.get('movie_id'), title)}"

    with st.container(border=True):
        display_poster(movie, use_tmdb)

        render_html(f'<div class="movie-title">{html.escape(title)}</div>')

        if show_score:
            pct = max(0.0, min(score, 1.0)) * 100
            render_html(f"""
                <div class="match-row"><span>✦ Match</span><span>{pct:.0f}%</span></div>
                <div class="match-track"><div class="match-fill" style="width:{pct:.0f}%"></div></div>
            """)

        genres = safe_text(movie.get("genres"), "Genre information unavailable")
        render_html(f'<div class="movie-meta">🎭 {html.escape(genres)}</div>')

        saved = title in st.session_state["watchlist"]
        c1, c2 = st.columns(2)
        with c1:
            st.button(
                "❤️ Saved" if saved else "🤍 Save",
                key=f"wl_{uid}", use_container_width=True,
                on_click=toggle_watchlist, args=(title,),
                type="primary" if saved else "secondary",
            )
        with c2:
            st.button(
                "🔍 Similar", key=f"go_{uid}", use_container_width=True,
                on_click=pick_movie, args=(title,),
                help="Find movies similar to this one",
            )

        with st.expander("About this movie"):
            st.write(safe_text(movie.get("overview"), "Description unavailable."))
            st.caption(f"Movie ID: {movie.get('movie_id', 'N/A')}")


def card_grid(items, key_prefix, use_tmdb, per_row=5, show_score=True):
    for start in range(0, len(items), per_row):
        row = items[start:start + per_row]
        cols = st.columns(per_row, gap="medium")
        for col, (movie, score) in zip(cols, row):
            with col:
                movie_card(movie, score, key_prefix, use_tmdb, show_score)


# ============================================================
# 7. HEADER
# ============================================================

render_html("""
    <div class="navbar">
        <div class="brand">🎬 Cine<span class="brand-accent">Match</span></div>
        <div class="nav-label">MOVIE DISCOVERY PLATFORM</div>
    </div>
    <div class="hero">
        <div class="hero-badge">✦ YOUR PERSONAL MOVIE DISCOVERY</div>
        <div class="hero-title">Find your next favourite movie.</div>
        <div class="hero-description">
            Pick a movie you love and get instant recommendations. Tune the results with
            filters, jump from one recommendation to the next, and build your own watchlist.
        </div>
    </div>
    <div class="section-heading">Explore Movies</div>
    <div class="section-caption">Results update instantly as you change any control.</div>
""")


# ============================================================
# 8. CONTROLS (no submit button, everything is live)
# ============================================================

top_l, top_r = st.columns([5, 1], vertical_alignment="bottom")
with top_l:
    st.selectbox("🎥 Search or select a movie", movie_list, key="movie_select")
with top_r:
    st.button("🎲 Surprise me", on_click=surprise_me, use_container_width=True, type="primary")

f1, f2, f3, f4 = st.columns([2, 2, 1.5, 1.5])
with f1:
    count = st.slider("Number of recommendations", 3, 15, 5)
with f2:
    genre_filter = st.multiselect(
        "Filter by genre", available_genres(), placeholder="Any genre"
    )
with f3:
    sort_by = st.selectbox("Sort by", ["Best match", "Title (A–Z)"])
with f4:
    min_pct = st.slider("Min match %", 0, 90, 0, step=5)

with st.expander("⚙️ Poster Settings"):
    use_tmdb = st.checkbox(
        "Enable TMDB poster fetching",
        value=bool(TMDB_API_KEY),
        disabled=not bool(TMDB_API_KEY),
    )
    if not TMDB_API_KEY:
        st.info("TMDB API key is not configured. Offline poster placeholders will be displayed.")


# ============================================================
# 9. RECENT HISTORY (clickable chips)
# ============================================================

selected_movie = st.session_state["movie_select"]

history = st.session_state["history"]
if selected_movie in history:
    history.remove(selected_movie)
history.insert(0, selected_movie)
del history[6:]

if len(history) > 1:
    st.caption("🕘 Recently explored")
    chip_cols = st.columns(len(history[1:]) + 1)
    for col, title in zip(chip_cols, history[1:]):
        with col:
            st.button(
                title if len(title) < 22 else title[:20] + "…",
                key=f"hist_{title}", on_click=pick_movie, args=(title,),
                use_container_width=True, help=title,
            )
    with chip_cols[-1]:
        st.button("Clear", key="clear_hist", on_click=clear_history, use_container_width=True)


# ============================================================
# 10. RESULTS
# ============================================================

results = recommend(selected_movie, count, genre_filter, sort_by, min_pct / 100)

tab_rec, tab_chart, tab_watch = st.tabs([
    "🍿 Recommendations",
    "📊 Similarity chart",
    f"❤️ Watchlist ({len(st.session_state['watchlist'])})",
])

with tab_rec:
    render_html(f"""
        <div class="section-heading">🍿 Recommended For You</div>
        <div class="section-caption">Because you liked {html.escape(selected_movie)}</div>
    """)

    if results:
        avg = sum(s for _, s in results) / len(results)
        pills = f"""
            <span class="stat-pill">🎯 {len(results)} results</span>
            <span class="stat-pill">📈 Avg match {avg * 100:.0f}%</span>
            <span class="stat-pill">🏆 Top match {results[0][1] * 100 if sort_by == 'Best match' else max(s for _, s in results) * 100:.0f}%</span>
        """
        if genre_filter:
            pills += f'<span class="stat-pill">🎭 {html.escape(", ".join(genre_filter))}</span>'
        render_html(pills)

        card_grid(results, "rec", use_tmdb)
        st.caption(
            "Match % reflects model similarity, not movie ratings or guaranteed viewer preferences."
        )
    else:
        render_html("""
            <div class="empty-state">
                <div class="empty-icon">🎞️</div>
                <div class="empty-title">No matches with these filters.</div>
                <div class="empty-description">
                    Try removing a genre or lowering the minimum match %.
                </div>
            </div>
        """)

with tab_chart:
    if results:
        chart_df = pd.DataFrame(
            {
                "Movie": [safe_text(m.get("title")) for m, _ in results],
                "Similarity": [round(s, 3) for _, s in results],
            }
        ).set_index("Movie")
        st.bar_chart(chart_df, horizontal=True, color="#e50914")
        with st.expander("View data table"):
            st.dataframe(chart_df, use_container_width=True)
    else:
        st.info("Nothing to chart yet.")

with tab_watch:
    wl_titles = st.session_state["watchlist"]
    if wl_titles:
        wl_items = []
        for t in wl_titles:
            hit = df[df["title"] == t]
            if len(hit):
                wl_items.append((hit.iloc[0], 0.0))
        card_grid(wl_items, "wl", use_tmdb, show_score=False)

        st.download_button(
            "⬇️ Download watchlist (CSV)",
            pd.DataFrame({"title": wl_titles}).to_csv(index=False),
            file_name="cinematch_watchlist.csv",
            mime="text/csv",
        )
    else:
        render_html("""
            <div class="empty-state">
                <div class="empty-icon">🤍</div>
                <div class="empty-title">Your watchlist is empty.</div>
                <div class="empty-description">
                    Tap “Save” on any recommendation to keep it here.
                </div>
            </div>
        """)


# ============================================================
# 11. FOOTER
# ============================================================

render_html("""
    <div class="footer">
        <div class="footer-brand">🎬 Cine<span>Match</span></div>
        Discover. Recommend. Enjoy.<br>
        Built with Python, Pandas, Scikit-learn and Streamlit.<br><br>
        This product uses the TMDB API but is not endorsed or certified by TMDB.
    </div>
""")