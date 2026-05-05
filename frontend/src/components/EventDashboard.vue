<template>
  <div class="dashboard-container">
    <header class="dashboard-header">
      <div class="header-content">
        <h1>Event Hub</h1>
        <p>Discover and register for upcoming events</p>
      </div>
      <button class="btn-primary create-btn" @click="showCreateModal = true">
        + Create Event
      </button>
    </header>

    <div class="controls-section">
      <div class="search-box">
        <span class="search-icon">🔍</span>
        <input 
          v-model="searchQuery" 
          @input="handleSearch"
          type="text" 
          placeholder="Search events by name..." 
        />
      </div>
    </div>

    <div v-if="loading" class="loading-state">
      <div class="spinner"></div>
      <p>Loading events...</p>
    </div>

    <div v-else-if="events.length === 0" class="empty-state">
      <div class="empty-icon">📅</div>
      <h3>No events found</h3>
      <p>There are currently no events matching your criteria.</p>
    </div>

    <div v-else class="events-grid">
      <div v-for="event in events" :key="event.id" class="event-card glass-effect">
        <div class="card-header">
          <h3>{{ event.name }}</h3>
          <span class="date-badge">{{ formatDate(event.date) }}</span>
        </div>
        
        <div class="card-body">
          <div class="capacity-info">
            <div class="capacity-stats">
              <span class="label">Total Capacity:</span>
              <span class="value">{{ event.total_capacity }}</span>
            </div>
            <div class="capacity-stats">
              <span class="label">Remaining:</span>
              <span class="value highlight" :class="{'sold-out-text': event.remaining_capacity === 0}">
                {{ event.remaining_capacity }}
              </span>
            </div>
          </div>
          
          <div class="progress-bar-container">
            <div 
              class="progress-bar" 
              :style="{ width: `${((event.total_capacity - event.remaining_capacity) / event.total_capacity) * 100}%` }"
              :class="{ 'progress-full': event.remaining_capacity === 0 }"
            ></div>
          </div>
        </div>
        
        <div class="card-actions">
          <router-link :to="`/events/${event.id}/registrations`" class="btn-outline">
            View Registrations
          </router-link>
          
          <button 
            @click="openRegistrationModal(event)" 
            class="btn-primary"
            :disabled="event.remaining_capacity === 0"
            :class="{ 'btn-disabled': event.remaining_capacity === 0 }"
          >
            {{ event.remaining_capacity === 0 ? 'Sold Out' : 'Register Now' }}
          </button>
        </div>
      </div>
    </div>

    <!-- Modals -->
    <EventCreationModal 
      :show="showCreateModal" 
      @close="showCreateModal = false"
      @event-created="onEventCreated"
    />
    
    <RegistrationModal 
      :show="showRegModal" 
      :event="selectedEvent"
      @close="showRegModal = false"
      @registration-success="fetchEvents" 
    />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'// for make API request
import EventCreationModal from './EventCreationModal.vue'
import RegistrationModal from './RegistrationModal.vue'

const events = ref([])
const loading = ref(true)
const searchQuery = ref('')
const showCreateModal = ref(false)
const showRegModal = ref(false)
const selectedEvent = ref(null)

// Debounce timer for search
let searchTimeout = null

const fetchEvents = async () => {
  loading.value = true
  try {
    let url = 'http://127.0.0.1:8000/events/'
    if (searchQuery.value) {
      url += `?search=${encodeURIComponent(searchQuery.value)}`
    }
    const response = await axios.get(url)
    events.value = response.data
  } catch (error) {
    console.error("Error fetching events:", error)
    // Silently fail for empty DB or connection issues during development,
    // real app would have a toast notification here
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  if (searchTimeout) clearTimeout(searchTimeout)
  searchTimeout = setTimeout(() => {
    fetchEvents()
  }, 300) // 300ms debounce
}

const onEventCreated = (newEvent) => {
  events.value.unshift(newEvent)
}

const openRegistrationModal = (event) => {
  selectedEvent.value = event
  showRegModal.value = true
}

const formatDate = (dateString) => {
  const options = { year: 'numeric', month: 'short', day: 'numeric' }
  return new Date(dateString).toLocaleDateString(undefined, options)
}

onMounted(() => {
  fetchEvents()
})
</script>

<style scoped>
.dashboard-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.dashboard-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 40px;
  flex-wrap: wrap;
  gap: 20px;
}

.header-content h1 {
  font-size: 2.5rem;
  font-weight: 800;
  margin: 0;
  background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.header-content p {
  color: var(--text-muted);
  margin-top: 5px;
}

.create-btn {
  padding: 12px 24px;
  font-size: 1.1rem;
  box-shadow: 0 4px 14px 0 rgba(99, 102, 241, 0.39);
}

.controls-section {
  margin-bottom: 30px;
}

.search-box {
  position: relative;
  max-width: 400px;
}

.search-icon {
  position: absolute;
  left: 14px;
  top: 50%;
  transform: translateY(-50%);
  color: var(--text-muted);
}

.search-box input {
  width: 100%;
  padding: 12px 12px 12px 40px;
  border-radius: 12px;
  border: 1px solid var(--border-color);
  background: var(--surface-color);
  color: var(--text-color);
  font-size: 1rem;
  transition: all 0.3s ease;
  box-shadow: var(--shadow-sm);
}

.search-box input:focus {
  outline: none;
  border-color: var(--primary-color);
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
}

.events-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 24px;
}

.event-card {
  border-radius: 16px;
  overflow: hidden;
  padding: 24px;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  border: 1px solid var(--border-color);
}

.event-card:hover {
  transform: translateY(-5px);
  box-shadow: var(--shadow-lg);
  border-color: rgba(99, 102, 241, 0.3);
}

.card-header {
  margin-bottom: 20px;
}

.card-header h3 {
  margin: 0 0 10px 0;
  font-size: 1.4rem;
  color: var(--text-color);
}

.date-badge {
  display: inline-block;
  background: var(--primary-light);
  color: var(--primary-color);
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 0.85rem;
  font-weight: 600;
}

.card-body {
  margin-bottom: 24px;
}

.capacity-info {
  display: flex;
  justify-content: space-between;
  margin-bottom: 12px;
}

.capacity-stats {
  display: flex;
  flex-direction: column;
}

.label {
  font-size: 0.85rem;
  color: var(--text-muted);
}

.value {
  font-size: 1.2rem;
  font-weight: 700;
  color: var(--text-color);
}

.highlight {
  color: var(--primary-color);
}

.sold-out-text {
  color: var(--danger-color);
}

.progress-bar-container {
  height: 8px;
  background: var(--border-color);
  border-radius: 4px;
  overflow: hidden;
}

.progress-bar {
  height: 100%;
  background: linear-gradient(90deg, var(--primary-color), #818cf8);
  border-radius: 4px;
  transition: width 0.5s ease;
}

.progress-full {
  background: var(--danger-color);
}

.card-actions {
  display: flex;
  justify-content: space-between;
  gap: 12px;
}

.card-actions button, .card-actions a {
  flex: 1;
  text-align: center;
}

.loading-state, .empty-state {
  text-align: center;
  padding: 60px 20px;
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
  .card-actions {
    flex-direction: column;
  }
}
</style>
