import { computed, onMounted, onUnmounted, ref, watch } from 'vue'
import { api } from '../api'
import { usePlan } from './usePlan'

// The latest run's trace: polled while agents work, replayable afterwards.
export function useTrace() {
  const trace = ref(null)
  const clock = ref(null) // replay position in seconds; null = not replaying
  const { busy } = usePlan()
  let poll, frame

  const load = async () => { try { trace.value = await api.trace() } catch { /* backend restarting */ } }
  const stop = () => { cancelAnimationFrame(frame); clock.value = null }

  function replay() {
    stop()
    const speed = Math.max(1, trace.value.total / 12) // about 12 seconds on screen
    const began = performance.now()
    const tick = (now) => {
      clock.value = Math.max(0, ((now - began) / 1000) * speed)
      if (clock.value < trace.value.total) frame = requestAnimationFrame(tick)
      else clock.value = null
    }
    frame = requestAnimationFrame(tick)
  }

  // What to draw right now: the recorded state, or the state at the replay position.
  const spans = computed(() => (trace.value?.spans || []).map((s) => {
    const t = clock.value
    if (t === null) return s
    if (s.start === null || t < s.start) return { ...s, status: 'waiting' }
    return s.end !== null && t < s.end ? { ...s, status: 'running', end: t } : s
  }))

  watch(busy, (on) => {
    clearInterval(poll)
    if (on) { stop(); poll = setInterval(load, 700) } else load()
  }, { immediate: true })
  onMounted(load)
  onUnmounted(() => { clearInterval(poll); stop() })

  return { trace, spans, clock, replay, stop }
}
