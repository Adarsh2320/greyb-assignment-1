<template>
  <div>
    <Navbar />

    <SearchBar @search="performSearch" />

    <Filters @applyFilters="applyFilters" />

    <ResultsList :results="papers" />
    <div class="grid gap-6 mt-10">
      <ResultCard v-for="paper in results" :key="paper.id" :paper="paper" />
    </div>
  </div>
</template>

<script setup>
import Navbar from "~/components/layout/Navbar.vue";
import SearchBar from "~/components/search/SearchBar.vue";
import Filters from "~/components/search/Filters.vue";
import ResultsList from "~/components/result/ResultsList.vue";
import ResultCard from "~/components/result/ResultCard.vue";

import { searchPapers } from "~/utils/api";

const papers = ref([]);

const searchQuery = ref("");
const filterOptions = ref({});

const performSearch = async (query) => {
  searchQuery.value = query;

  const res = await searchPapers({
    query,
    ...filterOptions.value,
  });

  papers.value = res.results || [];
};

const applyFilters = (filters) => {
  filterOptions.value = filters;
  performSearch(searchQuery.value);
};
</script>
