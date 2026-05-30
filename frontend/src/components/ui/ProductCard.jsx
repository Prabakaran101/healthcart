import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import toast from 'react-hot-toast';
import { useAuth } from '../../context/AuthContext';
import { useCart } from '../../context/CartContext';
import { fmtCurrency, discountPct } from '../../utils/format';
import './ProductCard.css';

export default function ProductCard({ product }) {
  const { isAuthenticated }  = useAuth();
  const { addToCart }        = useCart();
  const navigate             = useNavigate();
  const [adding, setAdding]  = useState(false);

  const handleAdd = async e => {
    e.preventDefault();
    e.stopPropagation();
    if (!isAuthenticated) { navigate('/login'); return; }
    if (product.requires_rx) { toast('Prescription required — visit product page', { icon: '📋' }); return; }
    setAdding(true);
    try {
      await addToCart(product.id, 1);
      toast.success('Added to cart!');
    } catch (err) {
      toast.error(err.response?.data?.detail || 'Could not add');
    } finally { setAdding(false); }
  };

  const pct = product.mrp && parseFloat(product.mrp) > parseFloat(product.price)
    ? discountPct(product.price, product.mrp) : 0;

  return (
    <Link to={`/products/${product.slug}`} className="product-card">
      <div className="pc-image-wrap">
        <img
          src={product.image_url || `https://placehold.co/280x280/e8f5e9/1b5e20?text=${encodeURIComponent(product.name.slice(0,12))}`}
          alt={product.name}
          className="pc-image"
          loading="lazy"
        />
        {pct >= 10 && <div className="pc-discount">{pct}% OFF</div>}
        {product.requires_rx && <div className="pc-rx">Rx</div>}
      </div>

      <div className="pc-body">
        {product.brand && <div className="pc-brand">{product.brand}</div>}
        <div className="pc-name">{product.name}</div>
        {product.unit && <div className="pc-unit">{product.unit}</div>}

        <div className="pc-price-row">
          <span className="pc-price">{fmtCurrency(product.price)}</span>
          {product.mrp && parseFloat(product.mrp) > parseFloat(product.price) && (
            <span className="pc-mrp">{fmtCurrency(product.mrp)}</span>
          )}
        </div>

        <div className="pc-stock">
          {product.stock > 10 ? (
            <span className="in-stock">In Stock</span>
          ) : product.stock > 0 ? (
            <span className="low-stock">Only {product.stock} left</span>
          ) : (
            <span className="out-stock">Out of Stock</span>
          )}
        </div>

        <button
          className={`btn btn-primary btn-sm pc-add-btn ${adding ? 'loading' : ''}`}
          onClick={handleAdd}
          disabled={adding || product.stock === 0}
        >
          {adding ? '⟳' : '🛒'} {adding ? 'Adding…' : product.stock === 0 ? 'Out of stock' : 'Add to Cart'}
        </button>
      </div>
    </Link>
  );
}
