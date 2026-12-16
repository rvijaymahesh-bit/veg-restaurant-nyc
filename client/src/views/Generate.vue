<script setup>
import { onUnmounted, ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import AgentFlow from '../components/AgentFlow.vue'
import { useTrace } from '../composables/useTrace'
import { api } from '../api'
import { useFilters } from '../composables/useFilters'
import { usePlan } from '../composables/usePlan'

const idea = ref('Launch a premium vegetarian restaurant in Manhattan.')
const examples = [
  'A 14-seat vegan tasting counter in the East Village under $900k.',
  'A South Indian vegetarian fine-dining room in NoMad with a $140 tasting menu.',
  'A casual vegetarian all-day cafe in Midtown, 40 seats, mains around $18.',
]
const { busy, failure, run } = usePlan()
const { neighborhood } = useFilters()
const router = useRouter()
const { spans } = useTrace()

const seconds = ref(0)
let timer
watch(busy, (on) => {
  clearInterval(timer)
  seconds.value = 0
  if (on) timer = setInterval(() => seconds.value++, 1000)
}, { immediate: true })
onUnmounted(() => clearInterval(timer))

async function start(action) {
  if (await run(action)) {
    neighborhood.value = 'all'
    router.push(action === api.reset ? '/' : '/agents')
  }
}
</script>

<template>
  <p class="hint">Pick an example or write your own</p>
  <div class="pills">
    <button v-for="e in examples" :key="e" :disabled="busy" @click="idea = e">{{ e }}</button>
  </div>
  <div class="card">
    <label for="idea"><b>Describe the restaurant</b></label>
    <textarea id="idea" v-model="idea" rows="3" maxlength="1000" style="width:100%;margin:8px 0;padding:12px;font:inherit;border:1px solid var(--line);border-radius:10px"></textarea>
    <div class="actions" style="margin-top:0">
      <button class="primary" :disabled="busy || idea.trim().length < 10" @click="start(() => api.generate(idea))">Generate plan with Claude</button>
      <button :disabled="busy" @click="start(api.reset)">Restore sample plan</button>
    </div>
    <p class="muted">Runs five agents and usually takes under a minute. Each run is billed to your API key and replaces the current plan.</p>
    <p v-if="failure" class="error">{{ failure }}</p>
  </div>
  <template v-if="busy">
    <p role="status" style="margin-top:20px"><b>The agents are working</b> · {{ seconds }}s</p>
    <div class="card"><AgentFlow :spans="spans" /></div>
  </template>
</template>
