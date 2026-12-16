<!-- The pipeline: idea in, three waves of agents, plan out. -->
<script setup>
import { computed } from 'vue'
const props = defineProps({ spans: { type: Array, required: true }, selected: String })
defineEmits(['select'])

const icons = { 'Market Analyst': '\u{1F50E}', 'Executive Chef': '\u{1F373}', 'Financial Analyst': '\u{1F4CA}', 'Interior Designer': '\u{1F6CB}', Marketing: '\u{1F4E3}' }
const waves = computed(() => [1, 2, 3].map((w) => props.spans.filter((s) => s.wave === w)))
const allDone = computed(() => props.spans.length && props.spans.every((s) => s.status === 'done'))
const label = { waiting: 'Waiting', running: 'Thinking', done: 'Done', failed: 'Failed' }
</script>

<template>
  <div class="flow">
    <div class="end on">Your idea</div>
    <template v-for="(wave, i) in waves" :key="i">
      <svg class="link" :class="{ on: wave.some((s) => s.status === 'running') }" viewBox="0 0 40 10" aria-hidden="true"><path d="M0 5H40" /></svg>
      <div class="wave">
        <button v-for="s in wave" :key="s.agent" class="node" :class="[s.status, { picked: selected === s.agent }]" @click="$emit('select', s.agent)">
          <span class="icon" aria-hidden="true">{{ icons[s.agent] }}</span>
          <b>{{ s.agent }}</b>
          <small>{{ label[s.status] }}<span v-if="s.status === 'running'" class="dots"><i></i><i></i><i></i></span></small>
        </button>
      </div>
    </template>
    <svg class="link" viewBox="0 0 40 10" aria-hidden="true"><path d="M0 5H40" /></svg>
    <div class="end" :class="{ on: allDone }">Launch plan</div>
  </div>
</template>

<style scoped>
.flow { display:flex; align-items:center; justify-content:center; gap:4px; }
.wave { display:flex; flex-direction:column; gap:14px; flex:1; max-width:180px; }
.end { border:2px dashed var(--line); border-radius:14px; padding:12px; font-weight:700; font-size:13px; text-align:center; background:#fff; width:84px; }
.end.on { border-style:solid; border-color:var(--leaf); background:var(--leaf-soft); }
.node { display:flex; flex-direction:column; align-items:center; gap:2px; border-radius:18px; border:2px solid var(--line); padding:14px 8px; width:100%; text-align:center; font-size:13px; }
.node .icon { font-size:28px; }
.node small { color:var(--muted); }
.node.picked { box-shadow:0 0 0 4px var(--mango); }
.node.running { border-color:var(--mango); background:#fff8e6; animation:glow 1.2s ease-in-out infinite; }
.node.running .icon { animation:bob .9s ease-in-out infinite; }
.node.done { border-color:var(--leaf); background:var(--leaf-soft); }
.node.failed { border-color:var(--coral); background:#ffe9e5; }
.link { width:40px; flex:none; } .link path { stroke:#b9d8c6; stroke-width:3; stroke-dasharray:4 5; }
.link.on path { stroke:var(--mango); animation:run .6s linear infinite; }
.dots i { display:inline-block; width:4px; height:4px; margin-left:3px; border-radius:50%; background:currentColor; animation:blink 1s infinite; }
.dots i:nth-child(2) { animation-delay:.2s; } .dots i:nth-child(3) { animation-delay:.4s; }
@keyframes run { to { stroke-dashoffset:-18; } }
@keyframes glow { 50% { box-shadow:0 0 0 8px #ffb52e33; } }
@keyframes bob { 50% { transform:translateY(-4px) rotate(-6deg); } }
@keyframes blink { 50% { opacity:.2; } }
@media (max-width:760px) { .flow { flex-direction:column; } .link { transform:rotate(90deg); } .wave { width:100%; max-width:none; } }
</style>
