<script setup>
defineProps({ name: { type: String, default: 'Marigold & Root' }, tagline: String })
</script>

<template>
  <svg viewBox="0 0 360 260" role="img" :aria-label="`${name} logo`">
    <rect width="360" height="260" fill="#f6f0e3" />
    <g transform="translate(180 88)">
      <ellipse v-for="a in 12" :key="a" cy="-32" rx="10" ry="24" fill="#e0a12b" :transform="`rotate(${a * 30})`" />
      <circle r="20" fill="#4a2f28" />
      <path d="M0 52v26M0 60q-6 12-22 16M0 66q8 10 22 12" stroke="#2f5d50" stroke-width="3" fill="none" stroke-linecap="round" />
    </g>
    <text x="180" y="204" text-anchor="middle" font-family="Georgia, serif" font-size="30" fill="#4a2f28">{{ name }}</text>
    <text x="180" y="232" text-anchor="middle" font-family="Georgia, serif" font-size="13" font-style="italic" fill="#2f5d50">{{ tagline }}</text>
  </svg>
</template>
