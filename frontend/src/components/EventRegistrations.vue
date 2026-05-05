<template>
  <div class="registrations-container">
    <div class="nav-header">
      <router-link to="/" class="back-link">
        ← Back to Events
      </router-link>
    </div>

    <div class="header-content">
      <h1>Event Registrations</h1>
      <p>Viewing attendees for event ID: {{ id }}</p>
    </div>

    <div v-if="loading" class="loading-state">
      <div class="spinner"></div>
      <p>Loading registrations...</p>
    </div>

    <div v-else-if="registrations.length === 0" class="empty-state">
      <div class="empty-icon">📝</div>
      <h3>No registrations yet</h3>
      <p>Be the first one to register for this event!</p>
    </div>

    <div v-else class="registrations-list glass-effect">
      <div class="list-header">
        <div class="col">Attendee Name</div>
        <div class="col">Email Address</div>
        <div class="col">Registration Date</div>
      </div>
      
      <div v-for="reg in registrations" :key="reg.id" class="list-item">
        <div class="col font-medium">{{ reg.user_name }}</div>
        <div class="col text-muted">{{ reg.user_email }}</div>
        <div class="col date">{{ formatDate(reg.registered_at) }}</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const props = defineProps({
  id: {
    type: String,
    required: true
  }
})

const registrations = ref([])
const loading = ref(true)

const fetchRegistrations = async () => {
  loading.value = true
  try {
    const response = await axios.get(`http://127.0.0.1:8000/events/${props.id}/registrations/`)
    registrations.value = response.data
  } catch (error) {
    console.error("Error fetching registrations:", error)
  } finally {
    loading.value = false
  }
}

const formatDate = (dateString) => {
  const options = { 
    year: 'numeric', 
    month: 'short', 
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  }
  return new Date(dateString).toLocaleDateString(undefined, options)
}

onMounted(() => {
  fetchRegistrations()
})
</script>

<style scoped>
.registrations-container {
  max-width: 900px;
  margin: 0 auto;
  padding: 20px;
}

.nav-header {
  margin-bottom: 20px;
}

.back-link {
  display: inline-flex;
  align-items: center;
  color: var(--text-muted);
  text-decoration: none;
  font-weight: 500;
  transition: color 0.2s ease;
}

.back-link:hover {
  color: var(--primary-color);
}

.header-content {
  margin-bottom: 40px;
}

.header-content h1 {
  font-size: 2.2rem;
  font-weight: 800;
  margin: 0 0 8px 0;
  color: var(--text-color);
}

.header-content p {
  color: var(--text-muted);
  font-size: 1.1rem;
  margin: 0;
}

.registrations-list {
  border-radius: 16px;
  overflow: hidden;
  border: 1px solid var(--border-color);
}

.list-header {
  display: grid;
  grid-template-columns: 1fr 1.5fr 1fr;
  padding: 16px 24px;
  background: rgba(99, 102, 241, 0.05);
  border-bottom: 1px solid var(--border-color);
  font-weight: 600;
  color: var(--text-muted);
  font-size: 0.9rem;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.list-item {
  display: grid;
  grid-template-columns: 1fr 1.5fr 1fr;
  padding: 20px 24px;
  border-bottom: 1px solid var(--border-color);
  transition: background 0.2s ease;
}

.list-item:last-child {
  border-bottom: none;
}

.list-item:hover {
  background: var(--surface-color);
}

.font-medium {
  font-weight: 600;
  color: var(--text-color);
}

.text-muted {
  color: var(--text-muted);
}

.date {
  font-size: 0.9rem;
  color: var(--text-muted);
}

.loading-state, .empty-state {
  text-align: center;
  padding: 80px 20px;
  color: var(--text-muted);
}

.spinner {
  width: 40px;
  height: 40px;
  border: 4px solid var(--border-color);
  border-top-color: var(--primary-color);
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto 20px;
}

.empty-icon {
  font-size: 4rem;
  margin-bottom: 16px;
  opacity: 0.5;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

@media (max-width: 600px) {
  .list-header, .list-item {
    grid-template-columns: 1fr;
    gap: 8px;
  }
  
  .list-header {
    display: none;
  }
  
  .list-item {
    padding: 16px;
  }
}
</style>
