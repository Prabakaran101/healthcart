import React, { useState } from 'react';
import { Outlet, Link, NavLink, useNavigate } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { useAuth } from '../../context/AuthContext';
import api from '../../utils/api';
import './Layout.css';

export default function Layout() {
  const { user, logout, isAuthenticated } = useAuth();
  const navigate = useNavigate();
  const [menuOpen, setMenuOpen] = useState(false);

  const { data: cart } = useQuery({
    queryKey: ['cart'],
    queryFn:  () => api.get('/cart').then(r => r.data),
    enabled:  isAuthenticated,
  });

  const handleLogout = () => { logout(); navigate('/login'); };
  const cartCount    = cart?.item_count || 0;

  return (
    <div className="app-layout">
      <header className="navbar">
        <div className="navbar-inner">
          {/* Brand */}
          <Link to="/" className="brand">
            <span className="brand-icon">💊</span>
            <span className="brand-text">HealthCart</span>
          </Link>

          {/* Center nav */}
          <nav className="nav-links">
            <NavLink to="/products" className={({ isActive }) => isActive ? 'nav-link active' : 'nav-link'}>
              Products
            </NavLink>
            {user?.role === 'admin' && (
              <NavLink to="/admin" className={({ isActive }) => isActive ? 'nav-link active' : 'nav-link'}>
                Admin
              </NavLink>
            )}
          </nav>

          {/* Right side */}
          <div className="nav-right">
            {isAuthenticated ? (
              <>
                <Link to="/cart" className="cart-btn">
                  <span>🛒</span>
                  <span>Cart</span>
                  {cartCount > 0 && <span className="cart-badge">{cartCount}</span>}
                </Link>
                <div className="user-menu-wrap">
                  <button className="user-btn" onClick={() => setMenuOpen(o => !o)}>
                    <span className="user-avatar">{user?.full_name?.[0]?.toUpperCase()}</span>
                    <span className="user-name">{user?.full_name?.split(' ')[0]}</span>
                    <span style={{ fontSize: '0.7rem' }}>▾</span>
                  </button>
                  {menuOpen && (
                    <div className="user-dropdown">
                      <Link to="/orders"  className="dropdown-item" onClick={() => setMenuOpen(false)}>📦 My Orders</Link>
                      <Link to="/profile" className="dropdown-item" onClick={() => setMenuOpen(false)}>👤 Profile</Link>
                      {user?.role === 'admin' && (
                        <Link to="/admin" className="dropdown-item" onClick={() => setMenuOpen(false)}>⚙️ Admin</Link>
                      )}
                      <div className="dropdown-divider" />
                      <button className="dropdown-item danger" onClick={handleLogout}>⏻ Sign out</button>
                    </div>
                  )}
                </div>
              </>
            ) : (
              <div className="auth-links">
                <Link to="/login"    className="btn btn-outline btn-sm">Login</Link>
                <Link to="/register" className="btn btn-primary btn-sm">Sign up</Link>
              </div>
            )}
          </div>
        </div>
      </header>

      {menuOpen && <div className="overlay" onClick={() => setMenuOpen(false)} />}

      <main className="main-content">
        <Outlet />
      </main>

      <footer className="footer">
        <div className="footer-inner">
          <div className="footer-brand">
            <span className="brand-icon">💊</span>
            <span className="brand-text">HealthCart</span>
          </div>
          <p className="footer-copy">© 2024 HealthCart. Genuine medicines, delivered with care.</p>
          <div className="footer-links">
            <span>100% Genuine</span>
            <span>·</span>
            <span>Free delivery ₹499+</span>
            <span>·</span>
            <span>24/7 Support</span>
          </div>
        </div>
      </footer>
    </div>
  );
}
