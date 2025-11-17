<template>
  <div class="w-full max-w-2xl mx-auto mt-10">
    <input
      v-model="query"
      @keyup.enter="emitSearch"
      type="text"
      placeholder="Search research papers..."
      class="w-full px-5 py-3 border rounded-xl shadow-sm focus:ring-2 focus:ring-blue-500 outline-none"
    />

    <button
      @click="emitSearch"
      class="mt-3 w-full bg-blue-600 hover:bg-blue-700 text-white py-2 rounded-xl transition"
    >
      Search
    </button>
  </div>
</template>

<script setup>
const query = ref("");

const emit = defineEmits(["search"]);

const emitSearch = () => {
  emit("search", query.value);
};
</script>
