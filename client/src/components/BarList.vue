<script setup>
import { computed } from 'vue'
const props = defineProps({ items: Array, format: { type: Function, default: (v) => v } })
const max = computed(() => Math.max(...props.items.map((i) => i.value)))
</script>

<template>
  <div v-for="i in items" :key="i.label" :title="`${i.label}: ${format(i.value)}`" style="margin-bottom:10px;font-size:13px">
    <div style="display:flex;justify-content:space-between"><span>{{ i.label }}</span><span>{{ format(i.value) }}</span></div>
    <div :style="{ width: (i.value / max) * 100 + '%', height: '8px', background: 'var(--series-1)', borderRadius: '0 4px 4px 0' }"></div>
  </div>
</template>
