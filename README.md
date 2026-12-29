# OpenTelemetry observability demo

> Personal lab project built for learning and demonstration. It contains no employer code, data or configuration.

A FastAPI app sends logs, metrics and traces over OTLP to an OpenTelemetry Collector, which routes logs to Loki, metrics to Prometheus and traces to Tempo. Grafana reads all three.

```
app -> OTel Collector -> Loki | Prometheus | Tempo -> Grafana
```

## Run it

```bash
docker compose up --build -d
for i in $(seq 50); do curl -s localhost:8000/order >/dev/null; done
```

Open http://localhost:3000, go to Explore, and pick a data source:

- Tempo: search for service `orders`
- Loki: `{service_name="orders"}`
- Prometheus: `orders_created_total`

Single-node setup with local storage and anonymous Grafana access, for localhost only.
