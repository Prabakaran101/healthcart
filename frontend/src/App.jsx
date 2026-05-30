import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import { CartProvider } from './context/CartContext';

import Layout       from './components/layout/Layout';
import Home         from './pages/Home';
import Products     from './pages/Products';
import ProductDetail from './pages/ProductDetail';
import Cart         from './pages/Cart';
import Checkout     from './pages/Checkout';
import Orders       from './pages/Orders';
import Profile      from './pages/Profile';
import Login        from './pages/Login';
import Register     from './pages/Register';
import AdminDashboard from './pages/AdminDashboard';
import AdminOrders  from './pages/AdminOrders';

const PrivateRoute = ({ children, adminOnly = false }) => {
  const { isAuthenticated, user } = useAuth();
  if (!isAuthenticated) return <Navigate to="/login" replace />;
  if (adminOnly && user?.role !== 'admin') return <Navigate to="/" replace />;
  return children;
};

const PublicRoute = ({ children }) => {
  const { isAuthenticated } = useAuth();
  return isAuthenticated ? <Navigate to="/" replace /> : children;
};

export default function App() {
  return (
    <AuthProvider>
      <CartProvider>
        <BrowserRouter>
          <Routes>
            <Route path="/login"    element={<PublicRoute><Login /></PublicRoute>} />
            <Route path="/register" element={<PublicRoute><Register /></PublicRoute>} />

            <Route path="/" element={<Layout />}>
              <Route index              element={<Home />} />
              <Route path="products"    element={<Products />} />
              <Route path="products/:slug" element={<ProductDetail />} />

              <Route path="cart"     element={<PrivateRoute><Cart /></PrivateRoute>} />
              <Route path="checkout" element={<PrivateRoute><Checkout /></PrivateRoute>} />
              <Route path="orders"   element={<PrivateRoute><Orders /></PrivateRoute>} />
              <Route path="profile"  element={<PrivateRoute><Profile /></PrivateRoute>} />

              <Route path="admin"        element={<PrivateRoute adminOnly><AdminDashboard /></PrivateRoute>} />
              <Route path="admin/orders" element={<PrivateRoute adminOnly><AdminOrders /></PrivateRoute>} />
            </Route>

            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        </BrowserRouter>
      </CartProvider>
    </AuthProvider>
  );
}
