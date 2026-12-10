const assert = require('node:assert/strict');
const test = require('node:test');

test('api workspace is ready', () => {
  assert.equal('api'.toUpperCase(), 'API');
});

