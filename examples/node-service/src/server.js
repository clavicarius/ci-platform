const http = require('node:http');

const server = http.createServer((_request, response) => {
  response.writeHead(200, { 'content-type': 'text/plain' });
  response.end('Hello from the example service\n');
});

if (require.main === module) {
  server.listen(process.env.PORT || 3000);
}

module.exports = server;

