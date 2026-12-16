<script setup>
import { api } from '../api'
import { useData } from '../composables/useData'
import { useFilters } from '../composables/useFilters'

defineProps({ show: { type: Array, required: true } })
const { neighborhood, scenario, year, course } = useFilters()
const { data: market } = useData(api.market)
</script>

<template>
  <div class="filters">
    <label v-if="show.includes('neighborhood')">Neighborhood
      <select v-model="neighborhood">
        <option v-for="(n, i) in market?.neighborhoods" :key="n.id" :value="i === 0 ? 'all' : n.id">{{ n.name }}</option>
      </select>
    </label>
    <label v-if="show.includes('scenario')">Scenario
      <select v-model="scenario">
        <option value="low">Low</option><option value="base">Base</option><option value="high">High</option>
      </select>
    </label>
    <label v-if="show.includes('year')">Period
      <select v-model="year">
        <option value="all">2028-2030</option><option :value="2028">2028</option>
        <option :value="2029">2029</option><option :value="2030">2030</option>
      </select>
    </label>
    <label v-if="show.includes('course')">Course
      <select v-model="course">
        <option value="all">All courses</option><option value="starter">Starters</option>
        <option value="main">Mains</option><option value="dessert">Desserts</option>
      </select>
    </label>
  </div>
</template>
