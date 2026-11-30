# CineMatch-Movie_Recommend_System
CineMatch 🎬 – A Machine Learning-based movie recommendation system that uses content-based filtering to suggest similar movies based on user preferences. Built with Python, Pandas, Scikit-learn, Streamlit and TMDB API.

# 🎬 CineMatch – Movie Recommendation System

### Discover. Recommend. Enjoy. 🍿

CineMatch is a Machine Learning-based Movie Recommendation System that helps users discover movies similar to their favourites using **Content-Based Filtering**.

It analyzes movie metadata such as genres, keywords, cast, crew, and descriptions to recommend movies based on similarity.

---

## 🚀 Features

- 🎥 **Movie Selection:** Search and select movies from a collection.
- 🤖 **Smart Recommendations:** Recommends the top 5 similar movies using a similarity-based ML algorithm.
- 🎭 **Content-Based Filtering:** Uses movie metadata to identify similar movies.
- 📊 **Similarity Scores:** Displays similarity scores for recommended movies.
- 🖼️ **Movie Posters:** Integrates TMDB API for dynamic movie poster retrieval.
- 📱 **Interactive UI:** Built with Streamlit with a cinematic dark-themed interface.
- 📖 **Movie Information:** Displays movie descriptions and genres.
- 🔄 **Offline Fallback:** Provides poster placeholders when TMDB is unavailable.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning and similarity calculations |
| Streamlit | Web application and UI |
| Pickle | Model and dataset serialization |
| TMDB API | Movie posters and metadata retrieval |

---

## 🧠 How It Works

CineMatch uses a Content-Based Filtering approach.

1. **Data Collection:** Uses movie metadata including genres, keywords, cast, crew, and overview.
2. **Data Preprocessing:** Combines relevant movie attributes into a single text representation.
3. **Feature Extraction:** Converts movie metadata into numerical feature vectors.
4. **Similarity Calculation:** Uses cosine similarity to calculate relationships between movies.
5. **Recommendation:** Finds the top 5 most similar movies based on the selected movie.
6. **Visualization:** Displays recommendations through an interactive Streamlit interface.

### Recommendation Workflow

```text
        Movie Dataset
              |
              v
       Data Preprocessing
              |
              v
       Feature Extraction
              |
              v
       Similarity Matrix
              |
              v
      User Selects Movie
              |
              v
      Similarity Calculation
              |
              v
       Top 5 Recommendations
              |
              v
       Streamlit Interface
```

---

## 📂 Project Structure

```text
CineMatch/
│
├── app.py
│
├── movies.pkl
├── similarity.pkl
│
├── requirements.txt
│
├── .streamlit/
│   └── secrets.toml
│
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/CineMatch-Movie-Recommendation-System.git
```

### 2. Navigate to Project Directory

```bash
cd CineMatch-Movie-Recommendation-System
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure TMDB API (Optional)

Create a `.streamlit/secrets.toml` file:

```toml
TMDB_API_KEY = "YOUR_TMDB_API_KEY"
```

TMDB integration is optional. The application can still generate movie recommendations without an API key.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

---

## 🔑 TMDB API Integration

CineMatch uses The Movie Database (TMDB) API to retrieve movie posters and additional movie information.

To configure:

1. Create an account on [TMDB](https://www.themoviedb.org/).
2. Visit your API settings.
3. Generate an API key.
4. Add the key to `.streamlit/secrets.toml`.

**Note:** Poster retrieval requires network connectivity to TMDB. If the API is unavailable, the application uses offline poster placeholders.

---

## 📸 Application Screenshots

Add your application screenshots here.

```text
screenshots/
    home.png
    recommendations.png
```

Example:

```markdown
![CineMatch Home Page](screenshots/home.png)

![Movie Recommendations](screenshots/recommendations.png)
```

---

## 🔮 Future Improvements

- [ ] Add user authentication and personalized watchlists.
- [ ] Implement genre-based movie filtering.
- [ ] Add movie ratings and release-year filters.
- [ ] Improve movie poster retrieval and caching.
- [ ] Add a dedicated movie details page.
- [ ] Deploy the application on Streamlit Community Cloud.
- [ ] Explore hybrid recommendation techniques.

---

## 📚 Learning Outcomes

Through this project, I explored:

- Content-Based Recommendation Systems.
- Feature extraction and similarity calculations.
- Cosine Similarity.
- Data preprocessing using Pandas.
- Integrating external REST APIs.
- Building interactive ML applications using Streamlit.
- Model serialization and loading using Pickle.

---

## ⚠️ Disclaimer

This project is developed for educational and portfolio purposes.

This product uses the TMDB API but is not endorsed or certified by TMDB.

---

## 👨‍💻 Author

**Suyash Choudhary**

GitHub: [Your GitHub Profile](https://github.com/YOUR_USERNAME)

---

### ⭐ If you like this project, consider giving it a star!

