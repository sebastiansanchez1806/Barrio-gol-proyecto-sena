<template>
  <div class="user-configuration-wrapper">
    <h2 class="title">Información de Perfil</h2>

    <div v-if="!isAuthenticated" class="password-modal-overlay">
      <div class="password-modal dangerous-access">
        <p class="modal-title dangerous-title">
          <i class="fas fa-exclamation-triangle"></i> ¡ADVERTENCIA! Acceso Restringido
        </p>
        <p class="modal-text dangerous-text">
          Esta sección contiene información **confidencial y sensible**.
          <br />
          Por su seguridad, ingrese la contraseña. Se registrará cualquier intento no autorizado.
        </p>
        <div class="password-input-container">
          <input
            :type="passwordFieldType"
            v-model="passwordInput"
            @keyup.enter="authenticate"
            placeholder="Contraseña Secreta"
            class="password-input dangerous-input"
          />
          <button @click="togglePasswordVisibility" class="toggle-password-button dangerous-button" aria-label="Mostrar/Ocultar contraseña">
            <i :class="passwordFieldType === 'password' ? 'fas fa-eye' : 'fas fa-eye-slash'"></i>
          </button>
        </div>
        <button @click="authenticate" class="modal-button dangerous-button">ACCEDER AHORA</button>
        <button @click="goBack" class="modal-button secondary-button">VOLVER A SEGURIDAD</button>
      </div>
    </div>

    <div v-if="isAuthenticated" class="profile-card">
      <div class="profile-header">
        <img
          :src="profileImageUrl"
          alt="Foto de perfil"
          class="profile-picture"
          @click="openImageModal"
        />
        <h3 class="user-name">{{ nombreCompleto }}</h3>
        <p class="user-email">{{ correo }}</p>
        <button @click="logoutAndGoBack" class="logout-button">
          <i class="fas fa-sign-out-alt"></i> Salir
        </button>
      </div>

      <div class="profile-details">
        <div class="detail-item">
          <span class="detail-label">ID:</span>
          <span class="detail-value">{{ documento }}</span>
        </div>
        <div class="detail-item">
          <span class="detail-label">Ciudad:</span>
          <span class="detail-value">{{ ciudad }}</span>
        </div>
        <div class="detail-item">
          <span class="detail-label">Correo:</span>
          <span class="detail-value">{{ correo }}</span>
        </div>
        <div class="detail-item">
          <span class="detail-label">Edad:</span>
          <span class="detail-value">{{ edad }}</span>
        </div>
        <div class="detail-item">
          <span class="detail-label">Posición:</span>
          <span class="detail-value">{{ posicion }}</span>
        </div>
        <div class="detail-item">
          <span class="detail-label">Teléfono:</span>
          <span class="detail-value">{{ celular }}</span>
        </div>
        <div class="detail-item">
          <span class="detail-label">Nacimiento:</span>
          <span class="detail-value">{{ fechaNacimientoFormateada }}</span>
        </div>
        <div class="detail-item">
          <span class="detail-label">ID Equipo:</span>
          <span class="detail-value">{{ equipoTiene }}</span>
        </div>
        <div class="detail-item">
          <span class="detail-label">Es líder:</span>
          <span class="detail-value">{{ esLider ? 'Sí' : 'No' }}</span>
        </div>
        <div class="detail-item description">
          <span class="detail-label">Descripción:</span>
          <p class="detail-value description-text">{{ descripcion }}</p>
        </div>
      </div>

      <div class="profile-actions">
        <router-link to="/actualizar_perfil" class="action-button update-button full-width-button">
          Actualizar Perfil
        </router-link>
      </div>
    </div>

    <div v-if="isImageModalOpen" class="image-modal-overlay" @click="closeImageModal">
      <div class="image-modal-content">
        <img :src="profileImageUrl" alt="Foto de perfil ampliada" class="enlarged-profile-picture" />
        <button class="close-image-modal" @click.stop="closeImageModal">
          <i class="fas fa-times"></i>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, onUnmounted, ref } from 'vue';
import { useUsuarios } from '@/stores/usuario';
import { useRouter } from 'vue-router';
import Swal from 'sweetalert2';

const usuariosStore = useUsuarios();
const router = useRouter();

// --- Lógica de Autenticación del Modal ---
const isAuthenticated = ref(false);
const passwordInput = ref('');
const passwordFieldType = ref('password');

// Computed property para obtener el documento del usuario desde el store
const documento = computed(() => usuariosStore.usuario?.documento || null);

const authenticate = async () => {
    if (!documento.value) {
        Swal.fire({
            icon: 'error',
            title: 'Error de Autenticación',
            html: 'No se pudo obtener el ID de usuario. Por favor, intente de nuevo más tarde.',
            customClass: {
                popup: 'custom-swal-error',
                title: 'custom-swal-title-error',
                htmlContainer: 'custom-swal-text-error'
            }
        });
        return;
    }

    try {
        const response = await fetch('http://127.0.0.1:8000/confirmar_contraseña', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                documento: documento.value,
                contraseña_actual: passwordInput.value
            })
        });

        if (response.ok) {
            isAuthenticated.value = true;
            Swal.fire({
                icon: 'success',
                title: '¡Contraseña correcta!',
                text: 'Puedes ver tus datos.',
                showConfirmButton: false,
                timer: 2500,
                customClass: {
                    popup: 'custom-swal-success',
                    title: 'custom-swal-title',
                    htmlContainer: 'custom-swal-text'
                }
            });
        } else {
            const errorData = await response.json();
            Swal.fire({
                icon: 'error',
                title: '¡ACCESO DENEGADO!',
                html: `CONTRASEÑA INCORRECTA.<br>${errorData.detail}<br>Este intento ha sido registrado y reportado.`,
                customClass: {
                    popup: 'custom-swal-error',
                    title: 'custom-swal-title-error',
                    htmlContainer: 'custom-swal-text-error'
                }
            });
        }
    } catch (error) {
        console.error("Error al autenticar:", error);
        Swal.fire({
            icon: 'error',
            title: 'Error de Conexión',
            html: 'No se pudo conectar con el servidor. Por favor, intente de nuevo más tarde.',
            customClass: {
                popup: 'custom-swal-error',
                title: 'custom-swal-title-error',
                htmlContainer: 'custom-swal-text-error'
            }
        });
    }
};

const togglePasswordVisibility = () => {
    passwordFieldType.value = passwordFieldType.value === 'password' ? 'text' : 'password';
};

const goBack = () => {
    router.go(-1);
};

const logoutAndGoBack = () => {
    isAuthenticated.value = false;
    passwordInput.value = '';
    router.go(-1);
};

// --- Lógica del Modal de Imagen ---
const isImageModalOpen = ref(false);

const openImageModal = () => {
    isImageModalOpen.value = true;
};

const closeImageModal = () => {
    isImageModalOpen.value = false;
};

// --- Lógica de Fondo Dinámico (Estrellas y Degradados) ---
onMounted(() => {
    document.body.style.background = `
      radial-gradient(ellipse at 20% 30%, rgba(218, 165, 32, 0.12) 0%, transparent 50%),
      radial-gradient(ellipse at 80% 20%, rgba(128, 128, 128, 0.1) 0%, transparent 45%),
      radial-gradient(ellipse at 60% 70%, rgba(218, 165, 32, 0.08) 0%, transparent 40%),
      radial-gradient(ellipse at 30% 80%, rgba(169, 169, 169, 0.06) 0%, transparent 35%),
      linear-gradient(135deg,
        #080808 0%,
        #1a1a1a 20%,
        #0f0f0f 40%,
        #1f1f1f 60%,
        #121212 80%,
        #0a0a0a 100%
      )
    `;
    document.body.style.backgroundAttachment = 'fixed';

    const spaceContainer = document.createElement('div');
    spaceContainer.style.cssText = `
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: -1;
    `;

    const numberOfGoldStars = 45;
    for (let i = 0; i < numberOfGoldStars; i++) {
      const star = document.createElement('div');
      const size = Math.random() * 3 + 1;
      const x = Math.random() * 100;
      const y = Math.random() * 100;
      const opacity = Math.random() * 0.8 + 0.3;
      const delay = Math.random() * 4;
      const duration = Math.random() * 3 + 3;

      star.style.cssText = `
        position: absolute;
        left: ${x}%;
        top: ${y}%;
        width: ${size}px;
        height: ${size}px;
        background: radial-gradient(circle,
          rgba(218, 165, 32, ${opacity}) 0%,
          rgba(255, 215, 0, ${opacity * 0.7}) 30%,
          rgba(218, 165, 32, ${opacity * 0.4}) 70%,
          transparent 100%
        );
        border-radius: 50%;
        box-shadow: 0 0 ${size * 2}px rgba(218, 165, 32, ${opacity * 0.3});
        animation: goldTwinkle ${duration}s ease-in-out infinite;
        animation-delay: ${delay}s;
      `;
      spaceContainer.appendChild(star);
    }

    const numberOfSilverStars = 30;
    for (let i = 0; i < numberOfSilverStars; i++) {
      const star = document.createElement('div');
      const size = Math.random() * 2 + 0.5;
      const x = Math.random() * 100;
      const y = Math.random() * 100;
      const opacity = Math.random() * 0.6 + 0.2;
      const delay = Math.random() * 5;
      const duration = Math.random() * 4 + 4;

      star.style.cssText = `
        position: absolute;
        left: ${x}%;
        top: ${y}%;
        width: ${size}px;
        height: ${size}px;
        background: radial-gradient(circle,
          rgba(192, 192, 192, ${opacity}) 0%,
          rgba(128, 128, 128, ${opacity * 0.6}) 50%,
          transparent 100%
        );
        border-radius: 50%;
        box-shadow: 0 0 ${size * 1.5}px rgba(192, 192, 192, ${opacity * 0.2});
        animation: silverTwinkle ${duration}s ease-in-out infinite;
        animation-delay: ${delay}s;
      `;
      spaceContainer.appendChild(star);
    }

    const numberOfDust = 60;
    for (let i = 0; i < numberOfDust; i++) {
      const dust = document.createElement('div');
      const size = Math.random() * 1 + 0.3;
      const x = Math.random() * 100;
      const y = Math.random() * 100;
      const opacity = Math.random() * 0.4 + 0.1;
      const delay = Math.random() * 8;

      dust.style.cssText = `
        position: absolute;
        left: ${x}%;
        top: ${y}%;
        width: ${size}px;
        height: ${size}px;
        background: rgba(169, 169, 169, ${opacity});
        border-radius: 50%;
        animation: dustFloat 8s linear infinite;
        animation-delay: ${delay}s;
      `;
      spaceContainer.appendChild(dust);
    }

    const numberOfGlints = 5;
    for (let i = 0; i < numberOfGlints; i++) {
      const glint = document.createElement('div');
      const x = Math.random() * 100;
      const y = Math.random() * 100;
      const delay = Math.random() * 10;

      glint.style.cssText = `
        position: absolute;
        left: ${x}%;
        top: ${y}%;
        width: 2px;
        height: 8px;
        background: linear-gradient(0deg,
          transparent 0%,
          rgba(218, 165, 32, 0.8) 50%,
          transparent 100%
        );
        border-radius: 2px;
        opacity: 0;
        animation: glintFlash 12s ease-in-out infinite;
        animation-delay: ${delay}s;
      `;
      spaceContainer.appendChild(glint);
    }

    if (!document.getElementById('advancedSpaceStyle')) {
      const style = document.createElement('style');
      style.id = 'advancedSpaceStyle';
      style.textContent = `
        @keyframes goldTwinkle {
          0%, 100% { opacity: 0.3; transform: scale(1); }
          25% { opacity: 0.8; transform: scale(1.3); }
          50% { opacity: 1; transform: scale(1.5); }
          75% { opacity: 0.6; transform: scale(1.1); }
        }

        @keyframes silverTwinkle {
          0%, 100% { opacity: 0.2; transform: scale(1); }
          33% { opacity: 0.6; transform: scale(1.2); }
          66% { opacity: 0.8; transform: scale(1.1); }
        }

        @keyframes dustFloat {
          0%, 100% { opacity: 0.1; }
          50% { opacity: 0.4; }
        }

        @keyframes glintFlash {
          0%, 90%, 100% { opacity: 0; transform: scale(1); }
          5% { opacity: 1; transform: scale(1.2) rotate(45deg); }
          10% { opacity: 0.7; transform: scale(1) rotate(45deg); }
        }
      `;
      document.head.appendChild(style);
    }

    document.body.appendChild(spaceContainer);
    spaceContainer.id = 'advancedSpaceEffect';

    const fontAwesomeLink = document.createElement('link');
    fontAwesomeLink.href = 'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css';
    fontAwesomeLink.rel = 'stylesheet';
    document.head.appendChild(fontAwesomeLink);
});

onUnmounted(() => {
    document.body.style.background = "";
    document.body.style.backgroundAttachment = '';

    const container = document.getElementById('advancedSpaceEffect');
    const style = document.getElementById('advancedSpaceStyle');

    if (container) container.remove();
    if (style) style.remove();

    const fontAwesomeLink = document.querySelector('link[href*="font-awesome"]');
    if (fontAwesomeLink) {
      fontAwesomeLink.remove();
    }
});

const nombreCompleto = computed(() => {
    const nombre = usuariosStore.usuario?.nombreUsuario || 'Usuario Desconocido';
    const partes = nombre.split(' ');
    if (partes.length >= 3) {
      return `${partes[0]} ${partes[2]}`;
    }
    return nombre;
});
const correo = computed(() => usuariosStore.usuario?.correo || 'No disponible');
const ciudad = computed(() => usuariosStore.usuario?.ciudad || 'No disponible');
const descripcion = computed(() => usuariosStore.usuario?.descripcion || 'Sin descripción.');
const edad = computed(() => usuariosStore.usuario?.Edad || 'No especificada');
const posicion = computed(() => usuariosStore.usuario?.posicion || 'No especificada');
const celular = computed(() => usuariosStore.usuario?.celular || 'No disponible');
const equipoTiene = computed(() => usuariosStore.usuario?.equipo_tiene || 'No tiene');
const esLider = computed(() => usuariosStore.usuario?.esLider || false);

const fechaNacimientoFormateada = computed(() => {
    const fecha = usuariosStore.usuario?.fechaNacimiento;
    if (fecha) {
      try {
        const d = new Date(fecha);
        const options = { year: 'numeric', month: 'long', day: 'numeric' };
        return d.toLocaleDateString('es-ES', options);
      } catch (e) {
        console.error("Error al parsear la fecha de nacimiento:", e);
        return 'Fecha inválida';
      }
    }
    return 'No disponible';
});

const profileImageUrl = computed(() => {
    return usuariosStore.usuario?.fileInput
      ? `http://127.0.0.1:8000/${usuariosStore.usuario.fileInput}`
      : 'https://via.placeholder.com/150/000000/FFFFFF?text=Sin+Foto';
});
</script>

<style scoped>
/* Importa Font Awesome y Google Fonts */
@import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css');
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700&family=Roboto:wght@400;500;700&family=Orbitron:wght@700&display=swap');

/* Estilos personalizados para SweetAlert2 */
:global(.custom-swal-success) {
  background-color: #1a2a1a !important;
  border: 1px solid #4caf50 !important;
  box-shadow: 0 0 20px rgba(76, 175, 80, 0.4) !important;
}

:global(.custom-swal-error) {
  background-color: #2a1a1a !important;
  border: 1px solid #f44336 !important;
  box-shadow: 0 0 20px rgba(244, 67, 54, 0.4) !important;
}

:global(.custom-swal-title) {
  color: #4caf50 !important;
  font-family: 'Orbitron', sans-serif !important;
  font-size: 1.8em !important;
}

:global(.custom-swal-title-error) {
  color: #f44336 !important;
  font-family: 'Orbitron', sans-serif !important;
  font-size: 1.8em !important;
}

:global(.custom-swal-text) {
  color: #b0b0b0 !important;
  font-family: 'Roboto', sans-serif !important;
  font-size: 1.2em !important;
  line-height: 1.5;
}

:global(.custom-swal-text-error) {
  color: #ffcccc !important;
  font-family: 'Roboto', sans-serif !important;
  font-size: 1.1em !important;
  line-height: 1.5;
}


/* Estilos del componente principal (scoped) */
.user-configuration-wrapper {
  font-family: 'Montserrat', sans-serif;
  padding: 30px;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: #e0e0e0;
  position: relative;
  z-index: 1;
}

.title {
  font-family: 'Montserrat', sans-serif;
  color: #ffd700;
  margin-bottom: 40px;
  font-size: 2.8em;
  text-transform: uppercase;
  letter-spacing: 3px;
  text-shadow: 0 0 15px rgba(255, 215, 0, 0.7);
  font-weight: 700;
}

/* Estilos para el Modal de Contraseña */
.password-modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.95);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  backdrop-filter: blur(15px);
  animation: overlayFadeIn 0.3s ease-out forwards;
}

@keyframes overlayFadeIn {
  from { background-color: rgba(0, 0, 0, 0); backdrop-filter: blur(0); }
  to { background-color: rgba(0, 0, 0, 0.95); backdrop-filter: blur(15px); }
}

.password-modal.dangerous-access {
  font-family: 'Roboto', sans-serif;
  background-color: #1a0000;
  border-radius: 20px;
  box-shadow: 0 15px 40px rgba(255, 0, 0, 0.4), inset 0 0 25px rgba(255, 0, 0, 0.2);
  padding: 50px;
  text-align: center;
  max-width: 500px;
  width: 90%;
  border: 3px solid #ff0000;
  transform: translateY(-20px) scale(0.95);
  animation: modalFadeIn 0.5s ease-out forwards, pulseBorder 1.5s infinite alternate ease-in-out;
  display: flex;
  flex-direction: column;
  gap: 25px;
}

@keyframes modalFadeIn {
  from { opacity: 0; transform: translateY(-50px) scale(0.8); }
  to { opacity: 1; transform: translateY(0) scale(1); }
}

@keyframes pulseBorder {
  from { border-color: #ff0000; box-shadow: 0 15px 40px rgba(255, 0, 0, 0.4), inset 0 0 25px rgba(255, 0, 0, 0.2); }
  to { border-color: #ff6666; box-shadow: 0 15px 50px rgba(255, 0, 0, 0.6), inset 0 0 35px rgba(255, 0, 0, 0.3); }
}

.modal-title.dangerous-title {
  font-family: 'Orbitron', sans-serif;
  color: #ff0000;
  font-size: 2.8em;
  margin-bottom: 10px;
  text-shadow: 0 0 15px rgba(255, 0, 0, 1), 0 0 30px rgba(255, 0, 0, 0.7);
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 3px;
}

.modal-title.dangerous-title i {
  margin-right: 10px;
  color: #ffff00;
  filter: drop-shadow(0 0 5px rgba(255, 255, 0, 0.8));
}

.modal-text.dangerous-text {
  color: #ffcccc;
  margin-bottom: 20px;
  font-size: 1.3em;
  line-height: 1.7;
  font-weight: 500;
}

.password-input-container {
  position: relative;
  width: 100%;
  margin-bottom: 15px;
}

.password-input.dangerous-input {
  width: 100%;
  padding: 18px;
  padding-right: 60px;
  border: 2px solid #ff6666;
  border-radius: 12px;
  background-color: #2a0000;
  color: #ffefef;
  font-size: 1.2em;
  outline: none;
  transition: border-color 0.3s ease, box-shadow 0.3s ease, background-color 0.3s ease;
}

.password-input.dangerous-input:focus {
  border-color: #ff0000;
  box-shadow: 0 0 15px rgba(255, 0, 0, 0.9), inset 0 0 10px rgba(255, 0, 0, 0.5);
  background-color: #3d0000;
}

.toggle-password-button {
  position: absolute;
  top: 50%;
  right: 15px;
  transform: translateY(-50%);
  background: none;
  border: none;
  cursor: pointer;
}

.toggle-password-button.dangerous-button {
  color: #ffaaaa;
  font-size: 1.25em;
  transition: color 0.3s ease, transform 0.2s ease;
}

.toggle-password-button.dangerous-button:hover {
  color: #ff0000;
  transform: translateY(-50%) scale(1.2);
}

.modal-button {
  padding: 18px 40px;
  border: none;
  border-radius: 12px;
  font-size: 1.4em;
  font-weight: 700;
  cursor: pointer;
  transition: background-color 0.3s ease, transform 0.3s ease, box-shadow 0.3s ease;
  width: 100%;
  letter-spacing: 1px;
}

.modal-button.dangerous-button {
  background-color: #ff0000;
  color: #fff;
  box-shadow: 0 8px 20px rgba(255, 0, 0, 0.6);
}

.modal-button.dangerous-button:hover {
  background-color: #cc0000;
  transform: translateY(-5px);
  box-shadow: 0 12px 30px rgba(255, 0, 0, 0.8);
}

.modal-button.secondary-button {
  background-color: #444;
  color: #f0f0f0;
  border: 1px solid #666;
  font-weight: 600;
  font-size: 1.2em;
}

.modal-button.secondary-button:hover {
  background-color: #555;
  border-color: #ffd700;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.5);
}

/* Estilos de la tarjeta de perfil */
.profile-card {
  font-family: 'Roboto', sans-serif;
  background-color: #1c1c1c;
  border-radius: 15px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6);
  padding: 30px;
  width: 100%;
  max-width: 600px;
  text-align: center;
  border: 1px solid #333;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  position: relative;
}

.profile-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 15px 40px rgba(0, 0, 0, 0.8), 0 0 20px rgba(255, 215, 0, 0.4);
}

.profile-header {
  margin-bottom: 25px;
  border-bottom: 1px solid #333;
  padding-bottom: 20px;
  position: relative;
}

.profile-picture {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  object-fit: cover;
  border: 4px solid #ffd700;
  margin-bottom: 15px;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  cursor: pointer;
}

.profile-picture:hover {
  transform: scale(1.08) rotate(5deg);
  box-shadow: 0 0 15px rgba(255, 215, 0, 0.7);
}

.user-name {
  color: #ffd700;
  font-size: 2.4em;
  margin-bottom: 8px;
  text-shadow: 0 0 8px rgba(255, 215, 0, 0.6);
  font-weight: 700;
}

.user-email {
  color: #aaa;
  font-size: 1.1em;
  font-weight: 400;
}

.logout-button {
  position: absolute;
  top: 15px;
  right: 15px;
  background-color: #8b0000;
  color: white;
  border: none;
  border-radius: 10px;
  padding: 10px 18px;
  font-size: 0.95em;
  cursor: pointer;
  transition: background-color 0.3s ease, transform 0.3s ease, box-shadow 0.3s ease;
  box-shadow: 0 3px 8px rgba(0,0,0,0.5);
  display: flex;
  align-items: center;
  gap: 8px;
  font-weight: 600;
}

.logout-button:hover {
  background-color: #a00000;
  transform: translateY(-3px);
  box-shadow: 0 6px 12px rgba(0,0,0,0.7);
}

/* Estilos del Modal de Imagen Ampliada */
.image-modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.95);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1001;
  backdrop-filter: blur(15px);
  animation: overlayFadeIn 0.3s ease-out forwards;
}

.image-modal-content {
  position: relative;
  max-width: 70vw;
  max-height: 80vh;
  width: auto;
  height: auto;
  display: flex;
  justify-content: center;
  align-items: center;
  animation: imageZoomIn 0.4s ease-out forwards;
}

.enlarged-profile-picture {
  max-width: 100%;
  max-height: 100%;
  width: auto;
  height: auto;
  border-radius: 15px;
  border: 5px solid #ffd700;
  box-shadow: 0 0 40px rgba(255, 215, 0, 0.9);
  object-fit: contain;
}

.close-image-modal {
  position: absolute;
  top: -15px;
  right: -15px;
  background-color: rgba(0, 0, 0, 0.8);
  color: white;
  border: 2px solid #ffd700;
  border-radius: 50%;
  width: 45px;
  height: 45px;
  font-size: 1.6em;
  cursor: pointer;
  display: flex;
  justify-content: center;
  align-items: center;
  transition: background-color 0.3s ease, transform 0.3s ease, border-color 0.3s ease;
  box-shadow: 0 0 10px rgba(255, 215, 0, 0.5);
}

.close-image-modal:hover {
  background-color: #ffd700;
  color: #1a1a1a;
  transform: scale(1.1) rotate(90deg);
  border-color: #fff;
}

@keyframes imageZoomIn {
  from { transform: scale(0.6); opacity: 0; }
  to { transform: scale(1); opacity: 1; }
}

/* Detalles del perfil */
.profile-details {
  text-align: left;
  margin-bottom: 30px;
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  justify-content: space-between;
}

.detail-item {
  flex-basis: calc(50% - 10px);
  display: flex;
  flex-direction: column;
  padding: 12px 0;
  border-bottom: 1px dashed #3a3a3a;
  box-sizing: border-box;
}

.profile-details > .detail-item:nth-last-child(-n+2) {
  border-bottom: none;
}
.profile-details > .detail-item:last-child {
  border-bottom: none;
}

.detail-label {
  color: #bbbbbb;
  font-weight: 600;
  font-size: 1.08em;
  letter-spacing: 0.5px;
  margin-bottom: 5px;
}

.detail-value {
  color: #f8f8f8;
  font-size: 1.08em;
  line-height: 1.4;
  word-wrap: break-word;
}

.detail-item.description {
  flex-basis: 100%;
  border-bottom: none;
}
.detail-item.description .detail-value {
  text-align: left;
}

.description-text {
  background-color: #2a2a2a;
  border-radius: 10px;
  padding: 18px;
  line-height: 1.7;
  font-style: italic;
  color: #e0e0e0;
  width: 100%;
  box-shadow: inset 0 0 8px rgba(0,0,0,0.3);

  /* Propiedades para el control de longitud y desbordamiento */
  max-height: 150px;
  overflow-y: auto;
  
  /* Propiedad para cortar palabras muy largas */
  word-break: break-all;
  
  /* Estilo para la barra de desplazamiento */
  scrollbar-width: thin;
  scrollbar-color: #ffd700 #2a2a2a;
}

/* Personalización de la barra de desplazamiento para navegadores Webkit */
.description-text::-webkit-scrollbar {
  width: 8px;
}

.description-text::-webkit-scrollbar-thumb {
  background-color: #ffd700;
  border-radius: 10px;
  border: 2px solid #2a2a2a;
}

.description-text::-webkit-scrollbar-track {
  background-color: #2a2a2a;
}


.profile-actions {
  display: flex;
  justify-content: center;
  margin-top: 30px;
}

.action-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 14px 28px;
  border-radius: 10px;
  text-decoration: none;
  font-weight: 700;
  font-size: 1.15em;
  transition: all 0.3s ease;
  cursor: pointer;
  border: none;
  letter-spacing: 0.5px;
  width: 100%;
}

.update-button {
  background-color: #ffd700;
  color: #1a1a1a;
  box-shadow: 0 6px 18px rgba(255, 215, 0, 0.5);
}

.update-button:hover {
  background-color: #e6c200;
  transform: translateY(-4px) scale(1.02);
  box-shadow: 10px 25px rgba(255, 215, 0, 0.7);
}


/* --- Media Queries para Responsividad --- */
/* Dispositivos con un ancho máximo de 768px (tablets) */
@media (max-width: 768px) {
  .user-configuration-wrapper {
    padding: 20px;
  }

  .title {
    font-size: 2.2em;
    margin-bottom: 30px;
    letter-spacing: 2px;
  }

  .password-modal.dangerous-access {
    padding: 35px;
    gap: 15px;
    border-radius: 15px;
  }
  .modal-title.dangerous-title {
    font-size: 2em;
    letter-spacing: 1px;
  }
  .modal-text.dangerous-text {
    font-size: 1.1em;
  }
  .password-input.dangerous-input {
    padding: 15px;
    font-size: 1.1em;
    padding-right: 50px;
  }
  .modal-button {
    padding: 15px 25px;
    font-size: 1.2em;
  }

  .profile-card {
    padding: 25px;
  }

  .user-name {
    font-size: 1.8em;
  }

  .user-email {
    font-size: 1em;
  }

  .profile-picture {
    width: 100px;
    height: 100px;
  }

  .logout-button {
    top: 10px;
    right: 10px;
    padding: 8px 15px;
    font-size: 0.85em;
  }

  .detail-label, .detail-value {
    font-size: 1em;
  }

  .description-text {
    padding: 15px;
  }

  .profile-details {
    flex-direction: column;
    gap: 0;
  }

  .detail-item {
    flex-basis: auto;
    flex-direction: row;
    justify-content: space-between;
    border-bottom: 1px dashed #3a3a3a;
  }

  .detail-item:last-child {
    border-bottom: none;
  }
  
  .detail-item.description {
    flex-direction: column;
    justify-content: flex-start;
  }
}

/* Dispositivos con un ancho máximo de 480px (teléfonos móviles) */
@media (max-width: 480px) {
  .user-configuration-wrapper {
    padding: 15px;
  }
  .title {
    font-size: 1.8em;
    letter-spacing: 1px;
    text-align: center;
  }

  .password-modal.dangerous-access {
    padding: 20px;
    border-width: 2px;
    gap: 12px;
    border-radius: 10px;
  }
  .modal-title.dangerous-title {
    font-size: 1.5em;
    letter-spacing: 0;
  }
  .modal-title.dangerous-title i {
    font-size: 1.1em;
  }
  .modal-text.dangerous-text {
    font-size: 0.9em;
    margin-bottom: 15px;
  }
  .password-input.dangerous-input {
    padding: 12px;
    font-size: 0.9em;
    padding-right: 40px;
  }
  .toggle-password-button {
    right: 8px;
  }
  .modal-button {
    padding: 12px 15px;
    font-size: 1em;
  }

  .profile-card {
    padding: 20px;
    border-radius: 10px;
  }

  .profile-picture {
    width: 90px;
    height: 90px;
  }

  .user-name {
    font-size: 1.5em;
  }

  .user-email {
    font-size: 0.9em;
  }

  .detail-item {
    flex-direction: column;
    align-items: flex-start;
    padding: 8px 0;
  }
  .detail-label, .detail-value {
    width: 100%;
    text-align: left;
    font-size: 0.9em;
  }
  .detail-label {
    margin-bottom: 4px;
  }

  .detail-item.description {
    flex-direction: column;
  }

  .description-text {
    padding: 10px;
    font-size: 0.9em;
  }

  .action-button {
    font-size: 1em;
  }

  .logout-button {
    padding: 6px 12px;
    font-size: 0.75em;
  }
}
</style>