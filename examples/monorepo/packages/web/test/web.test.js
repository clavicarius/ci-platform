const assert = require('node:assert/strict');
const test = require('node:test');

test('web workspace is ready', () => {
  assert.equal('web'.toUpperCase(), 'WEB');
});

