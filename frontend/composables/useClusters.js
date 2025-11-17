import { ref } from 'vue'
import api from '~/utils/api'
export default function useClusters() {
const clusters = ref([])
async function loadClusters() {
try {
// placeholder: backend currently returns clusters embedded in /search — for now request a clusters endpoint if present
const res = await api.get('/clusters')
clusters.value = res.data || []
} catch (e) {
// fallback: empty
clusters.value = []
}
}
return { clusters, loadClusters }
}