import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import toast from 'react-hot-toast';
import api from '../utils/api';
import { fmtCurrency } from '../utils/format';
import './Cart.css';

const fetchCart = () => api.get('/cart').then(r => r.data);

export default function Cart() {
  const navigate = useNavigate();
  const qc       = useQueryClient();

  const { data: cart, isLoading } = useQuery({ queryKey:['cart'], queryFn: fetchCart });

  const updateMut = useMutation({
    mutationFn: ({ id, qty }) => api.patch(`/cart/${id}`, { quantity: qty }),
    onSuccess:  () => qc.invalidateQueries({ queryKey:['cart'] }),
    onError:    e  => toast.error(e.response?.data?.detail || 'Update failed'),
  });

  const removeMut = useMutation({
    mutationFn: id => api.delete(`/cart/${id}`),
    onSuccess:  () => { qc.invalidateQueries({ queryKey:['cart'] }); toast.success('Item removed'); },
    onError:    e  => toast.error(e.response?.data?.detail || 'Remove failed'),
  });

  const clearMut = useMutation({
    mutationFn: () => api.delete('/cart'),
    onSuccess:  () => { qc.invalidateQueries({ queryKey:['cart'] }); toast.success('Cart cleared'); },
  });

  if (isLoading) return <div className="cart-page"><div className="spinner-center"><div className="spinner" /></div></div>;

  if (!cart?.items?.length) return (
    <div className="cart-page">
      <div className="cart-empty">
        <div className="empty-icon">🛒</div>
        <h2>Your cart is empty</h2>
        <p>Browse our medicines, vitamins and healthcare products.</p>
        <Link to="/products" className="btn btn-primary">Shop now</Link>
      </div>
    </div>
  );

  return (
    <div className="cart-page">
      <div className="cart-hdr">
        <h1 className="page-title" style={{ margin: 0 }}>
          My Cart <span className="cart-cnt">({cart.item_count})</span>
        </h1>
        <button className="clear-btn" onClick={() => clearMut.mutate()}>Clear all</button>
      </div>

      <div className="cart-layout">
        {/* Items list */}
        <div className="cart-items">
          {cart.items.map(item => (
            <div key={item.id} className="cart-item">
              <img src={item.product.image_url || `https://placehold.co/80x80/e8f5e9/1b5e20?text=M`}
                   alt={item.product.name} className="ci-img" />
              <div className="ci-info">
                <Link to={`/products/${item.product.slug}`} className="ci-name">{item.product.name}</Link>
                {item.product.brand && <div className="ci-brand">{item.product.brand}</div>}
                {item.product.unit  && <div className="ci-unit">{item.product.unit}</div>}
                <div className="ci-unit-price">{fmtCurrency(item.product.price)} each</div>
              </div>
              <div className="ci-controls">
                <div className="qty-ctrl">
                  <button onClick={() => updateMut.mutate({ id: item.id, qty: item.quantity - 1 })} disabled={item.quantity <= 1}>−</button>
                  <span>{item.quantity}</span>
                  <button onClick={() => updateMut.mutate({ id: item.id, qty: item.quantity + 1 })} disabled={item.quantity >= 10}>+</button>
                </div>
                <div className="ci-sub">{fmtCurrency(item.subtotal)}</div>
                <button className="ci-remove" onClick={() => removeMut.mutate(item.id)} title="Remove">✕</button>
              </div>
            </div>
          ))}
        </div>

        {/* Summary */}
        <div className="cart-summary">
          <div className="summary-card">
            <h2 className="summary-title">Order Summary</h2>
            <div className="sum-row"><span>Subtotal</span><span>{fmtCurrency(cart.subtotal)}</span></div>
            <div className="sum-row">
              <span>Delivery</span>
              <span style={{ color: cart.delivery_charge == 0 ? 'var(--green-dark)' : 'inherit', fontWeight: cart.delivery_charge == 0 ? 600 : 400 }}>
                {cart.delivery_charge == 0 ? 'FREE' : fmtCurrency(cart.delivery_charge)}
              </span>
            </div>
            {cart.delivery_charge > 0 && (
              <div className="free-hint">
                Add {fmtCurrency(499 - parseFloat(cart.subtotal))} more for FREE delivery
              </div>
            )}
            <div className="sum-divider" />
            <div className="sum-total"><span>Total</span><span>{fmtCurrency(cart.total)}</span></div>
            <button className="btn btn-primary btn-full" onClick={() => navigate('/checkout')}>
              Proceed to Checkout →
            </button>
            <Link to="/products" className="continue-link">← Continue shopping</Link>
          </div>
        </div>
      </div>
    </div>
  );
}
