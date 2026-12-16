<script setup>
import { computed, ref } from 'vue'
import { compact } from '../format'

const props = defineProps({
  labels: { type: Array, required: true },
  series: { type: Array, required: true }, // [{ name, color, values }]
})
const W = 720, H = 260, L = 64, R = 30, T = 12, B = 26
const hover = ref(null)

const scale = computed(() => {
  const all = props.series.flatMap((s) => s.values)
  const lo = Math.min(0, ...all), hi = Math.max(0, ...all)
  const raw = (hi - lo) / 4 || 1
  const mag = 10 ** Math.floor(Math.log10(raw))
  const step = [1, 2, 2.5, 5, 10].find((m) => m * mag >= raw) * mag
  const min = Math.floor(lo / step) * step, max = Math.ceil(hi / step) * step
  const ticks = []
  for (let t = min; t <= max + step / 2; t += step) ticks.push(t)
  return { min, max, ticks }
})
const x = (i) => L + (i * (W - L - R)) / Math.max(1, props.labels.length - 1)
const y = (v) => T + ((scale.value.max - v) * (H - T - B)) / (scale.value.max - scale.value.min || 1)
const points = (values) => values.map((v, i) => `${x(i)},${y(v)}`).join(' ')
const every = computed(() => Math.ceil(props.labels.length / 8))

function move(e) {
  const box = e.currentTarget.getBoundingClientRect()
  const px = ((e.clientX - box.left) / box.width) * W
  const i = Math.round(((px - L) / (W - L - R)) * (props.labels.length - 1))
  hover.value = Math.max(0, Math.min(props.labels.length - 1, i))
}
</script>

<template>
  <div>
    <div v-if="series.length > 1" class="muted">
      <span v-for="s in series" :key="s.name" style="margin-right:14px">
        <span :style="{ color: s.color }">&#9632;</span> {{ s.name }}
      </span>
    </div>
    <svg :viewBox="`0 0 ${W} ${H}`" @mousemove="move" @mouseleave="hover = null">
      <g font-size="11" fill="#64748b">
        <template v-for="t in scale.ticks" :key="t">
          <line :x1="L" :x2="W - R" :y1="y(t)" :y2="y(t)" :stroke="t === 0 ? '#94a3b8' : '#e2e8f0'" />
          <text :x="L - 6" :y="y(t) + 4" text-anchor="end">{{ compact(t) }}</text>
        </template>
        <template v-for="(l, i) in labels" :key="l">
          <text v-if="i % every === 0" :x="x(i)" :y="H - 8" text-anchor="middle">{{ l }}</text>
        </template>
      </g>
      <polyline v-for="s in series" :key="s.name" :points="points(s.values)" fill="none" :stroke="s.color" stroke-width="2" />
      <template v-if="hover !== null && hover < labels.length">
        <line :x1="x(hover)" :x2="x(hover)" :y1="T" :y2="H - B" stroke="#94a3b8" />
        <circle v-for="s in series" :key="s.name" :cx="x(hover)" :cy="y(s.values[hover])" r="4" :fill="s.color" stroke="#fff" stroke-width="2" />
      </template>
    </svg>
    <div class="muted" style="min-height:20px">
      <template v-if="hover !== null && hover < labels.length">
        {{ labels[hover] }}: <span v-for="s in series" :key="s.name">{{ s.name }} {{ compact(s.values[hover]) }}&nbsp;&nbsp;</span>
      </template>
    </div>
  </div>
</template>
