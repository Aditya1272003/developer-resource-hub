'use strict';
function debounce(fn, waitMs) {
  let timer;
  return (...args) => { clearTimeout(timer); timer = setTimeout(() => fn(...args), waitMs); };
}
function slugify(text) {
  return String(text).toLowerCase().trim().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
}
function formatINR(amount) {
  return new Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR', maximumFractionDigits: 0 }).format(amount);
}
function groupBy(items, keyFn) {
  const out = new Map();
  for (const item of items) {
    const key = keyFn(item);
    if (!out.has(key)) out.set(key, []);
    out.get(key).push(item);
  }
  return out;
}
module.exports = { debounce, slugify, formatINR, groupBy };
