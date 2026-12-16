<script setup>
import { watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { STEPS, useTour } from '../composables/useTour'

const { step, end } = useTour()
const router = useRouter()
const route = useRoute()
watch(step, (i) => { if (i >= 0) router.push(STEPS[i].path) })
// Keep the coach card in step when the viewer clicks around on their own.
watch(() => route.path, (path) => {
  const i = STEPS.findIndex((s) => s.path === path)
  if (step.value >= 0 && i >= 0) step.value = i
})
</script>

<template>
  <aside v-if="step >= 0" class="coach" aria-live="polite">
    <div class="dots"><i v-for="(s, i) in STEPS" :key="s.path" :class="{ on: i <= step }"></i></div>
    <b>{{ step + 1 }}. {{ STEPS[step].title }}</b>
    <p>{{ STEPS[step].text }}</p>
    <div class="row">
      <button @click="end">End tour</button>
      <span></span>
      <button :disabled="step === 0" @click="step--">Back</button>
      <button class="primary" @click="step === STEPS.length - 1 ? end() : step++">{{ step === STEPS.length - 1 ? 'Finish' : 'Next' }}</button>
    </div>
  </aside>
</template>

<style scoped>
.coach { position:fixed; right:16px; bottom:16px; width:min(360px,calc(100% - 32px)); background:#fff; color:var(--ink); border:2px solid var(--leaf); border-radius:16px; padding:16px; z-index:15; box-shadow:0 20px 40px -12px #0008; }
.coach b { font-family:var(--display); font-size:17px; } .coach p { margin:4px 0 12px; font-size:14px; color:var(--muted); }
.row { display:flex; gap:8px; } .row span { flex:1; }
.dots { display:flex; gap:4px; margin-bottom:10px; } .dots i { height:4px; flex:1; border-radius:2px; background:var(--line); } .dots i.on { background:var(--leaf); }
</style>
