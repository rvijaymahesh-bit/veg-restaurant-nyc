<script setup>
import { computed, ref } from 'vue'
import AgentFlow from '../components/AgentFlow.vue'
import { useTrace } from '../composables/useTrace'

const { trace, spans, clock, replay, stop } = useTrace()
const picked = ref('Market Analyst')
const span = computed(() => spans.value.find((s) => s.agent === picked.value))
const scale = computed(() => Math.max(trace.value?.total || 1, 1))
const tokens = computed(() => spans.value.reduce((n, s) => n + (s.status === 'done' ? s.input_tokens + s.output_tokens : 0), 0))
const width = (s) => (s.start === null || s.status === 'waiting' ? 0 : (((s.end ?? clock.value ?? scale.value) - s.start) / scale.value) * 100)
const duration = (s) => (s.end !== null && s.start !== null && s.status !== 'waiting' ? `${(s.end - s.start).toFixed(1)}s` : '')
</script>

<template>
  <template v-if="trace">
    <p v-if="trace.status === 'none'" class="hint">No run recorded yet. Generate a plan to see the agents work.</p>
    <p v-else class="hint">Press Replay, then click any agent to see what it received and returned</p>
    <div class="card">
      <div class="bar">
        <span v-if="trace.status !== 'none'">Run for <b>{{ trace.idea }}</b></span><span v-else>How the five agents are connected</span>
        <span class="grow"></span>
        <button v-if="clock !== null" @click="stop">Stop replay ({{ clock.toFixed(0) }}s)</button>
        <button v-else-if="trace.status === 'done' || trace.status === 'failed'" class="primary" @click="replay">&#9654; Replay</button>
        <router-link class="btn" to="/generate">Run a new one</router-link>
      </div>
      <AgentFlow :spans="spans" :selected="picked" @select="picked = $event" />
    </div>

    <template v-if="trace.status !== 'none'">
      <h2>Trace</h2>
      <div class="card">
        <p class="muted">{{ trace.total.toFixed(1) }}s from start to finish · {{ tokens.toLocaleString() }} tokens</p>
        <button v-for="s in spans" :key="s.agent" class="row" :class="{ on: picked === s.agent }" @click="picked = s.agent">
          <span class="name">{{ s.agent }}</span>
          <span class="track"><i :class="s.status" :style="{ marginLeft: ((s.start || 0) / scale) * 100 + '%', width: width(s) + '%' }"></i></span>
          <span class="time">{{ duration(s) }}</span>
        </button>
      </div>

      <h2>{{ span.agent }}</h2>
      <p class="muted">{{ span.status === 'done' ? `${span.model} · ${span.input_tokens.toLocaleString()} tokens in, ${span.output_tokens.toLocaleString()} out · wave ${span.wave}` : `Status: ${span.status}` }}</p>
      <div class="grid">
        <div class="card"><h3>Received</h3><pre>{{ span.status === 'waiting' ? 'Not started yet' : span.input }}</pre></div>
        <div class="card"><h3>Returned</h3><pre>{{ span.status === 'done' ? JSON.stringify(span.output, null, 2) : 'No answer yet' }}</pre></div>
      </div>
    </template>
  </template>
  <p v-else class="muted">Loading...</p>
</template>

<style scoped>
.bar { display:flex; gap:10px; flex-wrap:wrap; align-items:center; margin-bottom:18px; } .grow { flex:1; }
.row { display:grid; grid-template-columns:140px 1fr 52px; gap:12px; align-items:center; width:100%; border:0; border-radius:10px; padding:8px; text-align:left; background:transparent; }
.row.on { background:var(--leaf-soft); }
.track { height:16px; background:#eef6f0; border-radius:8px; overflow:hidden; }
.track i { display:block; height:100%; border-radius:8px; background:linear-gradient(90deg,#2ec4b6,#0b7a52); }
.track i.running { background:repeating-linear-gradient(45deg,#ffb52e 0 8px,#ffcb6b 8px 16px); }
.track i.failed { background:var(--coral); }
.time { font-variant-numeric:tabular-nums; font-size:13px; text-align:right; }
pre { margin:0; max-height:320px; overflow:auto; white-space:pre-wrap; word-break:break-word; font-size:12px; line-height:1.6; background:#0f2a20; color:#d9f7e6; border-radius:12px; padding:14px; }
</style>
