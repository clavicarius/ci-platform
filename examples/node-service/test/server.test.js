const assert = require('node:assert/strict');
const { once } = require('node:events');
const test = require('node:test');
const server = require('../src/server');

test('responds with a greeting', async () => {
  server.listen(0);
  await once(server, 'listening');
  const { port } = server.address();

  try {
    const response = await fetch(`http://127.0.0.1:${port}`);
    assert.equal(response.status, 200);
    assert.equal(await response.text(), 'Hello from the example service\n');
  } finally {
    server.close();
    await once(server, 'close');
  }
});

