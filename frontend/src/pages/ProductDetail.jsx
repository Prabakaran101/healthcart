import React, { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import toast from 'react-hot-toast';
import api from '../utils/api';
import { useCart } from '../context/CartContext';
import { useAuth } from '../context/AuthContext';
import { fmtCurrency, discountPct } from '../utils/format';
import './ProductDetail.css';

export default function ProductDetail() {
  const { slug }            = useParams();
  const navigate            = useNavigate();
  const { addToCart }       = useCart();
  const { isAuthenticated } = useAuth();
  const [qty, setQty]       = useState(1);
  const [adding, setAdding] = useState(false);

  const { data: p, isLoading } = useQuery({
    queryKey: ['product', slug],
    queryFn:  () => api.get(`/products/${slug}`).then(r => r.data),
  });

  const handleAdd = async () => {
    if (!isAuthenticated) { navigate('/login'); return; }
    setAdding(true);
    try {
      await addToCart(p.id, qty);
      toast.success(`${p.name} added to cart!`);
    } catch (err) {
      toast.error(err.response?.data?.detail || 'Could not add');
    } finally { setAdding(false); }
  };

  if (isLoading) return (
    <div className="detail-loading"><div className="spinner" /></div>
  );
  if (!p) return <div className="detail-loading">Product not found.</div>;

  const pct     = p.mrp && parseFloat(p.mrp) > parseFloat(p.price) ? discountPct(p.price, p.mrp) : 0;
  const savings = pct > 0 ? (parseFloat(p.mrp) - parseFloat(p.price)).toFixed(0) : 0;

  return (
    <div className="detail-page">
      <button className="back-link" onClick={() => navigate(-1)}>← Back to products</button>

      <div className="detail-grid">
        {/* Image */}
        <div className="detail-img-wrap">
          <img src={p.image_url || `https://placehold.co/400x400/e8f5e9/1b5e20?text=${encodeURIComponent(p.name.slice(0,10))}`}
               alt={p.name} className="detail-img" />
          {pct >= 10 && <div className="detail-discount">{pct}% OFF</div>}
          {p.requires_rx && <div className="detail-rx-badge">Prescription Required</div>}
        </div>

        {/* Info */}
        <div className="detail-info">
          {p.brand && <div className="detail-brand">{p.brand}</div>}
          <h1 className="detail-name">{p.name}</h1>
          {p.unit && <div className="detail-unit">{p.unit}</div>}

          <div className="detail-price-row">
            <span className="detail-price">{fmtCurrency(p.price)}</span>
            {pct > 0 && (
              <>
                <span className="detail-mrp">{fmtCurrency(p.mrp)}</span>
                <span className="detail-off">{pct}% off</span>
              </>
            )}
          </div>
          {savings > 0 && <div className="detail-savings">You save ₹{savings}</div>}

          <div className={`stock-badge ${p.stock > 10 ? 'in' : p.stock > 0 ? 'low' : 'out'}`}>
            {p.stock > 10 ? '✓ In Stock' : p.stock > 0 ? `⚠ Only ${p.stock} left` : '✗ Out of Stock'}
          </div>

          {p.dosage && (
            <div className="detail-row">
              <span className="detail-row-label">Dosage:</span>
              <span className="detail-row-val">{p.dosage}</span>
            </div>
          )}

          {p.stock > 0 && !p.requires_rx && (
            <div className="detail-actions">
              <div className="qty-ctrl">
                <button onClick={() => setQty(q => Math.max(1, q - 1))} disabled={qty <= 1}>−</button>
                <span>{qty}</span>
                <button onClick={() => setQty(q => Math.min(10, q + 1))} disabled={qty >= Math.min(10, p.stock)}>+</button>
              </div>
              <button className="btn btn-primary add-cart-btn" onClick={handleAdd} disabled={adding}>
                {adding ? '⟳ Adding…' : '🛒 Add to Cart'}
              </button>
            </div>
          )}

          {p.requires_rx && (
            <div className="rx-notice">
              📋 This product requires a valid prescription from a registered doctor. Upload at checkout.
            </div>
          )}

          {p.description && (
            <div className="detail-section">
              <div className="detail-section-title">About this product</div>
              <p className="detail-section-body">{p.description}</p>
            </div>
          )}

          {p.ingredients && (
            <div className="detail-section">
              <div className="detail-section-title">Key Ingredients</div>
              <p className="detail-section-body">{p.ingredients}</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
