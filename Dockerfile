# For inspection only: lists the tools without controlling anything.
FROM ubuntu:24.04
ARG TARGETARCH
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl \
 && case "${TARGETARCH:-amd64}" in \
      amd64) sum=a07617ccf94659da71ad3aff8c660b9a09cb5b888b0e133de6da51c4f32f9e26 ;; \
      arm64) sum=38f67d44dcaa99057101149f9d7da83681c72b37b329e47e1e378f2c1e7a6630 ;; \
      *) exit 1 ;; esac \
 && curl -fsSLo /tmp/m.deb "https://mouse2agent.com/download/mouse2agent_0.4.3_${TARGETARCH:-amd64}.deb" \
 && echo "$sum  /tmp/m.deb" | sha256sum -c - \
 && apt-get install -y --no-install-recommends /tmp/m.deb \
 && rm -rf /tmp/m.deb /var/lib/apt/lists/*
ENV HOME=/tmp
USER 65534:65534
CMD ["mouse2agent", "mcp"]
