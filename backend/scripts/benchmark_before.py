{
  "label": "before",
  "dataset": {
    "organizations": 200,
    "services": 1245,
    "releases": 966141,
    "incidents": 157315
  },
  "org_releases": 17321,
  "endpoints": {
    "/dashboard/": {
      "p50_ms": 118.4,
      "p95_ms": 131.3
    },
    "/dashboard/reliability?days=30": {
      "p50_ms": 655.5,
      "p95_ms": 693.1
    },
    "/dashboard/reliability?days=365": {
      "p50_ms": 667.5,
      "p95_ms": 722.3
    }
  }
}