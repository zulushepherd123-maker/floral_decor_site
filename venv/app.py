from flask import Flask, render_template, request
app = Flask(__name__)
PORTFOLIO_DATA = [
    {
        "id": 1,
        "title": "Blush Romance Bouquet",
        "type": "flower",
        "image": "https://images.unsplash.com/photo-1526047932273-341f2a7631f9?w=600",
        "description": "A stunning collection of pastel roses and eucalyptus."
    },
    {"id": 2,
    "title": "Enchanted Forest Wedding Arch",
    "type": "decor",
    "image": "https://images.unsplash.com/photo-1523438885200-e635ba2c371e?w=600",
    "description": "An elegant outdoor ceremony arch covered in deep greens and white roses."},
    {"id": 3,
    "title": "Golden Glow Reception Tables",
    "type": "decor",
    "image": "https://images.unsplash.com/photo-15192254955810-7512c696505a?w=600",
    "description": "Warm candle settings paired with cascading table runners."
    }

]
@app.route('/')
def home():
    return render_template('index.html', catalog=PORTFOLIO_DATA)

@app.route('/submit-inquiry', methods=['POST'])
def handle_inquiry():
    name = request.form.get('client_name')
    email = request.form.get('client_email')
    message = request.form.get('client_message')

    print(f"\n NEW LEAD RECEIVED!")
    print(f"Name: {name}\nEmail: {email}\nMessage: {message}\n")

    return f"<h2>Thank you, {name}! Your message has been sent.</h2><a href='/'>Return to Website</a>"

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')       