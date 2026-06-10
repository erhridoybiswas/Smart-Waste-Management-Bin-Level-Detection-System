// Initialize gauge
const gaugeData = [{
  type: "indicator",
  mode: "gauge+number",
  value: 0,
  title: { text: "Fill %" },
  gauge: {
    axis: { range: [0, 100] },
    bar: { color: "#2c3e50" },
    steps: [
      { range: [0, 30], color: "#2ecc71" },
      { range: [30, 75], color: "#f1c40f" },
      { range: [75, 100], color: "#e74c3c" }
    ],
    threshold: {
      line: { color: "red", width: 4 },
      thickness: 0.8,
      value: 80
    }
  }
}];
const gaugeLayout = { margin: { t: 0, b: 0 } };
Plotly.newPlot('gauge', gaugeData, gaugeLayout, {responsive: true});

function updateGauge(value) {
  Plotly.animate('gauge', {data: [{value: value}]});
}

function updateStatus(data) {
  document.getElementById('status-text').innerText = data.status || 'Empty';
  const alertBadge = document.getElementById('alert-badge');
  if (data.alert === 'YES') {
    alertBadge.innerText = 'ALERT: Bin Full!';
    alertBadge.className = 'badge-alert';
  } else {
    alertBadge.innerText = 'No Alert';
    alertBadge.className = 'badge-ok';
  }
  document.getElementById('distance-info').innerText = 
    `Distance: ${data.distance?.toFixed(1)} cm`;
}

function updateChart(history) {
  const timestamps = history.map(d => d.timestamp);
  const fills = history.map(d => d.fill_percent);
  const trace = {
    x: timestamps,
    y: fills,
    type: 'scatter',
    mode: 'lines+markers',
    marker: { color: '#2c3e50' },
    line: { shape: 'spline' }
  };
  const layout = {
    margin: { t: 10 },
    xaxis: { title: 'Time' },
    yaxis: { title: 'Fill %', range: [0, 100] }
  };
  Plotly.newPlot('history-chart', [trace], layout, {responsive: true});
}

function fetchLatest() {
  fetch('/data/latest')
    .then(res => res.json())
    .then(data => {
      updateGauge(data.fill_percent);
      updateStatus(data);
    });
}

function fetchHistory() {
  fetch('/data/history')
    .then(res => res.json())
    .then(data => {
      if (data && data.length) updateChart(data);
    });
}

// Update every 3 seconds
setInterval(() => {
  fetchLatest();
  fetchHistory();
}, 3000);
// Initial load
fetchLatest();
fetchHistory();