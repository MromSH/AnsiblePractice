from flask import Flask, render_template
from prometheus_flask_exporter import PrometheusMetrics
from prometheus_client import Info, REGISTRY
import os
import json

from host_type import define_host_type

app = Flask(__name__)
metrics = PrometheusMetrics(app)

host_type = Info('host_type', 'Information about host_type')
host_type.info({
    'host_type': define_host_type(),
})

@app.route('/')
def display_metrics():
    metrics_data = []
    for metric in REGISTRY.collect():
        for sample in metric.samples:
            metrics_data.append({
                'name': sample.name,
                'labels': dict(sample.labels),
                'value': sample.value
            })
    metrics_data.sort(key=lambda x: x['name'])
    
    return render_template('index.html', metrics=metrics_data, total=len(metrics_data))

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)