import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import toast from 'react-hot-toast';
import api from '../utils/api';
import { useAuth } from '../context/AuthContext';
import { fmtCurrency } from '../utils/format';
import './Checkout.css';

export default function Checkout() {
  const navigate  = useNavigate();
  const qc        = useQueryClient();
  const { user }  = useAuth();
  const [form, setForm] = useState({
    delivery_address: user?.address || '',
    payment_method:   'cod',
    notes: '',
  });
  const [placed, setPlaced] = useState(null);
  const fc = k => e => setForm(f => ({ ...f, [k]: e.target.value }));

  const { data: cart } = useQuery({
    queryKey: ['cart'],
    queryFn:  () => api.get('/cart').then(r => r.data),
  });

  const orderMut = useMutation({
    mutationFn: () => api.post('/orders', form),
    onSuccess:  res => {
      qc.invalidateQueries({ queryKey: ['cart'] });
      setPlaced(res.data);
      toast.success('Order placed! 🎉');
    },
    onError: e => toast.error(e.response?.data?.detail || 'Failed to place order'),
  });

  if (placed) return (
    <div className="checkout-page">
      <div className="order-success">
        <div className="success-icon">✅</div>
        <h2>Order Placed!</h2>
        <p className="success-ref">Order <strong>#{placed.order_ref.slice(0,8).toUpperCase()}</strong></p>
        <p className="success-sub">Estimated delivery: 2-4 business days.</p>
        <div className="success-actions">
          <button className="btn btn-primary" onClick={() => navigate('/orders')}>View My Orders</button>
          <button className="btn btn-outline" onClick={() => navigate('/products')}>Continue Shopping</button>
        </div>
      </div>
    </div>
  );

  if (!cart?.items?.length) { navigate('/cart'); return null; }

  return (
    <div className="checkout-page">
      <h1 className="page-title">Checkout</h1>
      <div className="checkout-grid">

        {/* Delivery form */}
        <div className="checkout-form-card">
          <h2 className="section-title">Delivery Details</h2>
          <div className="form-group">
            <label className="form-label">Delivery address <span className="required">*</span></label>
            <textarea value={form.delivery_address} onChange={fc('delivery_address')}
                      placeholder="Full address with pin code…" rows={4} required style={{ resize:'vertical' }} />
          </div>

          <h2 className="section-title" style={{ marginTop:'1.25rem' }}>Payment Method</h2>
          <div className="pay-opts">
            {[['cod','💵 Cash on Delivery'],['upi','📱 UPI'],['card','💳 Credit / Debit Card']].map(([val,label]) => (
              <label key={val} className={`pay-opt ${form.payment_method === val ? 'active' : ''}`}>
                <input type="radio" name="pay" value={val} checked={form.payment_method === val}
                       onChange={fc('payment_method')} />
                {label}
              </label>
            ))}
          </div>

          <div className="form-group" style={{ marginTop:'1.25rem' }}>
            <label className="form-label">Special instructions (optional)</label>
            <textarea value={form.notes} onChange={fc('notes')}
                      placeholder="Leave at door, call before delivery…" rows={2} style={{ resize:'vertical' }} />
          </div>
        </div>

        {/* Order summary */}
        <div className="checkout-summary">
          <div className="summary-card">
            <h2 className="section-title">Order Summary</h2>
            <div className="co-items">
              {cart.items.map(item => (
                <div key={item.id} className="co-item">
                  <img src={item.product.image_url || `https://placehold.co/48x48/e8f5e9/1b5e20?text=M`}
                       alt={item.product.name} className="co-img" />
                  <div className="co-info">
                    <div className="co-name">{item.product.name}</div>
                    <div className="co-qty">Qty: {item.quantity}</div>
                  </div>
                  <div className="co-price">{fmtCurrency(item.subtotal)}</div>
                </div>
              ))}
            </div>
            <div className="sum-divider" />
            <div className="sum-row"><span>Subtotal</span><span>{fmtCurrency(cart.subtotal)}</span></div>
            <div className="sum-row">
              <span>Delivery</span>
              <span style={{ color: cart.delivery_charge == 0 ? 'var(--green-dark)' : 'inherit', fontWeight: cart.delivery_charge == 0 ? 600 : 400 }}>
                {cart.delivery_charge == 0 ? 'FREE' : fmtCurrency(cart.delivery_charge)}
              </span>
            </div>
            <div className="sum-divider" />
            <div className="sum-total"><span>Total</span><span>{fmtCurrency(cart.total)}</span></div>
            <button className="btn btn-primary btn-full"
                    disabled={!form.delivery_address.trim() || orderMut.isPending}
                    onClick={() => orderMut.mutate()}>
              {orderMut.isPending ? '⟳ Placing order…' : `Place Order · ${fmtCurrency(cart.total)}`}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
