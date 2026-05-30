import React, { createContext, useContext, useCallback } from 'react';
import { useQueryClient } from '@tanstack/react-query';
import api from '../utils/api';

const CartContext = createContext(null);

export const CartProvider = ({ children }) => {
  const qc = useQueryClient();

  const addToCart = useCallback(async (productId, quantity = 1) => {
    await api.post('/cart', { product_id: productId, quantity });
    qc.invalidateQueries({ queryKey: ['cart'] });
  }, [qc]);

  return (
    <CartContext.Provider value={{ addToCart }}>
      {children}
    </CartContext.Provider>
  );
};

export const useCart = () => {
  const ctx = useContext(CartContext);
  if (!ctx) throw new Error('useCart must be used inside CartProvider');
  return ctx;
};
