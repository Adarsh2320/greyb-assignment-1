<template>
  <div class="min-h-screen flex bg-gray-50">
    <!-- Sidebar -->
    <aside
      class="hidden md:flex flex-col w-72 bg-white/80 backdrop-blur-xl border-r border-gray-200 p-6 shadow-sm"
    >
      <!-- Logo -->
      <div class="flex items-center gap-2 mb-10">
        <div
          class="w-10 h-10 bg-gradient-to-tr from-blue-500 to-indigo-500 rounded-xl flex items-center justify-center text-white font-bold text-xl shadow"
        >
          🔍
        </div>
        <div class="text-2xl font-bold text-gray-800">ResearchHub</div>
      </div>

      <!-- Navigation -->
      <nav class="space-y-2">
        <NuxtLink
          to="/"
          class="flex items-center gap-3 p-3 rounded-xl text-gray-700 hover:bg-blue-50 hover:text-blue-600 transition-all"
        >
          <span class="text-lg">🏠</span> Home
        </NuxtLink>

        <NuxtLink
          to="/analytics"
          class="flex items-center gap-3 p-3 rounded-xl text-gray-700 hover:bg-blue-50 hover:text-blue-600 transition-all"
        >
          <span class="text-lg">📊</span> Analytics
        </NuxtLink>

        <NuxtLink to="/clusters" class="flex items-center gap-3 p-3 rounded-xl text-gray-700 hover:bg-blue-50 hover:text-blue-600 transition-all">
          <span class="text-lg">🧩</span> Clusters
        </NuxtLink>

        <NuxtLink
          to="/about"
          class="flex items-center gap-3 p-3 rounded-xl text-gray-700 hover:bg-blue-50 hover:text-blue-600 transition-all"
        >
          <span class="text-lg">📘</span> About
        </NuxtLink>
      </nav>

      <!-- Footer -->
      <div class="mt-auto pt-6 text-xs text-gray-800">
        © 2025 Research Explorer
      </div>
    </aside>

    <!-- Main Content Area -->
    <div class="flex-1 flex flex-col">
      <!-- Header -->
      <header
        class="bg-white/70 backdrop-blur-md shadow sticky top-0 z-20 border-b border-gray-200"
      >
        <div class="flex items-center justify-between p-4">
          <div class="flex items-center gap-4">
            <button
              @click="$router.back()"
              class="p-2 rounded-lg bg-gray-100 hover:bg-gray-200 transition"
            >
              ←
            </button>

            <h1 class="text-xl font-semibold text-gray-800 tracking-tight">
              Semantic Search Dashboard
            </h1>
          </div>

          <!-- Right side (future icons: profile/settings) -->
          <div class="flex items-center gap-3">
            <div
              class="w-10 h-10 bg-blue-100 text-blue-700 rounded-full flex items-center justify-center font-semibold"
            >
              A
            </div>
          </div>
        </div>
      </header>

      <!-- Page Content -->
      <main class="p-8">
        <slot />
      </main>
    </div>
  </div>
</template>
