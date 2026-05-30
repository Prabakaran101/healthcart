import React, { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { useSearchParams } from 'react-router-dom';
import api from '../utils/api';
import ProductCard from '../components/ui/ProductCard';
import './Products.css';

const CATS = [
  { key: '',                     label: 'All Products' },
  { key: 'vitamins_supplements', label: '💊 Vitamins & Supplements' },
  { key: 'otc_medicines',        label: '🩺 OTC Medicines' },
  { key: 'medical_devices',      label: '🩻 Medical Devices' },
  { key: 'diabetes_care',        label: '🩸 Diabetes Care' },
  { key: 'personal_care',        label: '🧴 Personal Care' },
  { key: 'baby_care',            label: '👶 Baby Care' },
  { key: 'ayurvedic',            label: '🌿 Ayurvedic' },
  { key: 'prescription_drugs',   label: '📋 Prescription' },
];

export default function Products() {
  const [params, setParams]   = useSearchParams();
  const [search, setSearch]   = useState(params.get('search') || '');
  const cat    = params.get('category') || '';
  const page   = parseInt(params.get('page') || '1');

  const { data, isLoading } = useQuery({
    queryKey: ['products', cat, search, page],
    queryFn:  () => api.get('/products', {
      params: { category: cat || undefined, search: search || undefined, page, per_page: 16 }
    }).then(r => r.data),
  });

  const go      = (key, val) => setParams(p => { const n = new URLSearchParams(p); n.set(key, val); return n; });
  const setCat  = c  => { setParams(p => { const n = new URLSearchParams(p); n.set('category', c); n.set('page','1'); return n; }); };
  const doSearch = e => { e.preventDefault(); go('search', search); go('page','1'); };

  return (
    <div className="products-page">
      <aside className="products-sidebar">
        <div className="sidebar-box">
          <p className="sidebar-heading">Categories</p>
          {CATS.map(c => (
            <button key={c.key}
              className={`cat-btn ${cat === c.key ? 'active' : ''}`}
              onClick={() => setCat(c.key)}>
              {c.label}
            </button>
          ))}
        </div>
      </aside>

      <main className="products-main">
        <div className="products-topbar">
          <form onSubmit={doSearch} className="search-form">
            <input value={search} onChange={e => setSearch(e.target.value)}
                   placeholder="Search medicines, vitamins, devices…" className="search-input" />
            <button type="submit" className="btn btn-primary btn-sm">Search</button>
          </form>
          {data && <span className="results-info">{data.total} products</span>}
        </div>

        {isLoading ? (
          <div className="products-grid">
            {Array(8).fill(0).map((_, i) => (
              <div key={i} className="skeleton" style={{ height: 320, borderRadius: 14 }} />
            ))}
          </div>
        ) : data?.data?.length === 0 ? (
          <div className="empty-state">
            <div style={{ fontSize: '3rem' }}>🔍</div>
            <h3>No products found</h3>
            <p>Try a different search or category</p>
          </div>
        ) : (
          <>
            <div className="products-grid">
              {data.data.map(p => <ProductCard key={p.id} product={p} />)}
            </div>
            {data.pages > 1 && (
              <div className="pagination">
                <button className="btn btn-outline btn-sm"
                        disabled={page === 1}
                        onClick={() => go('page', page - 1)}>← Prev</button>
                <span className="page-info">Page {page} of {data.pages}</span>
                <button className="btn btn-outline btn-sm"
                        disabled={page === data.pages}
                        onClick={() => go('page', page + 1)}>Next →</button>
              </div>
            )}
          </>
        )}
      </main>
    </div>
  );
}
