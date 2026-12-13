import React from 'react';
import { createRoot } from 'react-dom/client';

export function App() {
  return <main><h1>Items</h1></main>;
}

const root = typeof document !== 'undefined' ? document.getElementById('root') : null;
if (root) createRoot(root).render(<App />);
