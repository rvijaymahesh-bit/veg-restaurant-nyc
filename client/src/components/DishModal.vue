<script setup>
defineProps({ dish: Object })
defineEmits(['close'])
</script>

<template>
  <div class="overlay" @click.self="$emit('close')">
    <div class="card" role="dialog" aria-modal="true">
      <h3>{{ dish.name }}</h3>
      <p>Menu price: ${{ dish.price.toFixed(2) }}<br>Estimated ingredient cost: ${{ dish.cost.toFixed(2) }}<br>Food cost: {{ dish.food_cost_pct.toFixed(1) }}%<br>Gross profit per plate: ${{ (dish.price - dish.cost).toFixed(2) }}</p>
      <button @click="$emit('close')">Close</button>
    </div>
  </div>
</template>
