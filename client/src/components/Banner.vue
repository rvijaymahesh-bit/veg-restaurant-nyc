<!-- Page header art: a row of produce, chosen per page. -->
<script setup>
import { computed } from 'vue'
import Veg from './Veg.vue'
const props = defineProps({ items: { type: Array, required: true }, title: String, lead: String })
const row = computed(() => Array.from({ length: 5 }, (_, i) => props.items[i % props.items.length]))
</script>

<template>
  <div class="banner">
    <div><h1>{{ title }}</h1><p>{{ lead }}</p></div>
    <svg viewBox="0 0 420 120" preserveAspectRatio="xMaxYMid meet" aria-hidden="true">
      <circle cx="340" cy="60" r="58" fill="#fff" opacity=".65" />
      <g v-for="(v, i) in row" :key="i" :transform="`translate(${50 + i * 80} ${i % 2 ? 74 : 50}) rotate(${i % 2 ? 12 : -10}) scale(${i % 2 ? 0.72 : 0.9})`"><g class="float" :style="{ animationDelay: `${-i * 0.7}s` }"><Veg :type="v" /></g></g>
    </svg>
  </div>
</template>

<style scoped>
.banner { display:grid; grid-template-columns:1fr minmax(0,420px); gap:16px; align-items:center; background:linear-gradient(120deg,#d5f7e1,#f3fbd0 50%,#ffe3c4); color:var(--ink); border:1px solid #fff; box-shadow:var(--shadow); border-radius:26px; padding:20px 30px; margin-bottom:20px; }
h1 { margin:0; } p { margin:4px 0 0; color:#2f4a3f; }
@media (max-width:700px) { .banner { grid-template-columns:1fr; } svg { display:none; } }
</style>
