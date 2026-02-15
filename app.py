from flask import Flask, render_template, request, jsonify
from model import get_final_recommendations, get_all_users

app = Flask(__name__)

@app.route('/')
def home():
    users = get_all_users()
    return render_template('index.html', users=users)


@app.route('/recommend', methods=['POST'])
def recommend():
    username = request.form['username']
    users = get_all_users()

    recommendations = get_final_recommendations(username)

    return render_template(
        'index.html',
        users=users,
        recommendations=recommendations,
        selected_user=username
    )


# 🔎 NEW ROUTE FOR LIVE SEARCH
@app.route('/search_users')
def search_users():
    query = request.args.get('query', '')
    users = get_all_users(query)
    return jsonify(users)


if __name__ == '__main__':
    app.run(debug=True)
