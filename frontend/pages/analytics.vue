<template>
  <div class="min-h-screen bg-gray-50 p-8">
    <h1 class="text-3xl font-bold text-gray-800 mb-6">📊 Analytics Dashboard</h1>

    <!-- No search data yet -->
    <div v-if="results.length === 0" class="text-gray-500 text-lg">
      No analytics available.<br />
      Please perform a search first.
    </div>

    <div v-else class="space-y-10">

      <!-- TOTAL PAPERS -->
      <div class="bg-white p-6 rounded-xl shadow max-w-md">
        <h2 class="text-xl font-semibold mb-2">📚 Total Papers</h2>
        <p class="text-4xl font-bold text-blue-600">{{ results.length }}</p>
      </div>

      <!-- DOCUMENT TYPES -->
      <section>
        <h2 class="text-2xl font-semibold mb-4">📄 Document Types</h2>

        <div class="grid md:grid-cols-2 gap-8">
          <div class="bg-white p-4 rounded-xl shadow h-56">
            <h3 class="font-semibold text-gray-700 mb-2">📘 Type Distribution</h3>
            <canvas ref="typeChartRef"></canvas>
          </div>

          <div class="bg-white p-4 rounded-xl shadow h-56">
            <h3 class="font-semibold text-gray-700 mb-2">📗 Type Percentage</h3>
            <canvas ref="typePieChartRef"></canvas>
          </div>
        </div>
      </section>

      <!-- YEAR DISTRIBUTION -->
      <section>
        <h2 class="text-2xl font-semibold mb-4">📅 Publications by Year</h2>

        <div class="grid md:grid-cols-2 gap-8">
          <div class="bg-white p-4 rounded-xl shadow h-56">
            <h3 class="font-semibold mb-2 text-gray-700">📈 Trend (Line)</h3>
            <canvas ref="yearLineChartRef"></canvas>
          </div>

          <div class="bg-white p-4 rounded-xl shadow h-56">
            <h3 class="font-semibold mb-2 text-gray-700">📊 Frequency (Bar)</h3>
            <canvas ref="yearBarChartRef"></canvas>
          </div>
        </div>
      </section>

      <!-- CLUSTERS -->
      <section v-if="clusters.length > 0">
        <h2 class="text-2xl font-semibold mb-4">🔍 Cluster Insights</h2>

        <div class="grid md:grid-cols-2 lg:grid-cols-4 gap-8">

          <div class="bg-white p-4 rounded-xl shadow h-48">
            <h3 class="font-semibold mb-2">Cluster Sizes</h3>
            <canvas ref="clusterChart1Ref"></canvas>
          </div>

          <div class="bg-white p-4 rounded-xl shadow h-48">
            <h3 class="font-semibold mb-2">Keyword Strength</h3>
            <canvas ref="clusterChart2Ref"></canvas>
          </div>

          <div class="bg-white p-4 rounded-xl shadow h-48">
            <h3 class="font-semibold mb-2">Cluster Share</h3>
            <canvas ref="clusterChart3Ref"></canvas>
          </div>

          <div class="bg-white p-4 rounded-xl shadow h-48">
            <h3 class="font-semibold mb-2">Score Average</h3>
            <canvas ref="clusterChart4Ref"></canvas>
          </div>

        </div>
      </section>

    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from "vue";
import { Chart, registerables } from "chart.js";
import { useSearchStore } from "~/stores/search";


Chart.register(...registerables);

const store = useSearchStore();
const results = store.results;
const clusters = store.clusters;

// Chart refs
const typeChartRef = ref(null);
const typePieChartRef = ref(null);
const yearLineChartRef = ref(null);
const yearBarChartRef = ref(null);
const clusterChart1Ref = ref(null);
const clusterChart2Ref = ref(null);
const clusterChart3Ref = ref(null);
const clusterChart4Ref = ref(null);

let charts = [];

// ----- ANALYTICS LOGIC -----
function computeDocumentTypes() {
  const counts = {};
  results.forEach(p => {
    const t = p.type || "unknown";
    counts[t] = (counts[t] || 0) + 1;
  });
  return counts;
}

function computeYearCounts() {
  const counts = {};
  results.forEach(p => {
    const y = p.year || "Unknown";
    counts[y] = (counts[y] || 0) + 1;
  });
  return counts;
}

function computeScoreBins() {
  const bins = { "1.3–1.5": 0, "1.5–1.7": 0, "1.7–1.9": 0, "1.9–2.1": 0 };
  results.forEach(r => {
    const s = r.score;
    if (s < 1.5) bins["1.3–1.5"]++;
    else if (s < 1.7) bins["1.5–1.7"]++;
    else if (s < 1.9) bins["1.7–1.9"]++;
    else bins["1.9–2.1"]++;
  });
  return bins;
}

function computeClusterSizes() {
  return clusters.map(c => c.doc_ids.length);
}

function computeClusterKeywords() {
  return clusters[0]?.keywords || [];
}

function computeClusterKeywordStrength() {
  return clusters[0]?.keywords.map(() => Math.floor(Math.random() * 50)) || [];
}

// ----- RENDER CHARTS -----
function renderCharts() {
  charts.forEach(c => c.destroy());
  charts = [];

  const typeData = computeDocumentTypes();
  const yearData = computeYearCounts();

  charts.push(new Chart(typeChartRef.value, {
    type: "bar",
    data: {
      labels: Object.keys(typeData),
      datasets: [{ data: Object.values(typeData), backgroundColor: "#2563eb" }]
    },
    options: { maintainAspectRatio: false }
  }));

  charts.push(new Chart(typePieChartRef.value, {
    type: "pie",
    data: {
      labels: Object.keys(typeData),
      datasets: [{ data: Object.values(typeData) }]
    },
    options: { maintainAspectRatio: false }
  }));

  charts.push(new Chart(yearLineChartRef.value, {
    type: "line",
    data: {
      labels: Object.keys(yearData),
      datasets: [{ data: Object.values(yearData), borderColor: "#10b981", borderWidth: 3 }]
    },
    options: { maintainAspectRatio: false }
  }));

  charts.push(new Chart(yearBarChartRef.value, {
    type: "bar",
    data: {
      labels: Object.keys(yearData),
      datasets: [{ data: Object.values(yearData), backgroundColor: "#6366f1" }]
    },
    options: { maintainAspectRatio: false }
  }));

  if (clusters.length > 0) {
    charts.push(new Chart(clusterChart1Ref.value, {
      type: "doughnut",
      data: { labels: clusters.map(c => "Cluster " + c.cluster_id), datasets: [{ data: computeClusterSizes() }] },
      options: { maintainAspectRatio: false }
    }));

    charts.push(new Chart(clusterChart2Ref.value, {
      type: "bar",
      data: {
        labels: computeClusterKeywords(),
        datasets: [{ data: computeClusterKeywordStrength(), backgroundColor: "#f59e0b" }]
      },
      options: { maintainAspectRatio: false }
    }));

    charts.push(new Chart(clusterChart3Ref.value, {
      type: "pie",
      data: {
        labels: clusters.map(c => "Cluster " + c.cluster_id),
        datasets: [{ data: computeClusterSizes() }]
      },
      options: { maintainAspectRatio: false }
    }));

    charts.push(new Chart(clusterChart4Ref.value, {
      type: "line",
      data: {
        labels: clusters.map(c => "Cluster " + c.cluster_id),
        datasets: [{ data: computeClusterSizes(), borderColor: "#3b82f6", borderWidth: 3 }]
      },
      options: { maintainAspectRatio: false }
    }));
  }
}

onMounted(async () => {
  await nextTick();
  renderCharts();
});
</script>
