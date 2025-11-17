<template>
<button class="px-3 py-1 rounded bg-gray-100 text-sm" @click="$emit('click')">{{ cluster.keywords?.join(', ') || ('Cluster ' + cluster.cluster_id) }}</button>
</template>


<script setup>
const props = defineProps({ cluster: Object })
</script>