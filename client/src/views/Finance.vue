<script setup>
import { computed, ref } from 'vue'
import { api } from '../api'
import { useData } from '../composables/useData'
import { useFilters } from '../composables/useFilters'
import BarList from '../components/BarList.vue'
import LineChart from '../components/LineChart.vue'
import { compact, money } from '../format'

const { neighborhood, scenario, year } = useFilters()
const priceChange = ref(0)
const guestChange = ref(0)
const reset = () => { priceChange.value = 0; guestChange.value = 0 }
const signed = (v) => `${v > 0 ? '+' : ''}${v}%`
const { data, error, loading } = useData(() =>
  api.finance({ neighborhood: neighborhood.value, scenario: scenario.value, year: year.value,
    price_change: priceChange.value, guest_change: guestChange.value }))

const labels = computed(() => data.value.months.map((m) => m.month))
const trend = computed(() => [
  { name: 'Revenue', color: '#2a78d6', values: data.value.months.map((m) => m.revenue) },
  { name: 'Costs', color: '#eb6834', values: data.value.months.map((m) => m.costs) },
])
const cash = computed(() => [{ name: 'Cumulative cash', color: '#2a78d6', values: data.value.months.map((m) => m.cumulative) }])
const breakdown = computed(() => Object.entries(data.value.cost_breakdown).map(([label, value]) => ({ label, value })))
</script>

<template>
  <p v-if="error" class="error">{{ error }}</p>
  <div v-else-if="data" :style="{ opacity: loading ? 0.8 : 1 }">
    <p class="hint">Drag a slider to test a what-if</p>
    <div class="card" style="margin-bottom:16px;display:flex;gap:28px;flex-wrap:wrap;align-items:end">
      <label style="flex:1;min-width:220px">Menu and drink prices <b>{{ signed(priceChange) }}</b>
        <input id="price" v-model.number="priceChange" type="range" min="-30" max="30" step="5" style="width:100%;accent-color:var(--leaf)">
      </label>
      <label style="flex:1;min-width:220px">Guests per night <b>{{ signed(guestChange) }}</b>
        <input id="guests" v-model.number="guestChange" type="range" min="-40" max="40" step="5" style="width:100%;accent-color:var(--leaf)">
      </label>
      <button :disabled="!priceChange && !guestChange" @click="reset">Reset</button>
    </div>
    <div class="kpis">
      <div class="card kpi"><small>Revenue</small><div>{{ compact(data.summary.revenue) }}</div></div>
      <div class="card kpi" :class="data.summary.profit > 0 ? 'good' : 'bad'"><small>Operating profit</small><div>{{ compact(data.summary.profit) }}</div><small>{{ data.summary.margin_pct.toFixed(1) }}% margin</small></div>
      <div class="card kpi"><small>Food cost</small><div>{{ data.summary.food_cost_pct.toFixed(1) }}%</div></div>
      <div class="card kpi"><small>Covers per night</small><div>{{ Math.round(data.summary.planned_covers) }}</div><small>break-even {{ data.summary.breakeven_covers ? Math.ceil(data.summary.breakeven_covers) : 'never' }}</small></div>
      <div class="card kpi"><small>Cash needed at lowest point</small><div>{{ compact(data.summary.peak_cash_need) }}</div></div>
      <div class="card kpi"><small>Investment paid back</small><div>{{ data.summary.payback_month || 'Not by 2030' }}</div></div>
    </div>
    <h2>Monthly revenue and costs</h2>
    <div class="card"><LineChart :labels="labels" :series="trend" /></div>
    <h2>Cumulative cash after {{ compact(data.summary.startup_capital) }} investment</h2>
    <div class="card"><LineChart :labels="labels" :series="cash" /></div>
    <h2>Cost breakdown</h2>
    <div class="card"><BarList :items="breakdown" :format="money" /></div>
        <details><summary style="cursor:pointer">Show all months</summary><div class="scroll"><table>
      <thead><tr><th>Month</th><th>Covers</th><th>Revenue</th><th>Costs</th><th>Profit</th><th>Cumulative</th></tr></thead>
      <tbody><tr v-for="m in data.months" :key="m.month">
        <td>{{ m.month }}</td><td>{{ m.covers.toLocaleString() }}</td><td>{{ money(m.revenue) }}</td><td>{{ money(m.costs) }}</td><td>{{ money(m.profit) }}</td><td>{{ money(m.cumulative) }}</td>
      </tr></tbody>
    </table></div></details>
    <p class="muted">Profit is before tax, debt service and depreciation. {{ data.summary.nights_per_month }} nights a month; covers ramp from 60% to 100% over the first year.</p>
  </div>
</template>
