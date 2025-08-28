from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Hardcoded credentials
USERNAME = "chef"
PASSWORD = "cook123"

# Sample recipes data
recipes = [
    {"name": "Spaghetti Carbonara", "ingredients": "Spaghetti, Eggs, Pancetta, Parmesan"},
    {"name": "Chicken Curry", "ingredients": "Chicken, Curry Powder, Coconut Milk"},
    {"name": "Chocolate Cake", "ingredients": "Flour, Cocoa Powder, Eggs, Sugar"},
]

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == USERNAME and password == PASSWORD:
            return render_template('recipes.html', recipes=recipes)
        else:
            error = "Invalid username or password. Please try again."
    return render_template('login.html', error=error)

if __name__ == '__main__':
    app.run(debug=True)
