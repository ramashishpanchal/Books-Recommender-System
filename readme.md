# 📚 Book Recommender System

A collaborative-filtering book recommendation system built with **Python, MySQL, scikit-learn (Nearest Neighbors), FastAPI and Docker**. Give it a book title and it returns similar books based on how users rated them.

---

## Overview

This project recommends books using **item-based collaborative filtering**. Books that received similar rating patterns from the same users are considered similar. The trained model is exposed through a **FastAPI** REST API and packaged as a **Docker** image available on Docker Hub.

---

## Tech Stack

| Layer         | Technology                        |
| ------------- | --------------------------------- |
| Language      | Python 3                          |
| Database      | MySQL                             |
| Data analysis | Pandas, NumPy, Jupyter Notebook   |
| ML model      | scikit-learn (`NearestNeighbors`) |
| API           | FastAPI + Uvicorn                 |
| Deployment    | Docker, Docker Hub                |

---

## Dataset

Source: the **Book-Crossing dataset** from https://www.kaggle.com/datasets/saurabhbagchi/books-dataset , consisting of three CSV files:

- `Books.csv`
- `Ratings.csv`
- `Users.csv`

**Books table columns**

| Column                | Description            |
| --------------------- | ---------------------- |
| `ISBN`                | Unique book identifier |
| `Book-Title`          | Title of the book      |
| `Book-Author`         | Author of the book     |
| `Year-Of-Publication` | Year of publication    |
| `Publisher`           | Publisher name         |
| `Image-URL-S`         | Small cover image URL  |
| `Image-URL-M`         | Medium cover image URL |
| `Image-URL-L`         | Large cover image URL  |

---

## How It Works

1. **Data storage** – The CSV files were loaded into a **MySQL** database.
2. **Data access** – A Jupyter Notebook connects to MySQL and loads the tables into Pandas DataFrames.
3. **Merging** – The `ratings` and `books` tables are merged on `ISBN` so every rating is linked to a book title.
4. **Pivot table** – A pivot table is created with **books as rows, users as columns, and ratings as values** (missing values filled with `0`).
5. **Model** – The pivot table is converted into a sparse matrix and fitted with scikit-learn's **Nearest Neighbors** algorithm (cosine similarity, brute-force search).
6. **Recommendation** – For a given book, the model finds its _k_ nearest neighbours, which are returned as recommendations.
7. **API** – The model is served via **FastAPI**.
8. **Containerization** – The application is dockerized and pushed to **Docker Hub**.

```
MySQL ──► Jupyter Notebook ──► Merge + Pivot ──► NearestNeighbors ──► FastAPI ──► Docker ──► Docker Hub
```

---

## Project Structure

> Adjust this to match your actual repository.

```
src/
│
├── API/
│   └── api.py
│
├── Processed data/
│   ├── books_name.pkl
│   ├── final_ratings.pkl
│   ├── model.pkl
│   └── pivot.pkl
│
│
├── notebooks/
│   ├── Collaborative filtering (user-based).ipynb
│   └── storing similarity.ipynb
│
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

---

### Get recommendations

```
GET /recommend?book_title=<title>
```

**Example request**

```bash
curl "http://127.0.0.1:8000/recommend?book_title=The%20Hobbit"
```

**Example response**

```json
{
  "book": "The Hobbit",
  "recommendations": [
    "The Fellowship of the Ring",
    "The Two Towers",
    "The Return of the King",
    "Harry Potter and the Sorcerer's Stone",
    "The Lion, the Witch and the Wardrobe"
  ]
}
```


### Docker image
```

"https://hub.docker.com/r/ramashishpanchal/recommend_books"
```
