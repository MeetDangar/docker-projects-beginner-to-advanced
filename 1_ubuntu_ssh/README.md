Ubuntu SSH demo container
------------------------
Build:
  docker build -t ubuntu-ssh:latest .
Run:
  docker run -d -p 2222:22 --name ubuntu-ssh ubuntu-ssh:latest
SSH:
  ssh dev@localhost -p 2222  (password: devpass)
Notes:
  - Password login and root login enabled for demo only. Don't use in production.
