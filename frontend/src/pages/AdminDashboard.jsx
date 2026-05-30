import React from 'react';
import { Link } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import api from '../utils/api';
import { fmtCurrency, fmtDate } from '../utils/format';
import './AdminDashboard.css';

const STATUS_STYLE = {
  pending:   { bg:'#fef3c7', color:'#92400e' },
  confirmed: { bg:'#dbeafe', color:'#1e40af' },
  shipped:   { bg:'#e0f2fe', color:'#075985' },
  delivered: { bg:'#d1fae5', color:'#065f46' },
  cancelled: { bg:'#fee2e2', color:'#991b1b' },
};

export default function AdminDashboard() {
  const { data, isLoading } = useQuery({
    queryKey: ['admin-dashboard'],
    queryFn:  () => api.get('/admin/dashboard').then(r => r.data),
  });

  if (isLoading) return (
    <div className="admin-page"><div className="spinner-center"><div className="spinner" /></div></div>
  );

  const stats = [
    { label:'Total Customers',  value: data.total_users,    icon:'👤', clr:'#3b82f6' },
    { label:'Active Products',  value: data.total_products, icon:'💊', clr:'#10b981' },
    { label:'Total Orders',     value: data.total_orders,   icon:'📦', clr:'#f59e0b' },
    { label:'Pending Orders',   value: data.pending_orders, icon:'⏳', clr:'#ef4444' },
  ];

  return (
    <div className="admin-page">
      <div className="admin-hdr">
        <h1 className="page-title" style={{ margin:0 }}>Admin Dashboard</h1>
        <Link to="/admin/orders" className="btn btn-outline btn-sm">All Orders</Link>
      </div>

      {/* Stats */}
      <div className="stat-grid">
        {stats.map(s => (
          <div key={s.label} className="stat-card">
            <div className="stat-icon" style={{ background: s.clr + '18', color: s.clr }}>{s.icon}</div>
            <div>
              <div className="stat-label">{s.label}</div>
              <div className="stat-value">{s.value.toLocaleString()}</div>
            </div>
          </div>
        ))}
      </div>

      {/* Revenue */}
      <div className="rev-row">
        <div className="rev-card">
          <div className="rev-label">Revenue Today</div>
          <div className="rev-value">{fmtCurrency(data.revenue_today)}</div>
        </div>
        <div className="rev-card highlight">
          <div className="rev-label">Revenue This Month</div>
          <div className="rev-value">{fmtCurrency(data.revenue_month)}</div>
        </div>
      </div>

      <div className="admin-grid">
        {/* Recent orders */}
        <div className="admin-card">
          <div className="admin-card-hdr">
            <h2 className="section-title" style={{ margin:0 }}>Recent Orders</h2>
            <Link to="/admin/orders" className="view-all-link">View all →</Link>
          </div>
          <div className="table-wrap">
            <table>
              <thead>
                <tr><th>Order</th><th>Total</th><th>Status</th><th>Date</th></tr>
              </thead>
              <tbody>
                {data.recent_orders.map(o => {
                  const st = STATUS_STYLE[o.status] || { bg:'#f3f4f6', color:'#374151' };
                  return (
                    <tr key={o.id}>
                      <td style={{ fontFamily:'monospace', fontSize:'.82rem' }}>{o.order_ref.slice(0,8).toUpperCase()}</td>
                      <td style={{ fontWeight:600 }}>{fmtCurrency(o.total_amount)}</td>
                      <td><span className="status-pill" style={{ background:st.bg, color:st.color }}>{o.status}</span></td>
                      <td style={{ fontSize:'.78rem', color:'var(--text-3)' }}>{fmtDate(o.created_at)}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </div>

        {/* Low stock */}
        <div className="admin-card">
          <h2 className="section-title">Low Stock Alert</h2>
          {data.low_stock.length === 0 ? (
            <p style={{ color:'var(--text-3)', fontSize:'.9rem' }}>All products are well stocked ✓</p>
          ) : (
            <div className="low-stock-list">
              {data.low_stock.map(p => (
                <div key={p.id} className="ls-item">
                  <div>
                    <div className="ls-name">{p.name}</div>
                    {p.brand && <div className="ls-brand">{p.brand}</div>}
                  </div>
                  <span className={`ls-pill ${p.stock === 0 ? 'out' : 'low'}`}>
                    {p.stock === 0 ? 'Out of stock' : `${p.stock} left`}
                  </span>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
