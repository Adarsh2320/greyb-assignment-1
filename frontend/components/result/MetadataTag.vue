<template>
<span class="text-xs px-2 py-1 rounded bg-slate-100 text-slate-700">{{ text }}</span>
</template>


<script setup>
const props = defineProps({ text: [String, Number] })
</script>