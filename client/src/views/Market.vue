<script setup>
import { useRouter } from 'vue-router'
import { api } from '../api'
import { useData } from '../composables/useData'
import { useFilters } from '../composables/useFilters'
import BarList from '../components/BarList.vue'
import Skyline from '../components/Skyline.vue'

const { data, error } = useData(api.market)
const { neighborhood } = useFilters()
const router = useRouter()

function choose(n, i) {
  neighborhood.value = i === 0 ? 'all' : n.id
  router.push('/finance')
}
const meter = (v) => '●'.repeat(v) + '○'.repeat(5 - v)
</script>

<template>
  <p v-if="error" class="error">{{ error }}</p>
  <template v-else-if="data">
    <p class="hint">Click a neighborhood to test its rent in Profitability</p>
    <div class="grid">
      <button v-for="(n, i) in data.neighborhoods" :key="n.id" class="card clickable" :class="{ selected: neighborhood === (i === 0 ? 'all' : n.id) }" @click="choose(n, i)">
        <Skyline :seed="i" />
        <h3>{{ n.name }}</h3>
        <div style="font-family:var(--display);font-size:26px">${{ n.rent_sqft_year }} <span class="muted">per sq ft a year</span></div>
        <div>Foot traffic <span style="color:var(--leaf)" :aria-label="n.foot_traffic + ' of 5'">{{ meter(n.foot_traffic) }}</span></div>
        <div>Concept fit <span style="color:var(--leaf)" :aria-label="n.fit + ' of 5'">{{ meter(n.fit) }}</span></div>
        <p class="muted">{{ n.diners }}<br><span style="color:var(--beet)">Risk: {{ n.risk }}</span></p>
      </button>
    </div>
    <h2>Competitor types</h2>
    <div class="scroll"><table>
      <thead><tr><th>Type</th><th>Price per guest</th><th>Gap we can fill</th></tr></thead>
      <tbody><tr v-for="c in data.competitors" :key="c.type"><td>{{ c.type }}</td><td>{{ c.price }}</td><td>{{ c.gap }}</td></tr></tbody>
    </table></div>
    <h2>Who comes to dinner</h2>
    <div class="grid">
      <div class="card"><BarList :items="data.segments.map((s) => ({ label: s.name, value: s.share }))" :format="(v) => v + '%'" /></div>
      <div class="card"><p v-for="s in data.segments" :key="s.name"><b>{{ s.name }}</b><br><span class="muted">{{ s.need }}</span></p></div>
    </div>
  </template>
</template>
