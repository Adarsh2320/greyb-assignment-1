<template>
  <div class="p-6 bg-white shadow rounded-lg">
    <h2 class="text-xl font-bold text-gray-800">{{ paper.title }}</h2>
    <p class="text-gray-600 mt-2">{{ paper.abstract }}</p>

    <div class="flex justify-between text-sm text-gray-500 mt-4">
      <span>Score: {{ paper.score.toFixed(3) }}</span>
      <span>ID: {{ paper.id }}</span>
    </div>
  </div>
</template>

<script setup>
defineProps({
  paper: Object
});
</script>
