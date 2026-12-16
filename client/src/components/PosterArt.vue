<!-- A photo poster. The text sits on a solid wash of the poster color, so it stays readable. -->
<script setup>
defineProps({ p: { type: Object, required: true }, name: { type: String, default: '' }, photo: { type: Object, required: true } })
const id = `wash-${Math.random().toString(36).slice(2, 9)}`
</script>

<template>
  <svg viewBox="0 0 300 420" role="img" :aria-label="p.headline">
    <linearGradient :id="id" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0.38" :stop-color="p.bg" stop-opacity="0" />
      <stop offset="0.68" :stop-color="p.bg" stop-opacity="1" />
    </linearGradient>
    <rect width="300" height="420" :fill="p.bg" />
    <image :href="photo.src" width="300" height="310" preserveAspectRatio="xMidYMid slice" />
    <rect width="300" height="420" :fill="`url(#${id})`" />
    <rect x="12" y="12" width="276" height="396" fill="none" stroke="#fff" opacity=".65" />
    <g :fill="p.fg" text-anchor="middle" font-family="Georgia, serif">
      <text x="150" y="316" :font-size="p.headline.length > 16 ? 22 : 28">{{ p.headline }}</text>
      <text x="150" y="342" font-size="12" font-style="italic">{{ p.sub }}</text>
      <text x="150" y="382" font-size="13" letter-spacing="3">{{ name.toUpperCase() }}</text>
      <text x="150" y="401" font-size="6.5" font-family="Arial, sans-serif">Photo: {{ photo.author }}, {{ photo.license }}</text>
    </g>
  </svg>
</template>
