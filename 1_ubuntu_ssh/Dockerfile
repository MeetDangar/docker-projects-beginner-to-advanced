FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y openssh-server sudo && \
    mkdir /var/run/sshd && \
    echo 'meet:meetpassword' | chpasswd && \
    useradd -m -s /bin/bash dev && echo 'dev:devpass' | chpasswd && adduser dev sudo && \
    rm -rf /var/lib/apt/lists/*
# allow root login (for demo only) and permit password auth
RUN sed -i 's/#PermitRootLogin prohibit-password/PermitRootLogin yes/' /etc/ssh/sshd_config && \
    sed -i 's/PasswordAuthentication no/PasswordAuthentication yes/' /etc/ssh/sshd_config
EXPOSE 22
CMD ["/usr/sbin/sshd", "-D"]
