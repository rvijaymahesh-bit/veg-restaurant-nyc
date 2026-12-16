<script setup>
import { onMounted, onUnmounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import Banner from './components/Banner.vue'
import FilterBar from './components/FilterBar.vue'
import Gradients from './components/Gradients.vue'
import Tour from './components/Tour.vue'
import { usePlan } from './composables/usePlan'
import { useTour } from './composables/useTour'

const route = useRoute()
const router = useRouter()
const links = router.options.routes
const { name, refresh } = usePlan()
const { start } = useTour()
refresh().catch(() => {})

// Left and right arrow keys move between pages, handy when presenting.
function onKey(e) {
  const move = { ArrowRight: 1, ArrowLeft: -1 }[e.key]
  if (!move || e.altKey || e.metaKey || /INPUT|SELECT|TEXTAREA/.test(e.target.tagName) || document.querySelector('.overlay')) return
  const next = links[links.findIndex((l) => l.path === route.path) + move]
  if (next) router.push(next.path)
}
onMounted(() => window.addEventListener('keydown', onKey))
onUnmounted(() => window.removeEventListener('keydown', onKey))
</script>

<template>
  <Gradients />
  <header>
    <router-link to="/" class="brand">{{ name }}</router-link>
    <nav>
      <router-link v-for="(l, i) in links" :key="l.path" :to="l.path"><small>{{ i + 1 }}</small>{{ l.meta.title }}</router-link>
    </nav>
    <button class="primary" @click="start">&#9654; Guided demo</button>
  </header>
  <main>
    <template v-if="route.path !== '/'">
      <Banner :title="route.meta.title" :lead="route.meta.lead" :items="route.meta.art" />
    </template>
    <FilterBar v-if="route.meta.filters" :show="route.meta.filters" />
    <router-view v-slot="{ Component }">
      <transition name="fade" appear><component :is="Component" :key="route.path" /></transition>
    </router-view>
    <p class="muted" style="margin-top:32px">Planning estimates (sample or AI-generated) and concept art, not researched market data or quotes. Tip: use the &larr; &rarr; keys to move between pages.</p>
  </main>
  <Tour />
</template>
