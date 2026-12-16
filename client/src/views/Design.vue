<script setup>
import { computed, ref } from 'vue'
import { api } from '../api'
import { useData } from '../composables/useData'
import photos from '../photos.json'

const { data, error } = useData(api.design)
const index = ref(0)

// The darkest room gets the evening photo; of the rest, a leafy one gets the planted table.
const brightness = (hex) => [1, 3, 5].reduce((n, i) => n + parseInt(hex.slice(i, i + 2), 16), 0)
const leafy = (c) => /garden|green|plant|botan|leaf/i.test(`${c.name} ${c.mood}`)
const concepts = computed(() => {
  const all = data.value?.concepts || []
  const dark = [...all].sort((a, b) => brightness(a.wall) - brightness(b.wall))[0]
  const garden = all.find((c) => c !== dark && leafy(c)) || all.find((c) => c !== dark)
  return all.map((c) => ({ ...c, photo: photos[c === dark ? 'arches' : c === garden ? 'lattice' : 'slats'] }))
})
const c = computed(() => concepts.value[index.value] || concepts.value[0])
const colors = ['wall', 'floor', 'seat', 'accent', 'wood']
</script>

<template>
  <p v-if="error" class="error">{{ error }}</p>
  <template v-else-if="c">
    <p class="hint">Pick a concept to change the room</p>
    <div class="grid" style="margin-bottom:16px">
      <button v-for="(x, i) in concepts" :key="x.id" class="card clickable" :class="{ selected: i === index }" :aria-pressed="i === index" @click="index = i">
        <img :src="x.photo.src" alt="" class="thumb">
        <h3>{{ x.name }}</h3><div class="muted">{{ x.mood }}</div>
        <div class="swatches"><i v-for="k in colors" :key="k" :style="{ background: x[k] }" :title="`${k} ${x[k]}`"></i></div>
      </button>
    </div>
    <div class="card">
      <transition name="fade" mode="out-in">
        <img :key="c.photo.src + c.id" :src="c.photo.src" :alt="`Mood reference for ${c.name}`" class="large">
      </transition>
      <p class="muted">Mood reference, not a rendering of this design. Photo:
        <a :href="c.photo.source" target="_blank" rel="noopener">{{ c.photo.title }}</a> by {{ c.photo.author }},
        <a :href="c.photo.licenseUrl" target="_blank" rel="noopener">{{ c.photo.license }}</a>, resized and cropped.</p>
      <h3>{{ c.name }}</h3>
      <p>{{ c.materials.join(' · ') }}<br><span class="muted">Fit-out estimate {{ c.budget }}</span></p>
    </div>
  </template>
</template>

<style scoped>
.thumb, .large { display:block; width:100%; object-fit:cover; border-radius:14px; }
.thumb { height:140px; margin-bottom:12px; } .large { height:min(480px,60vw); }
</style>
