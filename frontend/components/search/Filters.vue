<template>
  <div class="p-4 bg-white rounded-xl shadow mb-6">
    <h2 class="text-lg font-semibold mb-4">Filters</h2>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-4">

      <!-- Doc Type -->
      <div>
        <label class="text-sm font-medium">Document Type</label>
        <select v-model="filters.type"
                class="w-full mt-1 p-2 border rounded">
          <option value="">All</option>
          <option value="Research">Research</option>
          <option value="Survey">Survey</option>
          <option value="Review">Review</option>
        </select>
      </div>

      <!-- Year -->
      <div>
        <label class="text-sm font-medium">Year</label>
        <input
          v-model="filters.year"
          type="number"
          placeholder="e.g. 2022"
          class="w-full mt-1 p-2 border rounded"
        />
      </div>

      <!-- Min Score -->
      <div>
        <label class="text-sm font-medium">Min Score</label>
        <input
          v-model="filters.score"
          type="number"
          step="0.01"
          class="w-full mt-1 p-2 border rounded"
        />
      </div>
    </div>

    <!-- Apply Button -->
    <button
      class="mt-4 w-full bg-blue-600 text-white py-2 rounded hover:bg-blue-700"
      @click="applyFilters"
    >
      Apply Filters
    </button>
  </div>
</template>

<script setup>
import { ref, defineEmits } from "vue";

const emit = defineEmits(["apply"]);

const filters = ref({
  type: "",
  year: "",
  score: "",
});

function applyFilters() {
  emit("apply", filters.value);
}
</script>
