from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Sample product data (in a real app, this would come from a database)
products = [
    {
        'id': 1,
        'name': 'Classic T-Shirt',
        'price': 25.99,
        'description': 'Comfortable cotton t-shirt available in multiple colors.',
        'image': 'tshirt.jpg'
    },
    {
        'id': 2,
        'name': 'Denim Jeans',
        'price': 79.99,
        'description': 'High-quality denim jeans with a perfect fit.',
        'image': 'jeans.jpg'
    },
    {
        'id': 3,
        'name': 'Summer Dress',
        'price': 49.99,
        'description': 'Elegant summer dress perfect for any occasion.',
        'image': 'dress.jpg'
    }
]

@app.route('/')
def home():
    return render_template('index.html', products=products)

@app.route('/product/<int:product_id>')
def product(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if product:
        return render_template('product.html', product=product)
    return "Product not found", 404

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        # In a real app, you'd save this to a database or send an email
        print(f"New contact: {name} ({email}) - {message}")
        return redirect(url_for('home'))
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)