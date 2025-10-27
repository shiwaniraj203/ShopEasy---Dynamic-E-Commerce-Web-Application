# 🛍️ ShopEasy - Dynamic E-Commerce Web Application

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/SQLite-3-lightgrey.svg)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A full-stack dynamic e-commerce web application built with Flask and SQLite, featuring modern UI/UX design, multiple payment methods, and comprehensive admin dashboard.


---

## ✨ Features

### 🛒 Customer Features
- **User Registration & Login** - Secure customer authentication with JavaScript validation
- **Product Catalog** - Browse 5 electronics products (Laptop, Smartphone, Headphones, Smartwatch, Keyboard)
- **Shopping Cart Management** - Add products to cart, view cart total, clear cart functionality
- **Multiple Payment Methods** - Credit/Debit Card, UPI, Cash on Delivery (COD)
- **Order Confirmation** - Instant success page with order details
- **Responsive Design** - Works seamlessly on desktop, tablet, and mobile devices

### 📊 Admin Features
- **Order Management Dashboard** - View all customer orders with complete details
- **Customer Information** - Access to customer names, phone numbers, and addresses
- **Payment Tracking** - Monitor payment methods and masked card details
- **Order Analytics** - Chronologically sorted order history with timestamps

### 🎨 Design Highlights
- Modern gradient backgrounds (Purple to Blue theme)
- Glassmorphism effects on containers
- Smooth hover animations and transitions
- Real-time form validation with error messages
- Color-coded payment method badges
- Professional card-based layouts

---

## 🛠️ Tech Stack

**Backend:**
- Python 3.8+
- Flask 2.0+ (Web Framework)
- SQLite3 (Database)

**Frontend:**
- HTML5
- CSS3 (Gradients, Flexbox, Grid)
- JavaScript (Vanilla JS for validation and interactivity)

**Database:**
- SQLite (File-based relational database)
- Normalized to Third Normal Form (3NF)

---

## 📁 Project Structure

```
ShopEasy/
├── app.py                      # Main Flask application
├── shopping.db                 # SQLite database (auto-created)
├── templates/                  # HTML templates
│   ├── index.html             # Home page
│   ├── register.html          # User registration
│   ├── login.html             # User login
│   ├── products.html          # Product catalog
│   ├── cart.html              # Shopping cart
│   ├── checkout.html          # Checkout & payment
│   ├── success.html           # Order confirmation
│   └── admin_orders.html      # Admin dashboard
├── static/                     # Static files
│   ├── style.css              # Main stylesheet
│   └── images/                # Product images (optional)
└── README.md                   # Project documentation
```

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone the Repository
```bash
git clone https://github.com/shiwaniraj203/Dynamic-E-Commerce-Web-Application.git
cd Dynamic-E-Commerce-Web-Application
```

### Step 2: Install Dependencies
```bash
pip install flask
```

### Step 3: Run the Application
```bash
python app.py
```

### Step 4: Access the Application
Open your browser and navigate to:
```
http://127.0.0.1:5000/
```

**That's it! The application will:**
- Automatically create the SQLite database
- Initialize product catalog with 5 default products
- Be ready to accept customer registrations and orders

---

## 💾 Database Schema

### Tables

#### 1. **products**
| Column | Type    | Description          |
|--------|---------|----------------------|
| id     | INTEGER | Primary Key          |
| name   | TEXT    | Product name         |
| price  | INTEGER | Price in rupees      |
| image  | TEXT    | Image filename       |

#### 2. **customers**
| Column  | Type    | Description              |
|---------|---------|--------------------------|
| id      | INTEGER | Primary Key (Auto)       |
| name    | TEXT    | Customer name            |
| phone   | TEXT    | Phone number             |
| address | TEXT    | Delivery address         |

#### 3. **orders**
| Column         | Type      | Description                    |
|----------------|-----------|--------------------------------|
| id             | INTEGER   | Primary Key (Auto)             |
| customer_id    | INTEGER   | Foreign Key → customers.id     |
| product_id     | INTEGER   | Foreign Key → products.id      |
| quantity       | INTEGER   | Number of items                |
| total_amount   | REAL      | Total price                    |
| payment_method | TEXT      | card/upi/cod                   |
| card_last4     | TEXT      | Last 4 digits of card          |
| order_date     | TIMESTAMP | Auto-generated timestamp       |

### Relationships
- **customers → orders** (1:M) - One customer can place many orders
- **products → orders** (1:M) - One product can appear in many orders

### Normalization
The database is normalized to **Third Normal Form (3NF)**:
- ✅ All fields contain atomic values (1NF)
- ✅ No partial dependencies (2NF)
- ✅ No transitive dependencies (3NF)

---

## 🔌 API Endpoints

### Customer Routes
| Method | Endpoint                  | Description                  |
|--------|---------------------------|------------------------------|
| GET    | `/`                       | Home page                    |
| GET    | `/register`               | Registration form            |
| POST   | `/register`               | Process registration         |
| GET    | `/login`                  | Login form                   |
| POST   | `/login`                  | Process login                |
| GET    | `/products`               | View product catalog         |
| GET    | `/add_to_cart/<id>`       | Add product to cart          |
| GET    | `/cart`                   | View shopping cart           |
| GET    | `/clear_cart`             | Clear all cart items         |
| GET    | `/checkout`               | Checkout form                |
| POST   | `/checkout`               | Process order                |
| GET    | `/logout`                 | User logout                  |

### Admin Routes
| Method | Endpoint        | Description                          |
|--------|-----------------|--------------------------------------|
| GET    | `/admin/orders` | View all orders (admin dashboard)    |

---

## 🎯 Key Features Explained

### 1. Session Management
- User authentication maintained via Flask sessions
- Cart data stored in session for persistence across pages
- Secure session handling with secret key

### 2. Payment Processing
- **Card Payment**: Collects card details, stores only last 4 digits for security
- **UPI Payment**: Simple selection without additional details
- **Cash on Delivery**: No payment details required

### 3. JavaScript Validation
- **Name validation**: Only letters and spaces allowed
- **Phone validation**: Exactly 10 digits required
- **Card number formatting**: Auto-formats with spaces (1234 5678 9012 3456)
- **Payment selection**: Dynamic show/hide of card details based on method

### 4. Security Features
- SQL injection prevention using parameterized queries
- Card number masking (only last 4 digits stored)
- Session-based authentication
- XSS protection via template escaping

---

## 🔄 CRUD Operations

| Operation | Implementation                           | Example                  |
|-----------|------------------------------------------|--------------------------|
| CREATE    | Customer registration, Order placement   | `INSERT INTO customers`  |
| READ      | View products, orders, cart              | `SELECT * FROM products` |
| UPDATE    | Not implemented                          | Future enhancement       |
| DELETE    | Clear cart, Logout (session only)        | `session.pop('cart')`    |

---

## 📝 Usage Guide

### For Customers:

1. **Register/Login**
   - Click "Register" on home page
   - Fill in: Name, Phone (10 digits), Address
   - Automatically logged in after registration

2. **Browse & Shop**
   - View all products with prices
   - Click "Add to Cart" on desired products
   - Items automatically added to cart

3. **Checkout**
   - Click "View Cart" to review items
   - Click "Proceed to Checkout"
   - Select payment method (Card/UPI/COD)
   - Complete purchase

4. **Order Confirmation**
   - View order success message
   - See total amount and payment method
   - Continue shopping or logout

### For Admin:

1. **Access Admin Panel**
   ```
   http://127.0.0.1:5000/admin/orders
   ```

2. **View Orders**
   - See all customer orders
   - Filter by date (chronological)
   - View customer details and payment info

---

## 🚧 Future Enhancements

### Planned Features:
- ✅ Password-based authentication
- ✅ Product search and filtering
- ✅ Customer order history page
- ✅ Inventory management system
- ✅ Order status tracking (Pending → Shipped → Delivered)
- ✅ Email/SMS notifications
- ✅ Product ratings and reviews
- ✅ Wishlist functionality
- ✅ Discount coupon system
- ✅ Admin authentication and authorization

### Technical Improvements:
- Migrate to PostgreSQL for production
- Implement RESTful API with JSON responses
- Add unit and integration tests
- Deploy on cloud platform (Heroku/AWS)
- Add logging and error monitoring

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Shiwani Raj**  
MCA Student, Bangalore Institute of Technology

- GitHub: [@shiwaniraj203](https://github.com/shiwaniraj203)
- Project Repository: [Dynamic-E-Commerce-Web-Application](https://github.com/shiwaniraj203/Dynamic-E-Commerce-Web-Application)

---

## 🙏 Acknowledgments

- **Flask Documentation** - Excellent framework documentation
- **SQLite** - Lightweight and efficient database engine
- **MDN Web Docs** - Frontend development resources

---

## 📞 Contact

For any queries or suggestions, please reach out:

- **Email**: shiwaniraj203@example.com
- **GitHub Issues**: [Report Issues](https://github.com/shiwaniraj203/Dynamic-E-Commerce-Web-Application/issues)

---

## ⭐ Star this Repository

If you find this project useful, please consider giving it a ⭐ on GitHub!

---



## 📊 Project Statistics

- **Lines of Code**: ~500+ (Python + HTML + CSS + JS)
- **Database Tables**: 3
- **API Endpoints**: 10+
- **Pages**: 8
- **Development Time**: 4-6 weeks
- **Technologies Used**: 4 (Python, Flask, SQLite, JavaScript)

---
  
**Status**: ✅ Complete & Functional