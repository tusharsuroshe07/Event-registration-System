import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import router from './router'

createApp(App).use(router).mount('#app')

// backend Url
// http://127.0.0.1:8000/events/ see all event json data
// http://127.0.0.1:8000/registrations/ see all registration json data
// http://127.0.0.1:8000/docs see dashboard

// frontend url
// http://localhost:5173