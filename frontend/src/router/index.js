import { createRouter, createWebHistory } from 'vue-router'
import EventDashboard from '../components/EventDashboard.vue'
import EventRegistrations from '../components/EventRegistrations.vue'

const routes = [
  {
    path: '/',
    name: 'Dashboard',
    component: EventDashboard
  },
  {
    path: '/events/:id/registrations',
    name: 'EventRegistrations',
    component: EventRegistrations,
    props: true
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
