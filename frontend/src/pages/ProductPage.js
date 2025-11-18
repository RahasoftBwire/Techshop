import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { ShoppingCart, Star, Package, Shield, ArrowLeft } from 'lucide-react';
import { productsAPI } from '../api';
import './ProductPage.css';

function ProductPage({ addToCart }) {
  const { id } = useParams();
  const [product, setProduct] = useState(null);
  const [quantity, setQuantity] = useState(1);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchProduct();
  }, [id]);

  const fetchProduct = async () => {
    try {
      setLoading(true);
      const response = await productsAPI.getById(id);
      setProduct(response.data);
    } catch (error) {
      console.error('Error fetching product:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleAddToCart = () => {
    addToCart(product, quantity);
    alert(`${quantity} × ${product.name} added to cart!`);
  };

  if (loading) {
    return <div className="container loading">Loading product details...</div>;
  }

  if (!product) {
    return <div className="container">Product not found</div>;
  }

  return (
    <div className="product-page">
      <div className="container">
        <Link to="/" className="back-link">
          <ArrowLeft size={20} />
          Back to Products
        </Link>

        <div className="product-detail">
          <div className="product-image-section">
            <img src={product.image_url} alt={product.name} />
          </div>

          <div className="product-details-section">
            <div className="product-category-badge">{product.category}</div>
            <h1 className="product-title">{product.name}</h1>
            <div className="product-brand-rating">
              <span className="brand">{product.brand}</span>
              <div className="rating">
                <Star size={18} fill="#fbbf24" color="#fbbf24" />
                <span>{product.rating.toFixed(1)} / 5.0</span>
              </div>
            </div>

            <div className="product-price-section">
              <div className="price">${product.price.toFixed(2)}</div>
              <div className="stock-info">
                {product.stock > 0 ? (
                  <span className="in-stock">✓ In Stock ({product.stock} available)</span>
                ) : (
                  <span className="out-of-stock">✗ Out of Stock</span>
                )}
              </div>
            </div>

            <p className="product-description">{product.description}</p>

            {product.specifications && (
              <div className="specifications">
                <h3>Specifications</h3>
                <div className="specs-grid">
                  {Object.entries(product.specifications).map(([key, value]) => (
                    <div key={key} className="spec-item">
                      <span className="spec-label">{key.replace(/_/g, ' ')}</span>
                      <span className="spec-value">{value}</span>
                    </div>
                  ))}
                </div>
              </div>
            )}

            <div className="purchase-section">
              <div className="quantity-selector">
                <label>Quantity:</label>
                <button
                  onClick={() => setQuantity(Math.max(1, quantity - 1))}
                  disabled={quantity <= 1}
                >
                  -
                </button>
                <span>{quantity}</span>
                <button
                  onClick={() => setQuantity(Math.min(product.stock, quantity + 1))}
                  disabled={quantity >= product.stock}
                >
                  +
                </button>
              </div>

              <button
                className="btn-primary add-to-cart-large"
                onClick={handleAddToCart}
                disabled={product.stock === 0}
              >
                <ShoppingCart size={22} />
                Add to Cart
              </button>
            </div>

            <div className="features">
              <div className="feature">
                <Package size={24} />
                <div>
                  <strong>Free Shipping</strong>
                  <p>On orders over $50</p>
                </div>
              </div>
              <div className="feature">
                <Shield size={24} />
                <div>
                  <strong>1 Year Warranty</strong>
                  <p>Manufacturer's guarantee</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default ProductPage;
