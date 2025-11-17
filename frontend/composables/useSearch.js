import { ref } from 'vue'
import api from '~/utils/api'


export default function useSearch() {
const results = ref([])
const loading = ref(false)


async function search(query, filters = {}) {
loading.value = true
try {
const payload = { query: query || '', top_k: 10 }
const res = await api.post('/search', payload)
results.value = res.data?.results || []
} catch (err) {
console.error(err)
} finally { loading.value = false }
}


return { results, loading, search }
}