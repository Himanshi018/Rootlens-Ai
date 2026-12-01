"""External data connectors."""

from rootlens.connectors.prometheus import fetch_prometheus_metrics
from rootlens.core.settings import PrometheusConfig

__all__ = ["PrometheusConfig", "fetch_prometheus_metrics"]
