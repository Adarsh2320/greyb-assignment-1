<template>
<div class="p-6 text-center text-slate-500">{{ message || 'Nothing here' }}</div>
</template>
<script setup>
const props = defineProps({ message: String })
</script>