import axios from "axios";

// Always use absolute URL for Nuxt SSR
const API_BASE = "http://127.0.0.1:8000";

// Create axios instance
const api = axios.create({
  baseURL: API_BASE,
  timeout: 15000,
  headers: {
    "Accept": "application/json",
    "Content-Type": "application/json",
  },
});

/**
 * 🔍 SEARCH PAPERS
 */
export async function searchPapers(query, topK = 5) {
  try {
    const response = await api.post("/search", {
      query: String(query),
      top_k: Number(topK),
    });
    return response.data;
  } catch (err) {
    console.error("Search API Error:", err.response?.data || err);
    throw err;
  }
}

/**
 * 📄 GET PAPER DETAILS BY ID
 */
export async function getPaperById(paperId) {
  try {
    const response = await api.get(`/paper/${paperId}`);
    return response.data;
  } catch (err) {
    console.error("Paper Fetch Error:", err.response?.data || err);
    throw err;
  }
}

/**
 * 📊 GET ANALYTICS
 */
export async function getAnalytics() {
  try {
    const response = await api.get("/analytics");
    return response.data;
  } catch (err) {
    console.error("Analytics API Error:", err.response?.data || err);
    throw err;
  }
}

/**
 * 📁 GET AVAILABLE FILTER OPTIONS
 */
export async function getFilters() {
  try {
    const response = await api.get("/filter");
    return response.data;
  } catch (err) {
    console.error("Filters API Error:", err.response?.data || err);
    throw err;
  }
}

/**
 * 🎯 APPLY FILTERS
 */
export async function filterPapers(filters) {
  console.log("Applying filters:", filters);
  try {
    const response = await api.post("/filter", filters);
    return response.data;
  } catch (err) {
    console.error("Filter API Error:", err.response?.data || err);
    throw err;
  }
}

/**
 * 🔢 GET RECOMMENDATIONS
 */
export async function getRecommendations(paperId) {
  try {
    const response = await api.get(`/recommend/${paperId}`);
    return response.data;
  } catch (err) {
    console.error("Recommendations API Error:", err.response?.data || err);
    throw err;
  }
}

/**
 * 🧪 TEST EMBEDDING ENDPOINT
 */
export async function testEmbedding(query) {
  try {
    const response = await api.post("/embed", { query });
    return response.data;
  } catch (err) {
    console.error("Embedding API Error:", err.response?.data || err);
    throw err;
  }
}

export default {
  searchPapers,
  getPaperById,
  getFilters,
  filterPapers,
  getAnalytics,
  getRecommendations,
  testEmbedding,
};
