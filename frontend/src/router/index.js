import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/Login.vue'
import Dashboard from '../views/Dashboard.vue'
import UserCrud from '../views/UserCrud.vue'

const routes = [
  { path: '/', component: Login },
  { path: '/dashboard', component: Dashboard },
  { path: '/users', component: UserCrud }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
