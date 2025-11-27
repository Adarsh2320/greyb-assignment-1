<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Header -->
    <header class="p-6 shadow bg-white">
      <h1 class="text-3xl font-bold text-blue-600 flex items-center gap-3">
        🔍 Research Explorer
      </h1>
    </header>

    <!-- Search Section -->
    <section class="max-w-4xl mx-auto mt-10 px-4">
      <SearchBar @search="handleSearch" />
    </section>

    <!-- Filters Section -->
    <section class="max-w-4xl mx-auto mt-6 px-4">
      <Filters @apply="handleFilters" />
    </section>

    <!-- Results Section -->
    <section class="max-w-4xl mx-auto mt-10 px-4">
      <div v-if="loading" class="text-center text-lg">Loading...</div>

      <div
        v-if="results.length === 0 && !loading"
        class="text-center text-gray-500 mt-10"
      >
        No results yet — try searching for something!
      </div>

      <div class="grid gap-6 mt-10">
        <ResultCard v-for="paper in results" :key="paper.id" :paper="paper" />
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { searchPapers } from "../utils/api";
import { filterPapers } from "../utils/api";

import SearchBar from "../components/search/SearchBar.vue";
import ResultCard from "../components/result/ResultCard.vue";
import Filters from "../components/search/Filters.vue";
import { useSearchStore } from "~/stores/search";
const searchStore = useSearchStore();

const query = ref("");
const results = ref([]);
const loading = ref(false);


async function handleSearch(text) {
  loading.value = true;
  try {
    const data = await searchPapers({ query: text });
    results.value = data.results || [];
    searchStore.setSearchData(data);
  } catch (err) {
    console.error("Search error:", err);
  }
  loading.value = false;
}

async function handleFilters(filters) {
  loading.value = true;
  try {
    const data = await filterPapers(filters);
    results.value = data.results || [];
    searchStore.setSearchData(data);
  } catch (err) {
    console.error("Filter error:", err);
  }

  loading.value = false;
}

</script>
