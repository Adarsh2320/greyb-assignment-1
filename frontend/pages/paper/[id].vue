<template>
  <div class="min-h-screen bg-gray-50 p-8">
    
    <!-- Back Button -->
    <NuxtLink to="/" class="text-blue-600 text-lg font-semibold hover:underline">
      ← Back to Search
    </NuxtLink>

    <div class="max-w-4xl mx-auto mt-8 bg-white p-8 rounded-xl shadow-lg">

      <!-- Title -->
      <h1 class="text-3xl font-bold text-gray-900 mb-4">
        {{ paper.title || "Untitled Paper" }}
      </h1>

      <!-- Meta Information -->
      <div class="flex flex-wrap gap-4 text-sm mb-6">

        <span class="px-4 py-2 bg-gray-100 rounded-md">
          📄 Type: {{ paper.doc_type || "Unknown" }}
        </span>

        <span class="px-4 py-2 bg-gray-100 rounded-md">
          📅 Year: {{ paper.pub_year || "N/A" }}
        </span>

        <span class="px-4 py-2 bg-gray-100 rounded-md">
          ⭐ Score: {{ paper.score?.toFixed(3) }}
        </span>

        <span class="px-4 py-2 bg-gray-100 rounded-md">
          📚 Citations: {{ paper.citation_count ?? "N/A" }}
        </span>

      </div>

      <!-- Abstract -->
      <h2 class="text-xl font-semibold mb-2">Abstract</h2>
      <p class="text-gray-700 leading-relaxed mb-8">
        {{ paper.abstract }}
      </p>

      <!-- Cluster Info -->
      <div
        v-if="paper.cluster"
        class="mt-10 bg-blue-50 border border-blue-200 p-6 rounded-lg"
      >
        <h3 class="text-lg font-semibold text-blue-700 mb-2">
          🔍 Cluster Information
        </h3>

        <p class="mb-2">
          <strong>Cluster ID:</strong> {{ paper.cluster.cluster_id }}
        </p>

        <p>
          <strong>Keywords:</strong>
          <span class="ml-2">
            <span
              v-for="(keyword, index) in paper.cluster.keywords"
              :key="index"
              class="px-2 py-1 bg-blue-100 rounded-md text-blue-700 text-sm mr-2"
            >
              {{ keyword }}
            </span>
          </span>
        </p>
      </div>

      <!-- Recommendations -->
      <div class="mt-12">
        <h3 class="text-xl font-semibold mb-4">🔗 Similar Papers</h3>

        <div v-if="recommendations.length === 0" class="text-gray-500">
          No recommendations available.
        </div>

        <div class="grid gap-4">
          <NuxtLink
            v-for="rec in recommendations"
            :key="rec.id"
            :to="`/paper/${rec.id}`"
            target="_blank"
            class="p-4 bg-gray-100 rounded-lg border hover:bg-gray-200 cursor-pointer"
          >
            <div class="font-semibold text-blue-700">{{ rec.title }}</div>
            <p class="text-sm text-gray-600">
              {{ rec.abstract.substring(0, 120) }}...
            </p>
          </NuxtLink>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useRoute } from "vue-router";
import { getPaperById, getRecommendations } from "~/utils/api";

const route = useRoute();

const paper = ref({});
const recommendations = ref([]);

onMounted(async () => {
  const id = route.params.id;

  // Fetch main paper details
  const data = await getPaperById(id);
  paper.value = data;

  // Fetch similar papers
  try {
    const recData = await getRecommendations(id);
    recommendations.value = recData.results || [];
  } catch (e) {
    console.warn("No recommendations");
  }
});
</script>
