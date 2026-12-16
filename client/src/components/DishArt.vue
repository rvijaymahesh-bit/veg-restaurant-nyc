<script setup>
defineProps({ icon: String })
</script>

<template>
  <svg viewBox="0 0 100 100" width="104" height="104" role="img" :aria-label="`Illustration of ${icon}`">
    <circle cx="50" cy="50" r="48" fill="#e2f7ea" /><circle cx="50" cy="50" r="36" fill="#fff" stroke="#bfe6cd" />
    <g v-if="icon === 'beet'"><circle cx="50" cy="57" r="18" fill="url(#g-beet)" /><path d="M50 40Q38 22 30 24Q34 40 50 40Q56 20 70 22Q68 38 50 40" fill="url(#g-leaf)" /><path d="M50 75q0 8 6 10" stroke="#8e2a4c" stroke-width="2" fill="none" /></g>
    <g v-else-if="icon === 'peach'"><circle cx="40" cy="54" r="16" fill="url(#g-carrot)" /><circle cx="61" cy="50" r="15" fill="#f7f1e1" stroke="#d9cdb0" /><path d="M46 36q10-14 20-8q-6 12-20 8" fill="url(#g-leaf)" /></g>
    <g v-else-if="icon === 'corn'"><ellipse cx="50" cy="50" rx="13" ry="24" fill="url(#g-lemon)" /><path d="M42 40h16M39 50h22M42 60h16M50 28v44" stroke="#f6d27a" stroke-width="2" /><path d="M37 46q-4 24 13 30q17-6 13-30q-4 22-13 22t-13-22" fill="#6c8f4e" /></g>
    <g v-else-if="icon === 'mushroom'"><path d="M24 52q6-30 30-26q24 4 22 24q-26-10-52 2" fill="url(#g-cap)" /><path d="M42 49q2 18-6 26h28q-8-10-6-28" fill="#e8dcc3" /></g>
    <g v-else-if="icon === 'pasta'"><g v-for="(p, i) in [[36,42],[58,38],[46,58],[66,56],[32,62]]" :key="i"><rect :x="p[0] - 9" :y="p[1] - 7" width="18" height="14" rx="6" fill="#edc868" stroke="#c99a35" /></g><path d="M48 30q8-6 14 0q-8 8-14 0" fill="url(#g-leaf)" /></g>
    <g v-else-if="icon === 'eggplant'"><path d="M62 34q14 10 2 30q-14 20-30 10q-10-10 6-18q10-4 22-22" fill="url(#g-eggplant)" /><path d="M58 36q2-14 14-12q4 10-6 16" fill="#4f7a3f" /></g>
    <g v-else-if="icon === 'cocoa'"><rect x="32" y="40" width="36" height="24" rx="4" fill="#4a2a1c" /><path d="M32 46q18 14 36-4" stroke="#d9a35b" stroke-width="4" fill="none" /><circle cx="40" cy="70" r="3" fill="#4a2a1c" /><circle cx="60" cy="72" r="3" fill="#4a2a1c" /></g>
    <g v-else><path d="M50 28q10 4 9 18q14 8 9 22q-6 12-18 10q-12 2-18-10q-5-14 9-22q-1-14 9-18" fill="url(#g-lemon)" /><path d="M50 28q0-8 7-10" stroke="#6b4430" stroke-width="3" fill="none" /></g>
  </svg>
</template>
