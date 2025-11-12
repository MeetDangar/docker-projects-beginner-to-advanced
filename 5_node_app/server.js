const express = require('express');
const app = express();
const port = process.env.PORT || 3000;

app.get('/', (req, res) => {
  res.send('Hello from Node.js Express app in Docker!');
});

app.get('/api/echo', (req, res) => {
  const q = req.query.q || 'hello';
  res.json({echo: q});
});

app.listen(port, () => console.log(`Server listening on ${port}`));
