const { test } = require('node:test');
const assert = require('node:assert');
const { slugify, formatINR, groupBy } = require('./utilities.js');
test('slugify', () => assert.strictEqual(slugify('Hello, Code Nagar!'), 'hello-code-nagar'));
test('formatINR uses Indian grouping', () => assert.ok(formatINR(100000).includes('1,00,000')));
test('groupBy', () => {
  const m = groupBy([{c:'a',v:1},{c:'a',v:2},{c:'b',v:3}], x => x.c);
  assert.strictEqual(m.get('a').length, 2);
});
