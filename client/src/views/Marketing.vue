<script setup>
import { computed, ref } from 'vue'
import photos from '../posterPhotos.json'
import { api } from '../api'
import { useData } from '../composables/useData'
import BrandMark from '../components/BrandMark.vue'
import PosterArt from '../components/PosterArt.vue'
import { downloadSvg, money } from '../format'
import { usePlan } from '../composables/usePlan'

const { data, error } = useData(api.marketing)
const { name } = usePlan()
const zoom = ref(null)
const big = ref(null)
// Each poster gets the photo for its theme; a repeated theme takes a spare one.
const posters = computed(() => {
  const free = Object.keys(photos)
  return (data.value?.posters || []).map((p) => {
    const key = free.includes(p.art) ? p.art : free[free.length - 1] || p.art
    if (free.includes(key)) free.splice(free.indexOf(key), 1)
    return { ...p, photo: photos[key] }
  })
})
</script>

<template>
  <p v-if="error" class="error">{{ error }}</p>
  <template v-else-if="data">
    <div class="grid">
      <div class="card"><BrandMark :name="name" :tagline="data.tagline" /><button @click="downloadSvg($event.target.parentElement, 'logo')">Download SVG</button></div>
      <div class="card">
        <h3>Voice</h3><p>{{ data.voice }}</p>
        <h3>Palette</h3>
        <div class="swatches"><i v-for="c in data.palette" :key="c.name" :style="{ background: c.hex }" :title="`${c.name} ${c.hex}`"></i></div>
        <h3>Name options</h3><p>{{ data.names.join(' · ') }}</p>
        <p class="muted">Trademark and domain availability have not been checked.</p>
      </div>
    </div>
    <h2>Promotional posters</h2>
    <p class="hint">Click a poster to enlarge it</p>
    <div class="grid">
      <button v-for="p in posters" :key="p.headline" class="card clickable" :aria-label="`Enlarge poster: ${p.headline}`" @click="zoom = p"><PosterArt :p="p" :name="name" :photo="p.photo" /></button>
    </div>
    <div v-if="zoom" class="overlay" @click.self="zoom = null">
      <div class="card" role="dialog" aria-modal="true">
        <div ref="big"><PosterArt :p="zoom" :name="name" :photo="zoom.photo" style="max-height:70vh;margin:0 auto" /></div>
        <p class="muted">Photo: <a :href="zoom.photo.source" target="_blank" rel="noopener">{{ zoom.photo.title }}</a> by {{ zoom.photo.author }}, <a :href="zoom.photo.licenseUrl" target="_blank" rel="noopener">{{ zoom.photo.license }}</a>, cropped.</p>
        <div class="actions"><button class="primary" @click="downloadSvg(big, zoom.art)">Download SVG</button><button @click="zoom = null">Close</button></div>
      </div>
    </div>
    <h2>Launch campaign</h2>
    <div class="scroll"><table>
      <thead><tr><th>Phase</th><th>Timing</th><th>Activity</th><th>Budget</th></tr></thead>
      <tbody><tr v-for="c in data.campaigns" :key="c.phase"><td>{{ c.phase }}</td><td>{{ c.timing }}</td><td>{{ c.activity }}</td><td>{{ money(c.budget) }}</td></tr></tbody>
    </table></div>
  </template>
</template>
