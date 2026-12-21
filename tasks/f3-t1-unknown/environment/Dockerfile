FROM python:3.12-slim
WORKDIR /app
COPY pb/ /opt/pb/
COPY state.bin /opt/pb/state.bin
COPY pbtool /usr/local/bin/pbtool
RUN chmod +x /usr/local/bin/pbtool
