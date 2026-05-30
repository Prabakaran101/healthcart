import React from 'react';
import { Link } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import api from '../utils/api';
import { fmtCurrency, fmtDate } from '../utils/format';
import './Orders.css';

const STATUS_STYLE = {
  pending:   { bg:'#fef3c7', color:'#92400e' },
  confirmed: { bg:'#dbeafe', color:'#1e40af' },
  shipped:   { bg:'#e0f2fe', color:'#075985' },
  delivered: { bg:'#d1fae5', color:'#065f46' },
  cancelled: { bg:'#fee2e2', color:'#991b1b' },
};

export default function Orders() {
  const { data, isLoading } = useQuery({
    queryKey: ['orders'],
    queryFn:  () => api.get('/orders').then(r => r.data),
  });

  if (isLoading) return (
    <div className="orders-page">
      <div className="spinner-center"><div className="spinner" /></div>
    </div>
  );

  if (!data?.data?.length) return (
    <div className="orders-page">
      <h1 className="page-title">My Orders</h1>
      <div className="orders-empty">
        <div className="empty-icon">📦</div>
        <h2>No orders yet</h2>
        <p>Your orders will appear here after your first purchase.</p>
        <Link to="/products" className="btn btn-primary">Start shopping</Link>
      </div>
    </div>
  );

  return (
    <div className="orders-page">
      <h1 className="page-title">My Orders <span className="orders-cnt">({data.total})</span></h1>
      <div className="orders-list">
        {data.data.map(order => {
          const style = STATUS_STYLE[order.status] || { bg:'#f3f4f6', color:'#374151' };
          return (
            <div key={order.id} className="order-card">
              <div className="order-hdr">
                <div>
                  <div className="order-ref">Order #{order.order_ref.slice(0,8).toUpperCase()}</div>
                  <div className="order-date">{fmtDate(order.created_at)}</div>
                </div>
                <span className="order-status"
                      style={{ background: style.bg, color: style.color }}>
                  {order.status}
                </span>
              </div>

              <div className="order-items">
                {order.items.map(item => (
                  <div key={item.id} className="order-item">
                    <span className="oi-name">{item.product_name}</span>
                    <span className="oi-qty">×{item.quantity}</span>
                    <span className="oi-price">{fmtCurrency(item.subtotal)}</span>
                  </div>
                ))}
              </div>

              <div className="order-ftr">
                <div className="order-addr">
                  <span className="addr-label">Ship to:</span>
                  <span className="addr-val">
                    {order.delivery_address.length > 55
                      ? order.delivery_address.slice(0,55) + '…'
                      : order.delivery_address}
                  </span>
                </div>
                <div className="order-total-row">
                  <span className="pay-badge">{order.payment_method.toUpperCase()}</span>
                  <span className="order-total">{fmtCurrency(order.total_amount)}</span>
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
