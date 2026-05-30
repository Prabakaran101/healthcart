import React from 'react';
import { Link } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import api from '../utils/api';
import ProductCard from '../components/ui/ProductCard';
import './Home.css';

const CATEGORIES = [
  { key: 'vitamins_supplements', label: 'Vitamins',        icon: '💊', color: '#e8f5e9' },
  { key: 'otc_medicines',        label: 'OTC Medicines',   icon: '🩺', color: '#e3f2fd' },
  { key: 'medical_devices',      label: 'Devices',         icon: '🩻', color: '#fce4ec' },
  { key: 'diabetes_care',        label: 'Diabetes Care',   icon: '🩸', color: '#fff3e0' },
  { key: 'personal_care',        label: 'Personal Care',   icon: '🧴', color: '#f3e5f5' },
  { key: 'baby_care',            label: 'Baby Care',       icon: '👶', color: '#fce4ec' },
  { key: 'ayurvedic',            label: 'Ayurvedic',       icon: '🌿', color: '#e8f5e9' },
  { key: 'prescription_drugs',   label: 'Prescription',    icon: '📋', color: '#e8eaf6' },
];

const fetchFeatured = () =>
  api.get('/products', { params: { per_page: 8, in_stock: true } }).then(r => r.data);

export default function Home() {
  const { data } = useQuery({ queryKey: ['featured'], queryFn: fetchFeatured });

  return (
    <div className="home-page">
      {/* Hero */}
      <section className="hero">
        <div className="hero-inner">
          <div className="hero-text">
            <div className="hero-eyebrow">Trusted by 50,000+ customers</div>
            <h1 className="hero-title">Your Health,<br />Delivered Fast</h1>
            <p className="hero-sub">
              Genuine medicines, vitamins, supplements and healthcare products
              delivered to your door. Free delivery on orders above ₹499.
            </p>
            <div className="hero-actions">
              <Link to="/products" className="btn btn-primary hero-cta">Shop Now →</Link>
              <Link to="/products?category=vitamins_supplements" className="btn btn-outline hero-cta light">
                Vitamins & Supplements
              </Link>
            </div>
          </div>
          <div className="hero-visual">
            <div className="hero-card">
              <div className="hero-stat"><span className="hero-stat-val">35+</span><span className="hero-stat-lab">Products</span></div>
              <div className="hero-stat"><span className="hero-stat-val">100%</span><span className="hero-stat-lab">Genuine</span></div>
              <div className="hero-stat"><span className="hero-stat-val">₹499+</span><span className="hero-stat-lab">Free Delivery</span></div>
            </div>
          </div>
        </div>
      </section>

      {/* Trust bar */}
      <section className="trust-bar">
        {['✓ 100% Genuine Products','🚚 Free delivery ₹499+','↩ Easy returns','💊 Expert verified'].map(t => (
          <div key={t} className="trust-item">{t}</div>
        ))}
      </section>

      {/* Categories */}
      <section className="section">
        <div className="section-inner">
          <h2 className="section-heading">Shop by Category</h2>
          <div className="categories-grid">
            {CATEGORIES.map(c => (
              <Link key={c.key} to={`/products?category=${c.key}`}
                    className="cat-card" style={{ '--cat-bg': c.color }}>
                <span className="cat-icon">{c.icon}</span>
                <span className="cat-label">{c.label}</span>
              </Link>
            ))}
          </div>
        </div>
      </section>

      {/* Featured products */}
      <section className="section">
        <div className="section-inner">
          <div className="section-header">
            <h2 className="section-heading">Featured Products</h2>
            <Link to="/products" className="see-all">See all →</Link>
          </div>
          {data?.data?.length > 0 ? (
            <div className="featured-grid">
              {data.data.map(p => <ProductCard key={p.id} product={p} />)}
            </div>
          ) : (
            <div className="featured-grid">
              {Array(8).fill(0).map((_, i) => (
                <div key={i} className="skeleton" style={{ height: 320, borderRadius: 14 }} />
              ))}
            </div>
          )}
        </div>
      </section>

      {/* Banner */}
      <section className="banner-section">
        <div className="banner">
          <div className="banner-text">
            <h2>Manage your diabetes better</h2>
            <p>Complete range of glucometers, test strips, insulin syringes and diabetic care products.</p>
            <Link to="/products?category=diabetes_care" className="btn btn-primary">Shop Diabetes Care</Link>
          </div>
          <div className="banner-icon">🩸</div>
        </div>
      </section>
    </div>
  );
}
