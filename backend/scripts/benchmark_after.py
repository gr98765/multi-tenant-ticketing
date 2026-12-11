{
  "label": "after",
  "dataset": {
    "organizations": 200,
    "services": 1245,
    "releases": 966141,
    "incidents": 157315
  },
  "org_releases": 17321,
  "endpoints": {
    "/dashboard/": {
      "p50_ms": 10.8,
      "p95_ms": 11.7
    },
    "/dashboard/reliability?days=30": {
      "p50_ms": 6.5,
      "p95_ms": 11.0
    },
    "/dashboard/reliability?days=365": {
      "p50_ms": 42.4,
      "p95_ms": 50.3
    }
  }
}