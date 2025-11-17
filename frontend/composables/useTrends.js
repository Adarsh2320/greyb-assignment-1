import { ref } from 'vue'
import api from '~/utils/api'
export default function useTrends() {
const trendData = ref([])
async function loadTrends() {
try {
const res = await api.get('/trends')
trendData.value = res.data || []
} catch (e) { trendData.value = [] }
}
return { trendData, loadTrends }
}