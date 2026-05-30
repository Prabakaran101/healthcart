import React, { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import toast from 'react-hot-toast';
import api from '../utils/api';
import { fmtCurrency, fmtDate } from '../utils/format';
import './AdminDashboard.css';

const STATUSES = ['pending','confirmed','shipped','delivered','cancelled'];
const STATUS_STYLE = {
  pending:   { bg:'#fef3c7', color:'#92400e' },
  confirmed: { bg:'#dbeafe', color:'#1e40af' },
  shipped:   { bg:'#e0f2fe', color:'#075985' },
  delivered: { bg:'#d1fae5', color:'#065f46' },
  cancelled: { bg:'#fee2e2', color:'#991b1b' },
};

export default function AdminOrders() {
  const qc = useQueryClient();
  const [filter, setFilter] = useState('');

  const { data, isLoading } = useQuery({
    queryKey: ['admin-orders', filter],
    queryFn:  () => api.get('/admin/orders', {
      params: { status: filter || undefined }
    }).then(r => r.data),
  });

  const updateMut = useMutation({
    mutationFn: ({ id, status }) =>
      api.patch(`/admin/orders/${id}/status?status=${status}`),
    onSuccess: () => {
      toast.success('Order updated');
      qc.invalidateQueries({ queryKey: ['admin-orders'] });
      qc.invalidateQueries({ queryKey: ['admin-dashboard'] });
    },
    onError: e => toast.error(e.response?.data?.detail || 'Update failed'),
  });

  return (
    <div className="admin-page">
      <div className="admin-hdr">
        <h1 className="page-title" style={{ margin: 0 }}>All Orders</h1>
        <div style={{ display:'flex', gap:6, flexWrap:'wrap' }}>
          {['', ...STATUSES].map(s => (
            <button key={s}
              className={`btn btn-sm ${filter === s ? 'btn-primary' : 'btn-outline'}`}
              onClick={() => setFilter(s)}>
              {s || 'All'}
            </button>
          ))}
        </div>
      </div>

      {isLoading ? (
        <div className="spinner-center"><div className="spinner" /></div>
      ) : (
        <div className="admin-card">
          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Order Ref</th>
                  <th>Items</th>
                  <th>Total</th>
                  <th>Payment</th>
                  <th>Status</th>
                  <th>Date</th>
                  <th>Update</th>
                </tr>
              </thead>
              <tbody>
                {data?.data?.map(order => {
                  const st = STATUS_STYLE[order.status] || { bg:'#f3f4f6', color:'#374151' };
                  return (
                    <tr key={order.id}>
                      <td style={{ fontFamily:'monospace', fontSize:'.82rem', fontWeight:600 }}>
                        #{order.order_ref.slice(0,8).toUpperCase()}
                      </td>
                      <td style={{ fontSize:'.82rem', color:'var(--text-2)' }}>
                        {order.items?.length || 0} item{order.items?.length !== 1 ? 's' : ''}
                      </td>
                      <td style={{ fontWeight:600 }}>{fmtCurrency(order.total_amount)}</td>
                      <td style={{ fontSize:'.78rem', textTransform:'uppercase', color:'var(--text-2)' }}>
                        {order.payment_method}
                      </td>
                      <td>
                        <span className="status-pill"
                              style={{ background: st.bg, color: st.color }}>
                          {order.status}
                        </span>
                      </td>
                      <td style={{ fontSize:'.78rem', color:'var(--text-3)' }}>
                        {fmtDate(order.created_at)}
                      </td>
                      <td>
                        <select
                          value={order.status}
                          onChange={e => updateMut.mutate({ id: order.id, status: e.target.value })}
                          style={{ fontSize:'.78rem', padding:'4px 6px', borderRadius:6,
                                   border:'1px solid var(--border)', width:'auto', cursor:'pointer' }}
                        >
                          {STATUSES.map(s => <option key={s} value={s}>{s}</option>)}
                        </select>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
          {!data?.data?.length && (
            <p style={{ textAlign:'center', padding:'2rem', color:'var(--text-3)' }}>
              No orders found.
            </p>
          )}
          {data?.total > 0 && (
            <p style={{ fontSize:'.78rem', color:'var(--text-3)', padding:'.75rem 1rem', borderTop:'1px solid var(--border)' }}>
              Showing {data.data.length} of {data.total} orders
            </p>
          )}
        </div>
      )}
    </div>
  );
}
