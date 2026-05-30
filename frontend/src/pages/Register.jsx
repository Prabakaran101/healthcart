import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import toast from 'react-hot-toast';
import { useAuth } from '../context/AuthContext';
import './Auth.css';

export default function Register() {
  const { register } = useAuth();
  const navigate     = useNavigate();
  const [form, setForm]       = useState({ full_name:'', email:'', password:'', phone:'', address:'' });
  const [loading, setLoading] = useState(false);
  const [error, setError]     = useState('');
  const fc = k => e => setForm(f => ({ ...f, [k]: e.target.value }));

  const handleSubmit = async e => {
    e.preventDefault(); setError(''); setLoading(true);
    try {
      await register(form);
      toast.success('Account created! Please sign in.');
      navigate('/login');
    } catch (err) {
      const msg = err.response?.data?.detail || 'Registration failed.';
      setError(typeof msg === 'string' ? msg : JSON.stringify(msg));
    } finally { setLoading(false); }
  };

  return (
    <div className="auth-page">
      <div className="auth-brand-panel">
        <div className="auth-brand-inner">
          <div className="auth-logo"><span>💊</span><span className="auth-logo-name">HealthCart</span></div>
          <h1 className="auth-tagline">Join 50,000+ healthy customers</h1>
          <p className="auth-sub">Get exclusive deals, track orders and manage health products — all in one place.</p>
        </div>
      </div>

      <div className="auth-form-panel">
        <div className="auth-card fade-up">
          <h2 className="auth-title">Create account</h2>
          <p className="auth-desc">Start shopping for genuine health products</p>

          <form onSubmit={handleSubmit} className="auth-form">
            {error && <div className="auth-err">{error}</div>}
            <div className="form-group">
              <label className="form-label">Full name</label>
              <input value={form.full_name} onChange={fc('full_name')} placeholder="Ravi Kumar" required minLength={2} />
            </div>
            <div className="form-group">
              <label className="form-label">Email</label>
              <input type="email" value={form.email} onChange={fc('email')} placeholder="ravi@example.com" required />
            </div>
            <div className="form-group">
              <label className="form-label">Password</label>
              <input type="password" value={form.password} onChange={fc('password')} placeholder="Min 8 characters" required minLength={8} />
            </div>
            <div className="form-group">
              <label className="form-label">Phone (optional)</label>
              <input value={form.phone} onChange={fc('phone')} placeholder="+91 98765 43210" />
            </div>
            <div className="form-group">
              <label className="form-label">Delivery address (optional)</label>
              <textarea value={form.address} onChange={fc('address')}
                        placeholder="123, MG Road, Bengaluru - 560001" rows={2}
                        style={{ resize:'vertical' }} />
            </div>
            <button type="submit" className="btn btn-primary w-full" disabled={loading}>
              {loading ? '⟳ Creating…' : 'Create account'}
            </button>
          </form>
          <p className="auth-switch">Already have an account? <Link to="/login">Sign in</Link></p>
        </div>
      </div>
    </div>
  );
}
