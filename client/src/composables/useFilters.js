import { ref } from 'vue'

// Module-level refs, so every view shares the same filter state.
const neighborhood = ref('all') // 'all' = the top pick
const scenario = ref('base')
const year = ref('all')
const course = ref('all')

export function useFilters() {
  return { neighborhood, scenario, year, course }
}
