# Import necessary libraries
from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3   # For database operations
import os        # For operating system interactions (not used much here but good to have)

# Initialize the Flask app
app = Flask(__name__)
app.secret_key = 'secretkey123'   # Used for sessions (to securely store user info like cart, login)

# ---------- DATABASE INITIALIZATION ----------
def init_db():
    # Connect to SQLite database (creates shopping.db file if not exists)
    conn = sqlite3.connect('shopping.db')
    c = conn.cursor()
    
    # Create products table
    c.execute('''CREATE TABLE IF NOT EXISTS products
                 (id INTEGER PRIMARY KEY, name TEXT, price INTEGER, image TEXT)''')
    
    # Create customers table
    c.execute('''CREATE TABLE IF NOT EXISTS customers
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, phone TEXT, address TEXT)''')
    
    # Create orders table
    c.execute('''CREATE TABLE IF NOT EXISTS orders
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, customer_id INTEGER,
                  product_id INTEGER, quantity INTEGER, total_amount REAL,
                  payment_method TEXT, card_last4 TEXT,
                  order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    
    # Insert default products only if table is empty
    c.execute("SELECT COUNT(*) FROM products")
    if c.fetchone()[0] == 0:
        products_data = [
            (1, 'Laptop', 55000, 'laptop.jpg'),
            (2, 'Smartphone', 20000, 'smartphone.jpg'),
            (3, 'Headphones', 1500, 'headphones.jpg'),
            (4, 'Smartwatch', 3000, 'smartwatch.jpg'),
            (5, 'Keyboard', 800, 'keyboard.jpg')
        ]
        c.executemany("INSERT INTO products VALUES (?, ?, ?, ?)", products_data)
        conn.commit()
    conn.close()

# ---------- HELPER FUNCTIONS ----------
def get_products():
    # Fetch all products from database
    conn = sqlite3.connect('shopping.db')
    c = conn.cursor()
    c.execute("SELECT * FROM products")
    products = [{'id': row[0], 'name': row[1], 'price': row[2], 'image': row[3]}
                 for row in c.fetchall()]
    conn.close()
    return products

def save_customer(name, phone, address):
    # Insert new customer record
    conn = sqlite3.connect('shopping.db')
    c = conn.cursor()
    c.execute("INSERT INTO customers (name, phone, address) VALUES (?, ?, ?)",
              (name, phone, address))
    customer_id = c.lastrowid  # Fetch auto-generated customer ID
    conn.commit()
    conn.close()
    return customer_id

def save_order(customer_id, cart, total, payment_method, card_last4):
    # Save order details in database
    conn = sqlite3.connect('shopping.db')
    c = conn.cursor()
    for item in cart:
        c.execute("INSERT INTO orders (customer_id, product_id, quantity, total_amount, payment_method, card_last4) VALUES (?, ?, ?, ?, ?, ?)",
                  (customer_id, item['id'], item['quantity'], total, payment_method, card_last4))
    conn.commit()
    conn.close()

# ---------- ROUTES ----------

@app.route('/')
def index():
    # Homepage (renders index.html)
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    # Registration page
    if request.method == 'POST':
        # Get data from form
        name = request.form['name']
        phone = request.form['phone']
        address = request.form['address']
        
        # Save customer in DB
        customer_id = save_customer(name, phone, address)
        
        # Store user info in session
        session['user'] = {
            'id': customer_id,
            'name': name,
            'phone': phone,
            'address': address
        }
        return redirect(url_for('show_products'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    # Login page
    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']
        address = request.form['address']
        
        # Save customer as logged in (here login is simple, no password system)
        customer_id = save_customer(name, phone, address)
        session['user'] = {
            'id': customer_id,
            'name': name,
            'phone': phone,
            'address': address
        }
        return redirect(url_for('show_products'))
    return render_template('login.html')

@app.route('/logout')
def logout():
    # Clear session data (logout)
    session.pop('user', None)
    session.pop('cart', None)
    return redirect(url_for('index'))

@app.route('/products')
def show_products():
    # Show all products
    if 'user' not in session:   # If not logged in, redirect to login
        return redirect(url_for('login'))
    products = get_products()
    return render_template('products.html', products=products)

@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    # Add selected product to shopping cart
    products = get_products()
    product = next((item for item in products if item['id'] == product_id), None)
    
    if 'cart' not in session:
        session['cart'] = []
    cart = session['cart']

    # If product already in cart, increase quantity
    for item in cart:
        if item['id'] == product_id:
            item['quantity'] += 1
            break
    else:
        # Otherwise add new product
        cart.append({
            'id': product['id'], 
            'name': product['name'], 
            'price': product['price'], 
            'quantity': 1
        })
    
    session['cart'] = cart
    return redirect(url_for('show_cart'))

@app.route('/cart')
def show_cart():
    # Show items in cart
    cart = session.get('cart', [])
    total = sum(item['price'] * item['quantity'] for item in cart)
    return render_template('cart.html', cart=cart, total=total)

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    # Checkout process
    if request.method == 'POST':
        user = session.get('user', {})
        cart = session.get('cart', [])
        total = sum(item['price'] * item['quantity'] for item in cart)
        
        # Get payment details
        payment_method = request.form['payment_method']
        card_last4 = ""
        
        if payment_method == 'card':
            card_number = request.form['card_number']
            card_last4 = card_number[-4:]  # Save only last 4 digits for security
        
        # Save order in database
        save_order(user['id'], cart, total, payment_method, card_last4)
        
        # Clear cart after order placed
        session.pop('cart', None)
        return render_template('success.html', total=total, payment_method=payment_method)

    # If GET request, show checkout page
    cart = session.get('cart', [])
    total = sum(item['price'] * item['quantity'] for item in cart)
    return render_template('checkout.html', total=total)

@app.route('/clear_cart')
def clear_cart():
    # Remove all items from cart
    session.pop('cart', None)
    return redirect(url_for('show_cart'))

@app.route('/admin/orders')
def admin_orders():
    # Admin panel: show all orders with customer + product details
    conn = sqlite3.connect('shopping.db')
    c = conn.cursor()
    c.execute('''SELECT c.name, c.phone, c.address, p.name, p.price, o.quantity, 
                        o.total_amount, o.payment_method, o.card_last4, o.order_date
                 FROM orders o
                 JOIN customers c ON o.customer_id = c.id
                 JOIN products p ON o.product_id = p.id
                 ORDER BY o.order_date DESC''')
    orders = c.fetchall()
    conn.close()
    return render_template('admin_orders.html', orders=orders)

# ---------- RUN APP ----------
if __name__ == '__main__':
    init_db()          # Initialize database on startup
    app.run(debug=True)  # Run Flask app in debug mode
