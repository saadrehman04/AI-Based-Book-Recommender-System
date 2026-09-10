from flask import Flask,render_template,request
import pickle
import numpy as np
import difflib

# Create a Flask app instance
app = Flask(__name__)
popular_df = pickle.load(open('popular.pkl', 'rb'))
pt = pickle.load(open('pt.pkl', 'rb'))
books = pickle.load(open('books.pkl', 'rb'))
similarity_score = pickle.load(open('similarity_score.pkl', 'rb'))
# Define a route
@app.route('/')
def home():
    return render_template('index.html',
                           book_name=list(popular_df['Book-Title'].values),
                           author=list(popular_df['Book-Author'].values),
                           image=list(popular_df['Image-URL-M'].values),
                           votes=list(popular_df['Num Ratings'].values),
                           rating=list(popular_df['Avg_Rating'].values)
                           )

@app.route('/recommend')
def recommend_ui():
    return render_template('recommend.html')

@app.route('/recommend_books',methods=['POST'])
def recommend():
    user_input = request.form.get('user_input')
    possible_matches = difflib.get_close_matches(user_input, pt.index, n=1)
    if not possible_matches:
        return f"❌ Book '{user_input}' not found."
    book_name = possible_matches[0]
    print(f"🔍 Closest match found: '{user_input}'\n")

    index= np.where(pt.index==book_name)[0][0]       #Give Index of Each Book

    similar_books = sorted(list(enumerate(similarity_score[index])),key=lambda x:x[1], reverse=True)[1:6]
    data = []
    for i in similar_books:
        item= []
        temp= books[books["Book-Title"]== pt.index[i[0]]]
        item.extend(temp.drop_duplicates("Book-Title")["Book-Title"].values)
        item.extend(temp.drop_duplicates("Book-Title")["Book-Author"].values)
        item.extend(temp.drop_duplicates("Book-Title")["Image-URL-M"].values)

        data.append(item)
    print(data)

    return render_template("recommend.html",data= data)
# Run the app
if __name__ == '__main__':
    app.run(debug=True)
