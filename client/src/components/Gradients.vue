<!-- Shared fills for the produce drawings; rendered once. -->
<script setup>
const fills = {
  beet: ['#f0669a', '#96174b'], carrot: ['#ffb45c', '#ee6f14'], cap: ['#d9a06c', '#8c5a34'],
  eggplant: ['#9b62c4', '#4a2168'], lemon: ['#ffe566', '#f5b400'], tomato: ['#ff8a6b', '#d92f23'], leaf: ['#a8e05f', '#1f9d63'],
}
</script>

<template>
  <svg width="0" height="0" style="position:absolute" aria-hidden="true">
    <radialGradient v-for="(c, key) in fills" :id="`g-${key}`" :key="key" cx="35%" cy="30%" r="80%">
      <stop offset="0" :stop-color="c[0]" /><stop offset="1" :stop-color="c[1]" />
    </radialGradient>
  </svg>
</template>
