FROM python:3.11-alpine

WORKDIR /netphantom

COPY REQUIREMENTS /netphantom/REQUIREMENTS
RUN pip install --no-cache-dir -r REQUIREMENTS

COPY . /netphantom
RUN chmod +x /netphantom/netphantom-cli /netphantom/netphantom-web

ENTRYPOINT ["./netphantom-cli"]
