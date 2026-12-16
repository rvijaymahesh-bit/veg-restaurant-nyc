<!-- Stylised city block; the seed gives each neighborhood its own outline. -->
<script setup>
import { computed } from 'vue'
const props = defineProps({ seed: { type: Number, default: 0 } })
const skies = [['#fff0c2', '#ffb52e'], ['#d6f3ff', '#4fc3e8'], ['#ffe1da', '#ff8c78'], ['#e4f9cf', '#9bd94a']]
const sky = computed(() => skies[props.seed % skies.length])
const blocks = computed(() => Array.from({ length: 9 }, (_, i) => ({ x: i * 36 - 4, h: 34 + ((i * 37 + props.seed * 53) % 62) })))
</script>

<template>
  <svg viewBox="0 0 320 120" preserveAspectRatio="xMidYMid slice" aria-hidden="true" style="width:100%;height:110px;border-radius:10px;margin-bottom:10px">
    <rect width="320" height="120" :fill="sky[0]" /><circle :cx="60 + seed * 62" cy="34" r="17" fill="#fff" opacity=".75" />
    <g v-for="(b, i) in blocks" :key="i">
      <rect :x="b.x" :y="112 - b.h" width="31" :height="b.h" :fill="i % 2 ? '#0b9a68' : sky[1]" />
      <rect v-for="w in 6" :key="w" :x="b.x + 6 + ((w - 1) % 2) * 13" :y="118 - b.h + Math.floor((w - 1) / 2) * 13" width="6" height="7" fill="#fff6d8" opacity=".8" />
    </g>
    <rect y="110" width="320" height="10" fill="#0b7a52" />
  </svg>
</template>
