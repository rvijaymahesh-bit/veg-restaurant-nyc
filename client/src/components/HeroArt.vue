<!-- Overhead view of a set table. -->
<script setup>
import Veg from './Veg.vue'
const plates = [
  { x: 190, y: 128, r: 92, food: [['beet', -24, 4, 0.8], ['leaf', 30, -18, 0.6], ['lemon', 24, 34, 0.55]] },
  { x: 346, y: 236, r: 76, food: [['mushroom', -6, -10, 0.85], ['leaf', 28, 26, 0.5], ['tomato', -24, 28, 0.5]] },
  { x: 366, y: 70, r: 56, food: [['eggplant', 0, 2, 0.75]] },
]
const loose = [['carrot', 62, 246, 1], ['tomato', 144, 278, 0.7], ['leaf', 50, 60, 0.9], ['lemon', 448, 154, 0.75], ['leaf', 262, 34, 0.6]]
</script>

<template>
  <svg viewBox="0 0 480 334" aria-hidden="true">
    <circle cx="250" cy="165" r="156" fill="#fff" opacity=".55" /><circle cx="250" cy="165" r="120" fill="none" stroke="#0b7a52" stroke-opacity=".25" stroke-dasharray="2 9" stroke-width="3" stroke-linecap="round" />
    <g v-for="(p, i) in plates" :key="i" :transform="`translate(${p.x} ${p.y})`">
      <circle cy="12" :r="p.r" fill="#0f2a20" opacity=".12" /><circle :r="p.r" fill="#fff" /><circle :r="p.r * 0.72" fill="#fbfff9" stroke="#bfe6cd" stroke-width="3" />
      <g v-for="(f, j) in p.food" :key="j" :transform="`translate(${f[1]} ${f[2]}) scale(${f[3]})`"><Veg :type="f[0]" /></g>
    </g>
    <g v-for="(v, i) in loose" :key="'v' + i" :transform="`translate(${v[1]} ${v[2]}) scale(${v[3]})`"><g class="float" :style="{ animationDelay: `${-i}s` }"><Veg :type="v[0]" /></g></g>
  </svg>
</template>
