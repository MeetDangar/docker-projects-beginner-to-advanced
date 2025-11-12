Apache static site
------------------
Build:
  docker build -t apache-static:latest .
Run:
  docker run -d -p 8080:80 --name apache-static apache-static:latest
Visit: http://localhost:8080
