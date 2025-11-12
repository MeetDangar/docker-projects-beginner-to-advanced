Nginx static site
-----------------
Build:
  docker build -t nginx-static:latest .
Run:
  docker run -d -p 8081:80 --name nginx-static nginx-static:latest
Visit: http://localhost:8081
