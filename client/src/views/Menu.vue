<script setup>
import { computed, ref, watch } from 'vue'
import { api } from '../api'
import { useData } from '../composables/useData'
import { useFilters } from '../composables/useFilters'
import DishArt from '../components/DishArt.vue'
import DishModal from '../components/DishModal.vue'

const { course } = useFilters()
const { data, error } = useData(() => api.menu({ course: course.value }))
const { data: summary } = useData(api.menuSummary)
const open = ref(null)
const picked = ref([])
const courses = [['all', 'All'], ['starter', 'Starters'], ['main', 'Mains'], ['dessert', 'Desserts']]

const has = (d) => picked.value.some((p) => p.name === d.name)
const toggle = (d) => (picked.value = has(d) ? picked.value.filter((p) => p.name !== d.name) : [...picked.value, d])
const price = computed(() => picked.value.reduce((s, d) => s + d.price, 0))
const costPct = computed(() => (price.value ? (picked.value.reduce((s, d) => s + d.cost, 0) / price.value) * 100 : 0))
watch(open, (d) => (document.body.style.overflow = d ? 'hidden' : ''))
</script>

<template>
  <p v-if="error" class="error">{{ error }}</p>
  <template v-else-if="data">
    <div class="pills">
      <button v-for="[id, label] in courses" :key="id" :class="{ on: course === id }" @click="course = id">{{ label }}</button>
    </div>
    <p class="hint">Add dishes to build a tasting, or click a dish name to see its cost</p>
    <div class="card" style="margin-bottom:16px;display:flex;gap:24px;flex-wrap:wrap;align-items:center">
      <div><b>Your tasting</b><div class="muted">{{ picked.length ? picked.map((d) => d.name).join(', ') : 'No dishes yet' }}</div></div>
      <div style="margin-left:auto" class="kpi"><small>Dishes, à la carte</small><div>${{ price }}</div></div>
      <div class="kpi"><small>Food cost</small><div>{{ price ? costPct.toFixed(1) + '%' : '-' }}</div></div>
      <div class="kpi"><small>House tasting menu</small><div>${{ summary?.tasting_price }}</div></div>
      <button :disabled="!picked.length" @click="picked = []">Clear</button>
    </div>
    <div class="grid">
      <div v-for="d in data" :key="d.id" class="card clickable" :class="{ selected: has(d) }" style="display:flex;gap:14px" @click="open = d">
        <DishArt :icon="d.icon" style="flex:none" />
        <div>
          <h3><button style="display:inline;border:0;border-radius:4px;background:none;padding:0;font:inherit;text-align:left" @click.stop="open = d">{{ d.name }}</button> <span v-if="d.signature" title="Signature dish" style="color:var(--marigold)">&#9733;</span></h3>
          <div style="font-size:14px">{{ d.description }}</div>
          <div class="muted">${{ d.price }} · {{ d.dietary }}</div>
          <button style="margin-top:8px" :class="{ primary: has(d) }" :aria-pressed="has(d)" @click.stop="toggle(d)">{{ has(d) ? '✓ In tasting' : '+ Add to tasting' }}</button>
        </div>
      </div>
    </div>
    <DishModal v-if="open" :dish="open" @close="open = null" />
  </template>
</template>
