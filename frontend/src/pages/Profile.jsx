import React, { useState, useEffect } from 'react';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import toast from 'react-hot-toast';
import api from '../utils/api';
import { fmtDate } from '../utils/format';
import './Profile.css';

export default function Profile() {
  const qc = useQueryClient();
  const [editing, setEditing] = useState(false);
  const [form, setForm]       = useState({ full_name:'', phone:'' });
  const fc = k => e => setForm(f => ({ ...f, [k]: e.target.value }));

  const { data: profile } = useQuery({
    queryKey: ['profile'],
    queryFn:  () => api.get('/auth/me').then(r => r.data),
  });

  useEffect(() => {
    if (profile) setForm({ full_name: profile.full_name, phone: profile.phone || '' });
  }, [profile]);

  const updateMut = useMutation({
    mutationFn: d => api.put('/auth/me', d),
    onSuccess:  () => {
      toast.success('Profile updated');
      qc.invalidateQueries({ queryKey:['profile'] });
      setEditing(false);
    },
    onError: e => toast.error(e.response?.data?.detail || 'Update failed'),
  });

  return (
    <div className="profile-page">
      <h1 className="page-title">My Profile</h1>
      {profile && (
        <div className="profile-card">
          <div className="profile-top">
            <div className="profile-avatar">{profile.full_name?.[0]?.toUpperCase()}</div>
            <div>
              <div className="profile-name">{profile.full_name}</div>
              <span className={`role-badge ${profile.role}`}>{profile.role}</span>
              <div className="profile-since">Member since {fmtDate(profile.created_at)}</div>
            </div>
          </div>

          {!editing ? (
            <div className="profile-fields">
              {[['Email', profile.email], ['Phone', profile.phone || '—']].map(([l,v]) => (
                <div key={l} className="pf-row">
                  <span className="pf-label">{l}</span>
                  <span className="pf-value">{v}</span>
                </div>
              ))}
              <button className="btn btn-outline btn-sm" style={{ alignSelf:'flex-start', marginTop:8 }}
                      onClick={() => setEditing(true)}>
                Edit profile
              </button>
            </div>
          ) : (
            <form className="profile-form" onSubmit={e => { e.preventDefault(); updateMut.mutate(form); }}>
              <div className="form-group">
                <label className="form-label">Full name</label>
                <input value={form.full_name} onChange={fc('full_name')} required />
              </div>
              <div className="form-group">
                <label className="form-label">Phone</label>
                <input value={form.phone} onChange={fc('phone')} placeholder="+91 98765 43210" />
              </div>
              <div style={{ display:'flex', gap:8 }}>
                <button type="submit" className="btn btn-primary btn-sm"
                        disabled={updateMut.isPending}>
                  {updateMut.isPending ? 'Saving…' : 'Save changes'}
                </button>
                <button type="button" className="btn btn-outline btn-sm"
                        onClick={() => setEditing(false)}>Cancel</button>
              </div>
            </form>
          )}
        </div>
      )}
    </div>
  );
}
