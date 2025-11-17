<template>
<div class="min-h-screen flex">
<aside class="w-72 bg-white border-r p-4 hidden md:block">
<div class="font-bold text-xl mb-6">Search Platform</div>
<nav class="space-y-2">
<NuxtLink to="/" class="block p-2 rounded hover:bg-gray-100">Search</NuxtLink>
<NuxtLink to="/about" class="block p-2 rounded hover:bg-gray-100">About</NuxtLink>
</nav>
</aside>


<div class="flex-1">
<header class="bg-white border-b p-4 flex items-center justify-between">
<div class="flex items-center gap-4">
<button @click="$router.back()" class="p-2 rounded hover:bg-gray-100">←</button>
<h1 class="text-lg font-semibold">Semantic Search Dashboard</h1>
</div>
</header>


<main class="p-6">
<slot />
</main>
</div>
</div>
</template>