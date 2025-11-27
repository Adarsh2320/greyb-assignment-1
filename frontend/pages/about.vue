<template>
  <div class="min-h-screen bg-gray-50 p-10">

    <!-- Page Title -->
    <h1 class="text-4xl font-extrabold text-gray-800 mb-6">
      👋 About Research Explorer
    </h1>

    <div class="max-w-5xl mx-auto bg-white p-12 md:p-16 rounded-2xl shadow-lg">

      <!-- Intro Section -->
      <section class="mb-12">
        <h2 class="text-2xl font-semibold text-gray-900 mb-4">🚀 What Is Research Explorer?</h2>
        <p class="text-gray-700 leading-relaxed">
          <strong>Research Explorer</strong> is an intelligent semantic search platform designed to
          help students, researchers, and professionals quickly discover relevant academic papers.
          Unlike traditional keyword search, this system uses
          <span class="font-semibold">AI-based embeddings</span> to understand meaning,
          context, and semantic relationships — allowing you to find deeper, more accurate results.
        </p>
      </section>

      <!-- How to Use -->
      <section class="mb-12">
        <h2 class="text-2xl font-semibold text-gray-900 mb-4">📘 How to Use</h2>

        <ol class="space-y-5 text-gray-700 list-decimal pl-6">
          <li>
            <strong>Go to the Search Page</strong> and type any topic such as  
            <em>“Deep learning for images”</em> or <em>“Cybersecurity in IoT”</em>.
            You’ll receive semantically matched research papers.
          </li>

          <li>
            <strong>Use the Filters</strong> — refine results by:
            <ul class="list-disc ml-6 mt-2">
              <li>Research Type (survey, review, research)</li>
              <li>Publication Year</li>
              <li>Score Range</li>
            </ul>
          </li>

          <li>
            <strong>Click on any paper</strong> to open a detailed page containing:
            abstract, metadata, citation count, and recommendations.
          </li>

          <li>
            <strong>Explore Analytics</strong> to understand:
            document distribution, top years, and data insights.
          </li>

          <li>
            <strong>Use the Clustering Page</strong> to see how papers are grouped into natural clusters.
          </li>
        </ol>
      </section>

      <!-- Clustering Features -->
      <section class="mb-12">
        <h2 class="text-2xl font-semibold text-gray-900 mb-4">🧠 About Clustering</h2>

        <p class="text-gray-700 leading-relaxed mb-4">
          Research Explorer includes an experimental <strong>K-Means clustering feature</strong> that
          automatically groups similar research papers together based on semantic similarity.
        </p>

        <ul class="space-y-4 text-gray-700">
          <li class="flex items-start gap-4">
            <span class="text-purple-600 text-xl">🔮</span>
            <p><strong>AI Groups Papers</strong> into clusters such as “Machine Learning”, “Cybersecurity”, etc.</p>
          </li>

          <li class="flex items-start gap-4">
            <span class="text-purple-600 text-xl">📂</span>
            <p><strong>Browse Clustered Collections</strong> to explore related documents in one place.</p>
          </li>

          <li class="flex items-start gap-4">
            <span class="text-purple-600 text-xl">📊</span>
            <p><strong>Cluster Insights</strong> help you understand topic structure in the dataset.</p>
          </li>

          <li class="flex items-start gap-4">
            <span class="text-purple-600 text-xl">⚙</span>
            <p><strong>Dynamic Clustering</strong> — you can choose the number of clusters (e.g., 3, 5, 7).</p>
          </li>
        </ul>
      </section>

      <!-- Features -->
      <section class="mb-12">
        <h2 class="text-2xl font-semibold text-gray-900 mb-4">✨ Key Features</h2>

        <ul class="space-y-5 text-gray-700">
          <li class="flex items-start gap-4">
            <span class="text-blue-600 text-xl">🔍</span>
            <p><strong>Semantic Search</strong> – Finds papers based on meaning, not keywords.</p>
          </li>

          <li class="flex items-start gap-4">
            <span class="text-blue-600 text-xl">🎯</span>
            <p><strong>Intelligent Filters</strong> – Narrow results with precision.</p>
          </li>

          <li class="flex items-start gap-4">
            <span class="text-blue-600 text-xl">📄</span>
            <p><strong>Paper Details Page</strong> – View metadata, abstract & similar papers.</p>
          </li>

          <li class="flex items-start gap-4">
            <span class="text-blue-600 text-xl">📊</span>
            <p><strong>Analytics Dashboard</strong> – Visual insights into research trends.</p>
          </li>

          <li class="flex items-start gap-4">
            <span class="text-blue-600 text-xl">🧠</span>
            <p><strong>AI Clustering</strong> – Groups papers by semantic similarity.</p>
          </li>
        </ul>
      </section>

      <!-- Tech Stack -->
      <section class="mb-12">
        <h2 class="text-2xl font-semibold text-gray-900 mb-4">🛠️ Technology Stack</h2>

        <p class="text-gray-700 mb-5">
          The project is built using modern technologies for smooth performance and scalability.
        </p>

        <ul class="grid md:grid-cols-2 gap-5 text-gray-700">
          <li class="p-4 bg-gray-50 rounded-lg border">⚙ <strong>Backend:</strong> FastAPI</li>
          <li class="p-4 bg-gray-50 rounded-lg border">📦 <strong>Vector DB:</strong> Milvus</li>
          <li class="p-4 bg-gray-50 rounded-lg border">🧠 <strong>ML Model:</strong> Sentence Transformers</li>
          <li class="p-4 bg-gray-50 rounded-lg border">🎨 <strong>Frontend:</strong> Nuxt + Vue 3</li>
          <li class="p-4 bg-gray-50 rounded-lg border">📊 <strong>Graphs:</strong> Chart.js</li>
          <li class="p-4 bg-gray-50 rounded-lg border">💾 <strong>Dataset:</strong> Academic abstracts</li>
        </ul>
      </section>

      <!-- Closing -->
      <section>
        <h2 class="text-2xl font-semibold text-gray-900 mb-4">💬 Final Note</h2>
        <p class="text-gray-700 leading-relaxed mb-4">
          Research Explorer is a continuously evolving project designed to make academic
          exploration smarter and easier for everyone. Upcoming additions include PDF ingestion,
          keyword extraction, advanced clustering, and personalized recommendations.
        </p>

        <p class="text-gray-600 text-right font-medium">
          — Created by <span class="font-semibold">Adarsh Patel</span>
        </p>
      </section>

    </div>
  </div>
</template>

<script setup>
// Static content
</script>
