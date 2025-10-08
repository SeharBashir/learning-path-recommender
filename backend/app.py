# from flask import Flask, jsonify, request
# from recommender import train_model, recommend_for_intern

# app = Flask(__name__)

# # model, pivot, W, H = train_model('backend/data/learning_data.csv')
# model, pivot, W, H = train_model('data/learning_data.csv')


# @app.route('/recommend', methods=['GET'])
# def recommend():
#     intern_id = int(request.args.get('intern_id'))
#     recs = recommend_for_intern(intern_id, pivot, W, H)
#     return jsonify(recs)

# if __name__ == '__main__':
#     app.run(debug=True)
from flask import Flask, jsonify, request
from flask_cors import CORS
from recommender import train_model, recommend_for_intern

app = Flask(__name__)
CORS(app)  # 👈 add this line

model, pivot, W, H = train_model('data/learning_data.csv')

@app.route('/recommend', methods=['GET'])
def recommend():
    intern_id = int(request.args.get('intern_id'))
    recs = recommend_for_intern(intern_id, pivot, W, H)
    return jsonify(recs)

if __name__ == '__main__':
    app.run(debug=True)
