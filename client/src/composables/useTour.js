import { ref } from 'vue'

export const STEPS = [
  { path: '/', title: 'Start with the idea', text: 'One line in, five specialists out. Click any specialist card to open its work.' },
  { path: '/market', title: 'Pick a neighborhood', text: 'Click a neighborhood card to see what its rent does to profit.' },
  { path: '/menu', title: 'Build a tasting', text: 'Press "Add to tasting" on a few dishes and watch the food cost. Click a dish for its numbers.' },
  { path: '/design', title: 'Choose the room', text: 'Switch between the three interior concepts.' },
  { path: '/finance', title: 'Test a what-if', text: 'Drag the price and guest sliders. Every chart updates.' },
  { path: '/marketing', title: 'Meet the brand', text: 'Click a poster to enlarge it, then download it.' },
  { path: '/agents', title: 'See the agents work', text: 'Press Replay to watch the last run, then click an agent to read its trace.' },
  { path: '/generate', title: 'Run it live', text: 'Describe a different restaurant and the five agents plan it.' },
]

const step = ref(-1) // -1 = tour closed

export function useTour() {
  return { step, start: () => (step.value = 0), end: () => (step.value = -1) }
}
