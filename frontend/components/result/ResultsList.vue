<template>
  <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mt-10 px-8">
    <ResultCard
      v-for="p in results"
      :key="p.id"
      :paper="p"
    />
  </div>

  <p v-if="!results.length" class="text-center text-gray-500 mt-20">
    No results found — try a different search.
  </p>
</template>

<script setup>
import ResultCard from "./ResultCard.vue";

defineProps({
  results: Array
});
</script>
