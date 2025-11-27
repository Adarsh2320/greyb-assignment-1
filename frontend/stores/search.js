import { defineStore } from "pinia";

export const useSearchStore = defineStore("search", {
  state: () => ({
    query: "",
    results: [],
    clusters: []
  }),

  actions: {
    setSearchData(data) {
      this.query = data.query;
      this.results = data.results ?? [];
      this.clusters = data.clusters ?? [];
    }
  }
});
