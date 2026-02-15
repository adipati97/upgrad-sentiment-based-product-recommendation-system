import pickle
import pandas as pd

# Load models and data
with open('sentiment_model.pkl', 'rb') as f:
    sentiment_model = pickle.load(f)

with open('tfidf_vectorizer.pkl', 'rb') as f:
    tfidf = pickle.load(f)

with open('item_predictions.pkl', 'rb') as f:
    item_pred = pickle.load(f)

with open('train_matrix.pkl', 'rb') as f:
    train_matrix = pickle.load(f)

with open('df_clean.pkl', 'rb') as f:
    df_clean = pickle.load(f)


def recommend_top_20(user, top_n=20):

    if user not in train_matrix.index:
        return []

    user_rated = train_matrix.loc[user].dropna().index
    predictions = item_pred.loc[user]

    unseen = predictions.drop(user_rated)

    return unseen.sort_values(ascending=False).head(top_n)


def compute_positive_percentage(product):

    product_reviews = df_clean[df_clean['name'] == product]

    if len(product_reviews) == 0:
        return 0

    X = tfidf.transform(product_reviews['reviews_combined'])
    preds = sentiment_model.predict(X)

    return (preds == 'Positive').mean()


def get_final_recommendations(user):

    top_20 = recommend_top_20(user)

    if len(top_20) == 0:
        return []

    sentiment_scores = {}

    for product in top_20.index:
        sentiment_scores[product] = compute_positive_percentage(product)

    final_top_5 = (
        pd.Series(sentiment_scores)
        .sort_values(ascending=False)
        .head(5)
        .index
        .tolist()
    )

    return final_top_5

def get_all_users(query=None):
    users = train_matrix.index.tolist()

    if query:
        query = query.lower()
        users = [u for u in users if query in u.lower()]

    return sorted(users)
