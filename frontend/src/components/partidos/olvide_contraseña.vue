<template>
  <div class="reset-password-container">
    <div class="form-card">
      <button @click="goBack" class="back-button">
        <svg class="icon" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"></path>
        </svg>
      </button>

      <h1 class="main-title">Recuperar Contraseña</h1>

      <div v-if="currentStep === 1" class="animate-fade-in">
        <p class="form-instruction">Por favor, introduce el correo electrónico de tu cuenta para continuar.</p>
        <div class="form-group">
          <label for="email" class="form-label">Correo de tu cuenta</label>
          <input
            type="email"
            id="email"
            v-model="email"
            placeholder="ejemplo@barriogol.com"
            class="form-input"
          />
        </div>
        <p v-if="errorMessage" class="error-message">{{ errorMessage }}</p>
        <button
          @click="requestPasswordReset"
          class="main-button mt-4 animate-fade-in"
          :disabled="isLoading || !email"
        >
          {{ isLoading ? 'Enviando...' : 'Continuar' }}
        </button>
      </div>

      <div v-if="currentStep === 2" class="step-container animate-fade-in">
        <div class="text-center">
          <svg class="status-icon animate-fade-in" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z"></path>
          </svg>
          <h2 class="step-title">Verifica tu Correo</h2>
          <p class="step-message">Hemos enviado un código de 6 dígitos a <span class="font-bold text-gray-300">{{ email }}</span>. Ingresa el código para continuar.</p>
        </div>
        <div class="form-group mt-6">
          <label for="verification-code" class="form-label">Código de Verificación</label>
          <input
            type="text"
            id="verification-code"
            v-model="verificationCode"
            placeholder="······"
            class="form-input text-center tracking-widest font-mono text-xl"
            maxlength="6"
          />
          <p v-if="errorMessage" class="error-message mt-2">{{ errorMessage }}</p>
        </div>
        <button @click="validateCode" class="main-button mt-4" :disabled="isLoading || verificationCode.length !== 6">
          {{ isLoading ? 'Validando...' : 'Validar Código' }}
        </button>
      </div>

      <div v-if="currentStep === 3" class="step-container animate-fade-in">
        <div class="text-center">
          <svg class="status-icon animate-fade-in animate-bounce" fill="currentColor" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">
            <path d="M10 2a5 5 0 00-5 5v2a2 2 0 00-2 2v5a2 2 0 002 2h10a2 2 0 002-2v-5a2 2 0 00-2-2V7a5 5 0 00-5-5zm-5 7a1 1 0 011-1h8a1 1 0 110 2H6a1 1 0 01-1-1z" clip-rule="evenodd" fill-rule="evenodd"></path>
          </svg>
          <h2 class="step-title">Nueva Contraseña</h2>
          <p class="step-message">Ingresa y confirma tu nueva contraseña.</p>
        </div>
        
        <div class="form-stack">
          <div class="relative form-group">
            <label for="new-password" class="form-label">Nueva Contraseña</label>
            <div class="input-container">
              <input
                :type="showPassword ? 'text' : 'password'"
                id="new-password"
                v-model="newPassword"
                placeholder="••••••••"
                class="form-input"
              />
              <button
                type="button"
                @click="showPassword = !showPassword"
                class="input-icon-button"
              >
              
                <svg v-if="showPassword" class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.875 18.825A10.05 10.05 0 0112 19c-4.478 0-8.268-2.94-9.539-7.014C1.233 9.423 1.932 7.643 3.197 6.436a9.923 9.923 0 012.783-1.464M12 4.1a9.916 9.916 0 017.388 3.518l-1.42 1.42-2.185-2.185-1.42-1.42a8 8 0 00-11.314 0c-3.125 3.125-3.125 8.213 0 11.338a8 8 0 0011.314 0l1.414-1.414.24-.24z"></path>
                </svg>
                <svg v-else class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path>
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"></path>
                </svg>
              </button>
            </div>
          </div>

          <ul class="password-requirements-list">
            <li :class="{ 'requirement-fulfilled': passwordRequirements.hasLength }">
              <span class="requirement-text">Mínimo 8 caracteres</span>
            </li>
            <li :class="{ 'requirement-fulfilled': passwordRequirements.hasLowercase }">
              <span class="requirement-text">Una letra minúscula</span>
            </li>
            <li :class="{ 'requirement-fulfilled': passwordRequirements.hasUppercase }">
              <span class="requirement-text">Una letra mayúscula</span>
            </li>
            <li :class="{ 'requirement-fulfilled': passwordRequirements.hasSpecialChar }">
              <span class="requirement-text">Un carácter especial (!@#$...)</span>
            </li>
          </ul>

          <div class="relative form-group">
            <label for="confirm-password" class="form-label">Confirmar Contraseña</label>
            <div class="input-container">
              <input
                :type="showConfirmPassword ? 'text' : 'password'"
                id="confirm-password"
                v-model="confirmPassword"
                placeholder="••••••••"
                class="form-input"
              />
              <button
                type="button"
                @click="showConfirmPassword = !showConfirmPassword"
                class="input-icon-button"
              >
                <svg v-if="showConfirmPassword" class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.875 18.825A10.05 10.05 0 0112 19c-4.478 0-8.268-2.94-9.539-7.014C1.233 9.423 1.932 7.643 3.197 6.436a9.923 9.923 0 012.783-1.464M12 4.1a9.916 9.916 0 017.388 3.518l-1.42 1.42-2.185-2.185-1.42-1.42a8 8 0 00-11.314 0c-3.125 3.125-3.125 8.213 0 11.338a8 8 0 0011.314 0l1.414-1.414.24-.24z"></path>
                </svg>
                <svg v-else class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path>
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"></path>
                </svg>
              </button>
            </div>
          </div>
        </div>

        <p v-if="errorMessage" class="error-message">{{ errorMessage }}</p>
        <p v-if="passwordsMismatch" class="error-message">Las contraseñas no coinciden. Por favor, inténtalo de nuevo.</p>

        <button
          @click="changePassword"
          class="main-button"
          :disabled="isLoading || !isPasswordValid || newPassword !== confirmPassword"
        >
          {{ isLoading ? 'Cambiando...' : 'Cambiar Contraseña' }}
        </button>
      </div>

      <div v-if="currentStep === 4" class="step-container animate-fade-in">
        <div class="text-center">
          <svg class="status-icon success-icon animate-fade-in animate-bounce" fill="currentColor" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg">
            <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"></path>
          </svg>
          <h2 class="step-title">¡Contraseña Cambiada!</h2>
          <p class="step-message">Tu contraseña ha sido actualizada con éxito. Ahora puedes volver a iniciar sesión.</p>
          <button @click="goBack" class="main-button mt-4">
            Volver
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, computed } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';
import Swal from 'sweetalert2';

const router = useRouter();

const currentStep = ref(1);
const email = ref('');
const verificationCode = ref('');
const newPassword = ref('');
const confirmPassword = ref('');
const isLoading = ref(false);
const errorMessage = ref(null);
const passwordsMismatch = ref(false);
const showPassword = ref(false);
const showConfirmPassword = ref(false);

const API_BASE_URL = 'http://127.0.0.1:8000';

watch([currentStep, email, verificationCode, newPassword, confirmPassword], () => {
  errorMessage.value = null;
  passwordsMismatch.value = false;
});

watch(currentStep, (newValue, oldValue) => {
  if (newValue === 3 && oldValue === 2) {
    Swal.fire({
      icon: 'success',
      title: 'Código Correcto',
      text: 'Ahora puedes crear tu nueva contraseña.',
      confirmButtonColor: '#fca311',
      allowOutsideClick: false,
    });
  }
});

const passwordRequirements = computed(() => {
  const password = newPassword.value;
  return {
    hasLength: password.length >= 8,
    hasLowercase: /[a-z]/.test(password),
    hasUppercase: /[A-Z]/.test(password),
    hasSpecialChar: /[!@#$%^&*()_+\-=[\]{};':"\\|,.<>/?]/.test(password),
  };
});

const isPasswordValid = computed(() => {
  return Object.values(passwordRequirements.value).every(req => req);
});

const requestPasswordReset = async () => {
  isLoading.value = true;
  errorMessage.value = null;

  try {
    const response = await axios.post(`${API_BASE_URL}/solicitar_codigo`, {
      correo: email.value
    });
    if (response.status === 200) {
      currentStep.value = 2;
    }
  } catch (error) {
    console.error('Error al solicitar código:', error);
    if (error.response && error.response.status === 404) {
      errorMessage.value = "Si el correo existe, se ha enviado un código de recuperación.";
      currentStep.value = 2;
    } else {
      errorMessage.value = error.response?.data?.detail || 'Ocurrió un error inesperado. Inténtalo de nuevo.';
    }
  } finally {
    isLoading.value = false;
  }
};

const validateCode = async () => {
  isLoading.value = true;
  errorMessage.value = null;

  try {
    const response = await axios.post(`${API_BASE_URL}/verificar_codigo_recuperacion`, {
      correo: email.value,
      codigo: verificationCode.value
    });
    if (response.status === 200) {
      currentStep.value = 3;
    }
  } catch (error) {
    console.error('Error al verificar código:', error);
    errorMessage.value = error.response?.data?.detail || 'Código inválido o expirado. Inténtalo de nuevo.';
  } finally {
    isLoading.value = false;
  }
};

const changePassword = async () => {
  isLoading.value = true;
  errorMessage.value = null;
  passwordsMismatch.value = false;

  if (newPassword.value !== confirmPassword.value) {
    passwordsMismatch.value = true;
    isLoading.value = false;
    return;
  }
  if (!isPasswordValid.value) {
    errorMessage.value = 'La nueva contraseña no cumple con los requisitos de seguridad.';
    isLoading.value = false;
    return;
  }
  try {
    const response = await axios.post(`${API_BASE_URL}/recuperar_contraseña`, {
      correo: email.value,
      codigo: verificationCode.value,
      contraseña_nueva: newPassword.value
    });
    if (response.status === 200) {
      currentStep.value = 4;
    }
  } catch (error) {
    console.error('Error al cambiar la contraseña:', error);
    errorMessage.value = error.response?.data?.detail || 'Ocurrió un error al cambiar la contraseña. Inténtalo de nuevo.';
  } finally {
    isLoading.value = false;
  }
};

const goBack = () => {
  if (currentStep.value === 1 || currentStep.value === 4) {
    if (router) {
      router.back();
    } else {
      resetForm();
    }
  } else if (currentStep.value === 2) {
    currentStep.value = 1;
    resetForm();
  } else if (currentStep.value === 3) {
    currentStep.value = 2;
    newPassword.value = '';
    confirmPassword.value = '';
    passwordsMismatch.value = false;
  }
};

const resetForm = () => {
  email.value = '';
  newPassword.value = '';
  confirmPassword.value = '';
  verificationCode.value = '';
  errorMessage.value = null;
  passwordsMismatch.value = false;
};
</script>

<style scoped>
/* Estilos generales */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Roboto+Mono:wght@400;500&display=swap');

/* Animación de fondo */
@keyframes moving-radial-gradient {
  0% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}

.reset-password-container {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  color: #ffffff;
  padding: 1rem;
  font-family: 'Inter', sans-serif;
  background-size: 200% 200%;
  animation: moving-radial-gradient 30s ease infinite;
}

/* Tarjeta del formulario */
.form-card {
  position: relative;
  width: 100%;
  max-width: 28rem;
  padding: 2rem;
  background-color: #1a1a1a;
  border-radius: 1.5rem;
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
  border: 2px solid rgba(252, 163, 17, 0.5);
}

/* Botón de volver */
.back-button {
  position: absolute;
  top: 1rem;
  left: 1rem;
  color: #ffffff;
  transition: color 0.2s;
  background: transparent;
  border: none;
  cursor: pointer;
}

.back-button:hover {
  color: #fca311;
}

.icon {
  width: 1.5rem;
  height: 1.5rem;
}

/* Título principal */
.main-title {
  font-size: 1.875rem;
  font-weight: 700;
  text-align: center;
  color: #fca311;
  margin-bottom: 2rem;
  margin-top: 1rem;
}

/* Instrucción de formulario */
.form-instruction {
  color: #ffffff;
  text-align: center;
  margin-bottom: 1.5rem;
}

/* Grupo de formulario */
.form-group {
  margin-bottom: 1rem;
}

.form-label {
  display: block;
  font-size: 0.875rem;
  font-weight: 500;
  color: #ffffff;
  margin-bottom: 0.5rem;
}

@keyframes glowing-border {
  0% { box-shadow: 0 0 0 0 rgba(252, 163, 17, 0.4); }
  100% { box-shadow: 0 0 0 4px rgba(252, 163, 17, 0); }
}

/* Contenedor del input y el ojo */
.input-container {
  position: relative;
  width: 100%;
}

.form-input {
  width: 100%;
  padding: 0.75rem 1rem;
  padding-right: 3rem; /* Espacio para el icono */
  background-color: #262626;
  border: 1px solid #717171;
  color: #ffffff;
  border-radius: 0.75rem;
  transition: all 0.2s;
}

.form-input::placeholder {
  color: #a1a1aa;
}

.form-input:focus {
  outline: none;
  border-color: #fca311;
  box-shadow: 0 0 0 2px #fca311;
  animation: glowing-border 1.5s infinite;
}

.input-icon-button {
  position: absolute;
  top: 50%;
  right: 0.75rem;
  transform: translateY(-50%);
  color: #ff9900;
  background: transparent;
  border: none;
  cursor: pointer;
  padding: 0.25rem;
  height: 10%;
  width: 10%;
  transition: color 0.2s;
}

.input-icon-button:hover {
  color: #ffffff;
}

/* Botón principal */
.main-button {
  width: 100%;
  padding: 0.75rem 1rem;
  background-color: #fca311;
  color: #000000;
  font-weight: 600;
  border-radius: 0.75rem;
  transition: background-color 0.2s, transform 0.2s, box-shadow 0.2s;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
  border: none;
  cursor: pointer;
}

.main-button:hover {
  background-color: #eab308;
  transform: translateY(-2px);
  box-shadow: 0 6px 8px -2px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
}

.main-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  transform: translateY(0);
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
}

/* Mensajes de paso */
.step-container {
  text-align: center;
}

.status-icon {
  width: 4rem;
  height: 4rem;
  margin: 0 auto 1.5rem;
  color: #fca311;
}

.step-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: #ffffff;
  margin-bottom: 1rem;
}

.step-message {
  color: #d4d4d4;
}

.error-message {
  color: #ef4444;
  font-size: 0.875rem;
  margin-top: 1rem;
  text-align: center;
}

/* Animaciones */
@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.5; }
}

@keyframes bounce {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-10px); }
}

@keyframes fade-in {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

.animate-pulse { animation: pulse 2s infinite; }
.animate-bounce { animation: bounce 0.6s infinite; }
.animate-fade-in { animation: fade-in 0.5s ease-out forwards; }

/* Estilos para los requisitos de la contraseña */
.password-requirements-list {
  list-style: none;
  padding: 0;
  margin-top: 0.5rem;
  margin-bottom: 1.5rem;
  text-align: left;
}

.password-requirements-list li {
  font-size: 0.875rem;
  color: #a1a1aa;
  line-height: 1.5;
  transition: color 0.3s;
}

.password-requirements-list li::before {
  content: '•';
  margin-right: 0.5rem;
  color: #717171;
  transition: color 0.3s;
}

.password-requirements-list li.requirement-fulfilled {
  color: #4ade80;
}

.password-requirements-list li.requirement-fulfilled::before {
  content: '✓';
  color: #4ade80;
}
</style>