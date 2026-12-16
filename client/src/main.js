import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'
import Dashboard from './views/Dashboard.vue'
import Market from './views/Market.vue'
import Menu from './views/Menu.vue'
import Design from './views/Design.vue'
import Finance from './views/Finance.vue'
import Marketing from './views/Marketing.vue'
import Generate from './views/Generate.vue'
import Agents from './views/Agents.vue'
import './style.css'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: Dashboard, meta: { title: 'Overview' } },
    { path: '/market', component: Market, meta: { art: ['lemon', 'leaf', 'tomato'], title: 'Market', lead: 'Where to open, who competes and who comes to dinner.' } },
    { path: '/menu', component: Menu, meta: { art: ['beet', 'mushroom', 'eggplant', 'carrot', 'tomato'], title: 'Menu', lead: 'Seasonal dishes with their price and ingredient cost.' } },
    { path: '/design', component: Design, meta: { art: ['leaf', 'lemon'], title: 'Interiors', lead: 'Three rooms to choose from.' } },
    { path: '/finance', component: Finance, meta: { art: ['carrot', 'lemon', 'leaf'], title: 'Profitability', lead: 'Break-even, cash and costs, with what-if controls.', filters: ['neighborhood', 'scenario', 'year'] } },
    { path: '/marketing', component: Marketing, meta: { art: ['tomato', 'beet', 'lemon'], title: 'Brand', lead: 'Name, logo, posters and the opening campaign.' } },
    { path: '/agents', component: Agents, meta: { title: 'Agents', art: ['mushroom', 'lemon', 'leaf', 'tomato', 'beet'], lead: 'Watch the five specialists hand work to each other.' } },
    { path: '/generate', component: Generate, meta: { art: ['mushroom', 'carrot', 'leaf', 'eggplant', 'lemon'], title: 'Generate', lead: 'Plan a different restaurant with the five agents.' } },
  ],
})

createApp(App).use(router).mount('#app')
