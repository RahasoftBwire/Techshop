from app import app, db
from models import Product

def seed_products():
    with app.app_context():
        # Create all tables
        db.create_all()
        
        # Clear existing products
        Product.query.delete()
        
        products = [
            Product(
                name="MacBook Pro 16\" M3",
                description="Powerful laptop with M3 chip, 16GB RAM, 512GB SSD. Perfect for professionals and creators.",
                price=2499.99,
                category="Laptops",
                brand="Apple",
                stock=15,
                image_url="https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500",
                specifications={"processor": "M3", "ram": "16GB", "storage": "512GB SSD", "display": "16-inch Retina"},
                rating=4.8
            ),
            Product(
                name="Dell XPS 15",
                description="Premium Windows laptop with Intel i7, 16GB RAM, 1TB SSD, and stunning 4K display.",
                price=1899.99,
                category="Laptops",
                brand="Dell",
                stock=20,
                image_url="https://images.unsplash.com/photo-1593642632823-8f785ba67e45?w=500",
                specifications={"processor": "Intel i7", "ram": "16GB", "storage": "1TB SSD", "display": "15.6-inch 4K"},
                rating=4.6
            ),
            Product(
                name="iPhone 15 Pro",
                description="Latest iPhone with A17 Pro chip, titanium design, and advanced camera system.",
                price=1199.99,
                category="Smartphones",
                brand="Apple",
                stock=30,
                image_url="https://images.unsplash.com/photo-1592286927505-b0501e6e93ee?w=500",
                specifications={"processor": "A17 Pro", "storage": "256GB", "display": "6.1-inch Super Retina XDR", "camera": "48MP main"},
                rating=4.9
            ),
            Product(
                name="Samsung Galaxy S24 Ultra",
                description="Premium Android phone with S Pen, 200MP camera, and 12GB RAM.",
                price=1299.99,
                category="Smartphones",
                brand="Samsung",
                stock=25,
                image_url="https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=500",
                specifications={"processor": "Snapdragon 8 Gen 3", "ram": "12GB", "storage": "512GB", "camera": "200MP"},
                rating=4.7
            ),
            Product(
                name="iPad Pro 12.9\"",
                description="Powerful tablet with M2 chip, Liquid Retina XDR display, perfect for creativity.",
                price=1099.99,
                category="Tablets",
                brand="Apple",
                stock=18,
                image_url="https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=500",
                specifications={"processor": "M2", "storage": "256GB", "display": "12.9-inch Liquid Retina XDR"},
                rating=4.8
            ),
            Product(
                name="Sony WH-1000XM5",
                description="Industry-leading noise canceling wireless headphones with exceptional sound quality.",
                price=399.99,
                category="Accessories",
                brand="Sony",
                stock=40,
                image_url="https://images.unsplash.com/photo-1618366712010-f4ae9c647dcb?w=500",
                specifications={"type": "Over-ear", "battery": "30 hours", "noise_canceling": "Yes"},
                rating=4.7
            ),
            Product(
                name="Samsung 49\" Odyssey G9",
                description="Ultra-wide curved gaming monitor with 240Hz refresh rate and QLED technology.",
                price=1499.99,
                category="Monitors",
                brand="Samsung",
                stock=12,
                image_url="https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500",
                specifications={"size": "49-inch", "resolution": "5120x1440", "refresh_rate": "240Hz"},
                rating=4.6
            ),
            Product(
                name="Logitech MX Master 3S",
                description="Advanced wireless mouse with precision scrolling and ergonomic design.",
                price=99.99,
                category="Accessories",
                brand="Logitech",
                stock=50,
                image_url="https://images.unsplash.com/photo-1527814050087-3793815479db?w=500",
                specifications={"connectivity": "Bluetooth + USB", "battery": "70 days", "dpi": "8000"},
                rating=4.8
            ),
            Product(
                name="Google Pixel 8 Pro",
                description="Google's flagship phone with AI-powered camera and pure Android experience.",
                price=999.99,
                category="Smartphones",
                brand="Google",
                stock=22,
                image_url="https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=500",
                specifications={"processor": "Google Tensor G3", "ram": "12GB", "storage": "256GB", "camera": "50MP"},
                rating=4.5
            ),
            Product(
                name="AirPods Pro 2",
                description="Premium wireless earbuds with active noise cancellation and spatial audio.",
                price=249.99,
                category="Accessories",
                brand="Apple",
                stock=60,
                image_url="https://images.unsplash.com/photo-1606841837239-c5a1a4a07af7?w=500",
                specifications={"type": "In-ear", "noise_canceling": "Yes", "battery": "6 hours"},
                rating=4.7
            ),
            Product(
                name="ASUS ROG Strix Gaming Laptop",
                description="High-performance gaming laptop with RTX 4070, 32GB RAM, and 165Hz display.",
                price=2199.99,
                category="Laptops",
                brand="ASUS",
                stock=10,
                image_url="https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=500",
                specifications={"processor": "AMD Ryzen 9", "ram": "32GB", "gpu": "RTX 4070", "display": "17.3-inch 165Hz"},
                rating=4.6
            ),
            Product(
                name="Microsoft Surface Pro 9",
                description="Versatile 2-in-1 tablet with laptop performance, perfect for work and play.",
                price=1299.99,
                category="Tablets",
                brand="Microsoft",
                stock=16,
                image_url="https://images.unsplash.com/photo-1617817141024-ea404923e37e?w=500",
                specifications={"processor": "Intel i7", "ram": "16GB", "storage": "512GB SSD", "display": "13-inch PixelSense"},
                rating=4.5
            )
        ]
        
        db.session.bulk_save_objects(products)
        db.session.commit()
        
        print(f"✅ Successfully seeded {len(products)} products!")

if __name__ == '__main__':
    seed_products()
