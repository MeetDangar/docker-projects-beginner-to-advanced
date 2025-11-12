Flask demo app
--------------
Build:
  docker build -t flask-demo:latest .
Run:
  docker run -d -p 5000:5000 --name flask-demo flask-demo:latest
Visit: http://localhost:5000 and http://localhost:5000/api/greet?name=Meet
