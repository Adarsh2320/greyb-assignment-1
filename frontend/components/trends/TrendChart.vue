<template>
<div>
<canvas ref="canvas" />
<div v-if="!data || data.length===0" class="text-sm text-slate-500">No trend data</div>
</div>
</template>


<script setup>
import { onMounted, ref, watch } from 'vue'
import { Chart, registerables } from 'chart.js'
Chart.register(...registerables)
const props = defineProps({ data: { type: Array, default: () => [] } })
const canvas = ref(null)
let chart = null
onMounted(() => renderChart())
watch(() => props.data, () => renderChart())
function renderChart() {
if (!canvas.value) return
if (chart) chart.destroy()
const labels = props.data?.map(d => d.label) || []
const values = props.data?.map(d => d.value) || []
chart = new Chart(canvas.value.getContext('2d'), {
type: 'line',
data: { labels, datasets: [{ label: 'Trend', data: values, fill: false }] },
options: { responsive: true }
})
}
</script>