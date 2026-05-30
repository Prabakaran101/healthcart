export const fmtCurrency = (val) =>
  new Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR', minimumFractionDigits: 0 }).format(val ?? 0);

export const fmtDate = d =>
  new Date(d).toLocaleDateString('en-IN', { year: 'numeric', month: 'short', day: 'numeric' });

export const discountPct = (price, mrp) =>
  Math.round((1 - parseFloat(price) / parseFloat(mrp)) * 100);
