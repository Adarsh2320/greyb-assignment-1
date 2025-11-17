<template>
  <NuxtLink :to="`/paper/${paper.id}`" target="_blank">
    <div class="p-6 bg-white rounded-xl shadow hover:shadow-lg transition cursor-pointer">

      <!-- Title -->
      <h2 class="text-xl font-semibold text-blue-700 mb-2">
        {{ paper.title || "Untitled Paper" }}
      </h2>

      <!-- Abstract -->
      <p class="text-gray-700 text-sm mb-3">
        {{ paper.abstract }}
      </p>

      <!-- Meta Info -->
      <div class="flex flex-wrap gap-4 text-sm text-gray-600 mt-4">
        <span class="px-3 py-1 bg-gray-100 rounded-lg">
          📄 Type: {{ paper.doc_type || "Unknown" }}
        </span>

        <span class="px-3 py-1 bg-gray-100 rounded-lg">
          📅 Year: {{ paper.pub_year || "N/A" }}
        </span>

        <span class="px-3 py-1 bg-gray-100 rounded-lg">
          ⭐ Score: {{ paper.score?.toFixed(3) }}
        </span>
      </div>

    </div>
  </NuxtLink>
</template>

<script setup>
defineProps({
  paper: {
    type: Object,
    required: true,
  },
});
</script>
