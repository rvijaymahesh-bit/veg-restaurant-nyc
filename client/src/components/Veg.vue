<!-- One original produce drawing, centred on 0,0 in roughly 100x100 units. Use inside an <svg>. -->
<script setup>
defineProps({ type: String })
</script>

<template>
  <g v-if="type === 'beet'">
    <path d="M0-12C-10-30-30-46-42-34C-32-18-16-12 0-12C4-36 18-50 34-44C30-24 16-12 0-12" fill="#2fa866" />
    <path d="M0-12L-26-32M0-12L22-36" stroke="#8e2a4c" stroke-width="2.5" fill="none" />
    <circle cy="14" r="28" fill="url(#g-beet)" /><path d="M-16 6q4-12 16-14" stroke="#fff" stroke-opacity=".35" stroke-width="4" fill="none" stroke-linecap="round" />
    <path d="M0 40q0 10 10 14" stroke="#a3315a" stroke-width="4" fill="none" stroke-linecap="round" />
  </g>
  <g v-else-if="type === 'carrot'" transform="rotate(35)">
    <path d="M-14-16Q0-24 14-16L2 46Q0 50-2 46Z" fill="url(#g-carrot)" /><path d="M-8 0h9M0 14h7M-5 26h6" stroke="#c96a14" stroke-width="2.5" stroke-linecap="round" />
    <path d="M0-18q-20-12-18-30M0-18q0-22 2-34M0-18q18-10 20-28" stroke="#2fa866" stroke-width="6" fill="none" stroke-linecap="round" />
  </g>
  <g v-else-if="type === 'mushroom'">
    <path d="M-40 2C-38-38 38-40 42 0Q0-14-40 2Z" fill="url(#g-cap)" /><path d="M-12-6Q-8 24-20 38Q0 46 22 38Q10 22 12-6Z" fill="#f1e4cb" />
    <circle cx="-14" cy="-18" r="4" fill="#fff" opacity=".4" /><circle cx="10" cy="-22" r="6" fill="#fff" opacity=".3" />
  </g>
  <g v-else-if="type === 'eggplant'" transform="rotate(-20)">
    <path d="M6-28C30-16 38 20 14 38C-10 54-36 34-28 16C-22 2-6 6-4-10C-3-20 0-26 6-28Z" fill="url(#g-eggplant)" />
    <path d="M-16 24q-2 10 10 14" stroke="#fff" stroke-opacity=".3" stroke-width="5" fill="none" stroke-linecap="round" />
    <path d="M-10-24Q0-40 20-32Q22-18 12-14Q10-26-10-24M8-32q2-10 12-14" fill="#2fa866" stroke="#2fa866" stroke-width="4" stroke-linecap="round" />
  </g>
  <g v-else-if="type === 'lemon'">
    <circle r="32" fill="url(#g-lemon)" /><circle r="26" fill="#fbe9a6" />
    <path d="M0-24V24M-24 0H24M-17-17L17 17M17-17L-17 17" stroke="#f4c93b" stroke-width="3" /><circle r="5" fill="#f4c93b" />
  </g>
  <g v-else-if="type === 'tomato'">
    <circle cy="6" r="30" fill="url(#g-tomato)" /><path d="M0-22l6 12 16-4-10 12-12-6-12 6-10-12 16 4Z" fill="#2fa866" />
    <path d="M-18 0q2-10 12-14" stroke="#fff" stroke-opacity=".4" stroke-width="4" fill="none" stroke-linecap="round" />
  </g>
  <g v-else>
    <path d="M0 44Q-36 0 0-44Q36 0 0 44Z" fill="url(#g-leaf)" /><path d="M0 44V-30M0 8l-14-14M0 -6l12-12" stroke="#3f7a4c" stroke-width="3" fill="none" stroke-linecap="round" />
  </g>
</template>
