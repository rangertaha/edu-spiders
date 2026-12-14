FROM python:3.13-slim AS build
WORKDIR /src
COPY pyproject.toml README.md LICENSE ./
COPY edu_spiders ./edu_spiders
RUN pip install --no-cache-dir --prefix=/install .

FROM python:3.13-slim
COPY --from=build /install /usr/local
RUN useradd --system --uid 10001 --home-dir /data --create-home scrapy
USER scrapy
WORKDIR /data
ENV PYTHONUNBUFFERED=1
VOLUME ["/data"]
ENTRYPOINT ["edu-spiders"]
CMD ["list"]
