import { ref, watchEffect } from 'vue'

// Loads data with loading and error state; reloads when a filter read by `loader` changes.
export function useData(loader) {
  const data = ref(null)
  const error = ref('')
  const loading = ref(true)
  let latest = 0
  watchEffect(async () => {
    const id = ++latest
    loading.value = true
    error.value = ''
    try {
      const result = await loader()
      if (id === latest) data.value = result
    } catch (e) {
      if (id === latest) error.value = `Could not load data (${e.message}). Is the backend running on port 8101?`
    }
    if (id === latest) loading.value = false
  })
  return { data, error, loading }
}
