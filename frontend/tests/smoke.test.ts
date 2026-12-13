import { expect, it } from 'vitest';
import { App } from '../src/main.js';

it('renders the app shell type', () => {
  expect(typeof App).toBe('function');
});
