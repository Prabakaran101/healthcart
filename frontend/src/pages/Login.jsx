import React, { useState } from 'react';
import { Link, useNavigate, useLocation } from 'react-router-dom';
import toast from 'react-hot-toast';
import { useAuth } from '../context/AuthContext';
import './Auth.css';

export default function Login() {
  const { login }  = useAuth();
  const navigate   = useNavigate();
  const location   = useLocation();
  const from       = location.state?.from?.pathname || '/';
  const [form, setForm]       = useState({ email: '', password: '' });
  const [loading, setLoading] = useState(false);
  const [error, setError]     = useState('');

  const fc = k => e => setForm(f => ({ ...f, [k]: e.target.value }));

  const handleSubmit = async e => {
    e.preventDefault(); setError(''); setLoading(true);
    try {
      const user = await login(form.email, form.password);
      toast.success(`Welcome back, ${user.full_name.split(' ')[0]}!`);
      navigate(user.role === 'admin' ? '/admin' : from, { replace: true });
    } catch (err) {
      const msg = err.response?.data?.detail || 'Login failed.';
      setError(typeof msg === 'string' ? msg : 'Invalid credentials');
    } finally { setLoading(false); }
  };

  const fillDemo = role => setForm(
    role === 'admin'
      ? { email: 'admin@healthcart.com', password: 'Admin@123' }
      : { email: 'ravi@example.com',     password: 'User@1234' }
  );

  return (
    <div className="auth-page">
      <div className="auth-brand-panel">
        <div className="auth-brand-inner">
          <div className="auth-logo"><span>💊</span><span className="auth-logo-name">HealthCart</span></div>
          <h1 className="auth-tagline">Your trusted online pharmacy</h1>
          <p className="auth-sub">Genuine medicines and healthcare products delivered to your door.</p>
          <div className="auth-feats">
            {['100% Genuine products','Free delivery ₹499+','Easy returns','Expert support'].map(f => (
              <div key={f} className="auth-feat"><span className="check">✓</span>{f}</div>
            ))}
          </div>
        </div>
      </div>

      <div className="auth-form-panel">
        <div className="auth-card fade-up">
          <h2 className="auth-title">Sign in</h2>
          <p className="auth-desc">Access your HealthCart account</p>

          <div className="demo-bar">
            <span className="demo-label">Demo accounts:</span>
            <button type="button" className="demo-btn" onClick={() => fillDemo('admin')}>Admin</button>
            <button type="button" className="demo-btn" onClick={() => fillDemo('customer')}>Customer</button>
          </div>

          <form onSubmit={handleSubmit} className="auth-form">
            {error && <div className="auth-err">{error}</div>}
            <div className="form-group">
              <label className="form-label">Email</label>
              <input type="email" value={form.email} onChange={fc('email')} placeholder="you@example.com" required />
            </div>
            <div className="form-group">
              <label className="form-label">Password</label>
              <input type="password" value={form.password} onChange={fc('password')} placeholder="••••••••" required />
            </div>
            <button type="submit" className="btn btn-primary w-full" disabled={loading}>
              {loading ? '⟳ Signing in…' : 'Sign in'}
            </button>
          </form>
          <p className="auth-switch">New here? <Link to="/register">Create account</Link></p>
        </div>
      </div>
    </div>
  );
}
