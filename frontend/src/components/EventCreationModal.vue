<template>
  <div class="modal-overlay" v-if="show" @click.self="close">
    <div class="modal-content glass-effect">
      <h2>Create New Event</h2>
      <form @submit.prevent="submitEvent">
        <div class="form-group">
          <label>Event Name</label>
          <input v-model="event.name" type="text" required placeholder="e.g. Vue.js Conference" />
        </div>
        <div class="form-group">
          <label>Event Date</label>
          <input v-model="event.date" type="date" :min="minDate" required />
        </div>
        <div class="form-group">
          <label>Total Capacity</label>
          <input v-model.number="event.total_capacity" type="number" min="1" required />
        </div>
        
        <div class="modal-actions">
          <button type="button" class="btn-secondary" @click="close">Cancel</button>
          <button type="submit" class="btn-primary" :disabled="isSubmitting">
            {{ isSubmitting ? 'Creating...' : 'Create Event' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed } from 'vue'
import axios from 'axios'

const props = defineProps({
  show: Boolean
})

const emit = defineEmits(['close', 'event-created'])

const isSubmitting = ref(false)
const event = reactive({
  name: '',
  date: '',
  total_capacity: 10
})

const minDate = computed(() => {
  const today = new Date();
  const yyyy = today.getFullYear();
  const mm = String(today.getMonth() + 1).padStart(2, '0');
  const dd = String(today.getDate()).padStart(2, '0');
  return `${yyyy}-${mm}-${dd}`;
})

const close = () => {
  emit('close')
}

const submitEvent = async () => {
  if (isSubmitting.value) return;
  
  isSubmitting.value = true;
  try {
    const response = await axios.post('http://127.0.0.1:8000/events/', event);
    emit('event-created', response.data);
    
    // Reset form
    event.name = '';
    event.date = '';
    event.total_capacity = 10;
    close();
  } catch (error) {
    console.error("Error creating event:", error);
    alert('Failed to create event. Please check the connection.');
  } finally {
    isSubmitting.value = false;
  }
}
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  backdrop-filter: blur(4px);
  animation: fadeIn 0.3s ease;
}

.modal-content {
  background: var(--surface-color);
  padding: 30px;
  border-radius: 16px;
  width: 90%;
  max-width: 500px;
  box-shadow: var(--shadow-lg);
  transform: translateY(0);
  animation: slideUp 0.3s ease;
}

h2 {
  margin-top: 0;
  margin-bottom: 24px;
  color: var(--text-color);
  font-weight: 700;
}

.form-group {
  margin-bottom: 20px;
}

label {
  display: block;
  margin-bottom: 8px;
  font-weight: 500;
  color: var(--text-muted);
}

input {
  width: 100%;
  padding: 12px;
  border: 1px solid var(--border-color);
  border-radius: 8px;
  background: var(--background-color);
  color: var(--text-color);
  font-size: 1rem;
  transition: all 0.2s ease;
}

input:focus {
  outline: none;
  border-color: var(--primary-color);
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.2);
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 30px;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes slideUp {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
