# Book Recommender

Flask web app that suggests five books similar to one you name.

## How it works

1. The home page lists popular books with their ratings and vote counts.
2. You type a title, and the app finds the closest match among 706 books, so small spelling mistakes are fine.
3. It looks up precomputed similarity scores, based on how 810 readers rated those books, and shows the five closest titles.

## Built with

Python, Flask, pandas, NumPy

## Run it locally

You need Python 3.10 or later.

```bash
git clone https://github.com/saadrehman04/AI-Based-Book-Recommender-System.git
cd AI-Based-Book-Recommender-System
pip install flask pandas numpy
```

On Linux, rename the templates folder first, because Flask looks for it in lowercase:

```bash
mv Templates templates
```

Then start the app and open http://localhost:5000:

```bash
python app.py
```

## Files

| File | Contents |
| :-- | :-- |
| `app.py` | Flask routes and recommendation lookup |
| `popular.pkl` | Popular books for the home page |
| `pt.pkl` | Book and reader rating table |
| `similarity_score.pkl` | Similarity between every pair of books |
| `books.pkl` | Titles, authors and cover links |

The notebook that produced these files isn't in the repo.
