<template>
  <div class="max-w-5xl mx-auto p-6">
    <h1 class="text-3xl font-bold mb-6">Cluster Groups</h1>

    <div v-if="loading" class="text-center text-xl font-semibold mt-10">
      Loading clusters...
    </div>

    <div v-else>
      <div
        v-for="cluster in clusters"
        :key="cluster.cluster_id"
        class="mb-4 border border-gray-200 rounded-lg shadow-sm"
      >
        <!-- Cluster Header -->
        <div
          class="flex justify-between items-center p-4 cursor-pointer"
          :style="{ backgroundColor: cluster.color + '22' }"
          @click="toggleCluster(cluster.cluster_id)"
        >
          <div>
            <h2 class="text-xl font-semibold" :style="{ color: cluster.color }">
              Cluster {{ cluster.cluster_id }}
            </h2>
            <p class="text-sm text-gray-700 font-medium">🏷 {{ cluster.topic }}</p>
          </div>
          <span class="text-2xl">
            {{ openCluster === cluster.cluster_id ? '▲' : '▼' }}
          </span>
        </div>

        <!-- Paper List -->
        <div v-if="openCluster === cluster.cluster_id" class="p-4 space-y-4 bg-white">
          <div
            v-for="paper in cluster.papers"
            :key="paper.paper_id"
            class="p-4 border border-gray-100 rounded-md hover:shadow-md transition"
          >
            <h3 class="text-lg font-semibold">{{ paper.title }}</h3>
            <p class="text-sm text-gray-600">{{ paper.abstract }}</p>

            <div class="flex gap-4 text-sm text-gray-500 mt-2">
              <span>📅 {{ paper.year }}</span>
              <span>📚 Citations: {{ paper.citations }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

const clusters = ref([]);
const loading = ref(true);
const openCluster = ref(null);

function toggleCluster(id) {
  openCluster.value = openCluster.value === id ? null : id;
}

async function fetchClusters() {
  try {
    const response = await axios.get("http://localhost:8000/api/cluster/groups");
    clusters.value = response.data.clusters;
  } catch (err) {
    console.error("Error fetching clusters:", err);
  } finally {
    loading.value = false;
  }
}

onMounted(() => {
  fetchClusters();
});
</script>

<style>
/* Optional smooth animation */
</style>
