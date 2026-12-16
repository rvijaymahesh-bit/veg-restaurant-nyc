import { ref } from 'vue'
import { api } from '../api'

// Shared across views: the restaurant name, and a generation that survives page changes.
const name = ref('')
const busy = ref(false)
const failure = ref('')

const refresh = async () => { name.value = (await api.brief()).name }

async function run(action) {
  busy.value = true
  failure.value = ''
  try {
    name.value = (await action()).name
    return true
  } catch (e) {
    failure.value = e.response?.data?.detail?.toString() || e.message
    return false
  } finally {
    busy.value = false
  }
}

export function usePlan() {
  return { name, busy, failure, refresh, run }
}
