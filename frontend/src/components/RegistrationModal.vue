<template>
  <div class="modal-overlay" v-if="show" @click.self="close">
    <div class="modal-content glass-effect">
      <h2>Register for Event</h2>
      <p class="event-details" v-if="event">
        Registering for: <strong>{{ event.name }}</strong><br/>
        Date: {{ event.date }}
      </p>
      
      <form @submit.prevent="submitRegistration">
        <div class="form-group">
          <label>Your Name</label>
          <input v-model="form.user_name" type="text" required placeholder="John Doe" />
        </div>
        <div class="form-group">
          <label>Your Email</label>
          <input v-model="form.user_email" type="email" required placeholder="john@example.com" />
        </div>
        
        <div v-if="errorMessage" class="error-message">
          ⚠️ {{ errorMessage }}
        </div>
        <div v-if="successMessage" class="success-message">
          ✅ {{ successMessage }}
        </div>
        
        <div class="modal-actions">
          <button type="button" class="btn-secondary" @click="close">Cancel</button>
          <button type="submit" class="btn-primary" :disabled="isSubmitting || !!successMessage">
            {{ isSubmitting ? 'Processing...' : 'Register' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, watch } from 'vue'
import axios from 'axios'

const props = defineProps({
  show: Boolean,
  event: Object
})

const emit = defineEmits(['close', 'registration-success'])

const isSubmitting = ref(false)
const errorMessage = ref('')
const successMessage = ref('')

const form = reactive({
  user_name: '',
  user_email: ''
})

watch(() => props.show, (newVal) => {
  if (newVal) {
    // Reset state on open
    form.user_name = '';
    form.user_email = '';
    errorMessage.value = '';
    successMessage.value = '';
  }
})

const close = () => {
  emit('close')
}

const submitRegistration = async () => {
  if (isSubmitting.value || !props.event) return;
  
  isSubmitting.value = true;
  errorMessage.value = '';
  
  try {
    const payload = {
      user_name: form.user_name,
      user_email: form.user_email,
      event_id: props.event.id
    };
    
    const response = await axios.post(`http://127.0.0.1:8000/registrations/`, payload);
    successMessage.value = "Successfully registered! Redirecting...";
    
    // Auto close after 1.5s
    setTimeout(() => {
      emit('registration-success');
      close();
    }, 1500);
    
  } catch (error) {
    console.error("Error registering:", error);
    if (error.response && error.response.data && error.response.data.detail) {
      errorMessage.value = error.response.data.detail;
    } else {
      errorMessage.value = 'Failed to register. The event might be fully booked or there is a connection issue.';
    }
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
  margin-bottom: 12px;
  color: var(--text-color);
}

.event-details {
  background: var(--background-color);
  padding: 12px;
  border-radius: 8px;
  margin-bottom: 24px;
  color: var(--text-muted);
  font-size: 0.9rem;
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

.error-message {
  color: #ef4444;
  background: rgba(239, 68, 68, 0.1);
  padding: 12px;
  border-radius: 8px;
  margin-bottom: 20px;
  font-size: 0.9rem;
}

.success-message {
  color: #10b981;
  background: rgba(16, 185, 129, 0.1);
  padding: 12px;
  border-radius: 8px;
  margin-bottom: 20px;
  font-size: 0.9rem;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 10px;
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
