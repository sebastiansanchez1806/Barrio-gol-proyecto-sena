<template>
  <div class="crear-equipo-wrapper">
    <form @submit.prevent="confirmarCreacion" class="crear-equipo-form">
      <div class="contenedor-boton-volver">
        <button @click="volver" class="btn-volver" type="button">
          <span class="arrow">←</span> Volver
        </button>
      </div>

      <div class="form-title">
        <h1>CREA TU EQUIPO</h1>
        <p class="subtitle">¡Forma tu equipo de Barrio Gol! 🥇⚽</p>
      </div>

      <div class="form-content">
        <!-- Columna Izquierda: Preview del Equipo -->
        <div class="preview-section">
          <div class="team-card">
            <div class="logo-container">
              <div v-if="logoPreview" class="logo-preview-main">
                <img :src="logoPreview" alt="Logo del equipo">
                <div class="logo-shine"></div>
              </div>
              <div v-else class="logo-placeholder">
                <span class="icon">🏆</span>
                <p>Logo del Equipo</p>
              </div>
            </div>
            
            <div class="team-info-preview">
              <h2 class="team-name-preview">{{ nombreteam || 'Nombre del Equipo' }}</h2>
              <p class="team-description-preview">{{ Descripcion || 'Descripción del equipo...' }}</p>
              <div class="team-meta">
                <div class="meta-item">
                  <span class="icon">👑</span>
                  <span>{{ capitanteam || 'Capitán' }}</span>
                </div>
                <div class="meta-item">
                  <span class="icon">📍</span>
                  <span>{{ location || 'Ciudad' }}</span>
                </div>
              </div>
            </div>
            <div class="card-glow"></div>
          </div>

          <div class="upload-section">
            <label class="logo-upload-label">
              <input type="file" @change="onFileChange" accept="image/jpeg, image/png" />
              <div class="upload-content">
                <span class="upload-icon">📸</span>
                <span class="upload-text">{{ logoTeam?.name || 'Seleccionar Logo' }}</span>
              </div>
            </label>
          </div>
        </div>

        <!-- Columna Derecha: Formulario -->
        <div class="form-section">
          <div class="input-group">
            <label for="nombreteam">
              <span class="label-icon">⚽</span>
              Nombre del Equipo
            </label>
            <input 
              v-model="nombreteam" 
              id="nombreteam" 
              type="text" 
              placeholder="Los Cracks del Barrio" 
              required 
              maxlength="50"
            />
            <div class="char-count">{{ nombreteam.length }} / 50</div>
          </div>

          <div class="input-group">
            <label for="descripcion">
              <span class="label-icon">📝</span>
              Descripción
            </label>
            <textarea 
              v-model="Descripcion" 
              id="descripcion" 
              placeholder="Cuéntanos sobre tu equipo..." 
              required 
              maxlength="150"
              @input="adjustTextareaHeight"
              rows="3"
            ></textarea>
            <div class="char-count">{{ Descripcion.length }} / 150</div>
          </div>

          <div class="input-group">
            <label for="capitan">
              <span class="label-icon">👑</span>
              Capitán del Equipo
            </label>
            <input 
              v-model="capitanteam" 
              id="capitan" 
              type="text" 
              readonly 
              required 
              placeholder="Tu nombre"
            />
          </div>

          <input v-model="documento_cap" type="hidden" />

          <div class="input-group">
            <label for="location">
              <span class="label-icon">📍</span>
              Ciudad del Equipo
            </label>
            <input 
              v-model="location" 
              id="location" 
              type="text" 
              placeholder="Bogotá, Medellín, Cali..." 
              required 
              maxlength="35"
            />
            <div class="char-count">{{ location.length }} / 35</div>
          </div>

          <div class="input-group">
            <label for="requisitos">
              <span class="label-icon">📋</span>
              Requisitos para Unirse
            </label>
            <textarea 
              v-model="requisitos_join" 
              id="requisitos" 
              placeholder="Ejemplo: Tener pasión por el fútbol, compromiso con los entrenamientos..." 
              required 
              maxlength="1000"
              @input="adjustTextareaHeight"
              rows="4"
            ></textarea>
            <div class="char-count">{{ requisitos_join.length }} / 1000</div>
          </div>

          <button class="boton-crear" type="submit">
            <span class="btn-icon">🏆</span>
            <span>Crear Equipo</span>
            <span class="btn-shine"></span>
          </button>
        </div>
      </div>
    </form>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, nextTick } from 'vue';
import axios from 'axios';
import Swal from 'sweetalert2';
<<<<<<< HEAD:Frond-end/Barrio/src/components/crearequipo_form.vue
=======
import Headerapp from '../layout/Headerapp.vue';
import headermobile from '../layout/headermobile.vue';
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/equipos/crearequipo_form.vue
import router from '@/rutas/rutas';
import { useUsuarios } from '@/stores/usuario';

const nombreteam = ref('');
const Descripcion = ref('');
const capitanteam = ref('');
const requisitos_join = ref('');
const location = ref('');
const logoTeam = ref(null);
const documento_cap = ref('');
const movistore = useUsuarios();
const logoPreview = ref('');
const id_team = ref('');

onMounted(() => {
  const datosusuario = movistore.usuario.nombreUsuario;
  const document_cap = movistore.usuario.documento;
  
  if (datosusuario && document_cap) {
    capitanteam.value = movistore.usuario.nombreUsuario; 
    documento_cap.value = movistore.usuario.documento;
  }

  // Fondo animado con estrellas doradas y plateadas
  document.body.style.background = `
    radial-gradient(ellipse at 20% 30%, rgba(218, 165, 32, 0.08) 0%, transparent 50%),
    radial-gradient(ellipse at 80% 70%, rgba(192, 192, 192, 0.05) 0%, transparent 40%),
    linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 50%, #0f0f0f 100%)
  `;
  
  const spaceContainer = document.createElement('div');
  spaceContainer.style.cssText = `
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 0;
  `;
  
  // Estrellas doradas
  for (let i = 0; i < 30; i++) {
    const star = document.createElement('div');
    const size = Math.random() * 2.5 + 0.8;
    const x = Math.random() * 100;
    const y = Math.random() * 100;
    const delay = Math.random() * 3;
    const duration = Math.random() * 2 + 2;
    
    star.style.cssText = `
      position: absolute;
      left: ${x}%;
      top: ${y}%;
      width: ${size}px;
      height: ${size}px;
      background: radial-gradient(circle, rgba(218, 165, 32, 0.8) 0%, transparent 70%);
      border-radius: 50%;
      box-shadow: 0 0 ${size * 3}px rgba(218, 165, 32, 0.4);
      animation: twinkle ${duration}s ease-in-out infinite;
      animation-delay: ${delay}s;
    `;
    spaceContainer.appendChild(star);
  }
  
  // Estrellas plateadas
  for (let i = 0; i < 20; i++) {
    const star = document.createElement('div');
    const size = Math.random() * 1.5 + 0.5;
    const x = Math.random() * 100;
    const y = Math.random() * 100;
    const delay = Math.random() * 4;
    const duration = Math.random() * 3 + 3;
    
    star.style.cssText = `
      position: absolute;
      left: ${x}%;
      top: ${y}%;
      width: ${size}px;
      height: ${size}px;
      background: radial-gradient(circle, rgba(192, 192, 192, 0.6) 0%, transparent 70%);
      border-radius: 50%;
      animation: twinkle ${duration}s ease-in-out infinite;
      animation-delay: ${delay}s;
    `;
    spaceContainer.appendChild(star);
  }
  
  if (!document.getElementById('spaceStyle')) {
    const style = document.createElement('style');
    style.id = 'spaceStyle';
    style.textContent = `
      @keyframes twinkle {
        0%, 100% { opacity: 0.2; transform: scale(1); }
        50% { opacity: 1; transform: scale(1.4); }
      }
    `;
    document.head.appendChild(style);
  }
  
  document.body.appendChild(spaceContainer);
  spaceContainer.id = 'spaceEffect';
});

onUnmounted(() => {
  document.body.style.background = "";
  const container = document.getElementById('spaceEffect');
  const style = document.getElementById('spaceStyle');
  if (container) container.remove();
  if (style) style.remove();
});

const onFileChange = (event) => {
  const file = event.target.files[0];
  if (file) {
    logoTeam.value = file;
    logoPreview.value = URL.createObjectURL(file);
  } else {
    logoTeam.value = null;
    logoPreview.value = '';
  }
};

const volver = () => {
  router.go(-1);
};

const adjustTextareaHeight = (event) => {
  const textarea = event.target;
  textarea.style.height = 'auto';
  nextTick(() => {
    textarea.style.height = `${textarea.scrollHeight}px`;
  });
};

const confirmarCreacion = () => {
  if (!nombreteam.value || !Descripcion.value || !requisitos_join.value || !location.value) {
    Swal.fire({
      icon: 'error',
      title: 'Error',
      text: 'Por favor, completa todos los campos antes de crear el equipo.',
      confirmButtonColor: '#B8860B',
      background: '#2c2c2c',
      color: '#fff',
    });
    return;
  }

  if (!logoTeam.value) {
    Swal.fire({
      icon: 'error',
      title: 'Logo Requerido',
      text: 'Por favor, selecciona un logo para tu equipo.',
      confirmButtonColor: '#B8860B',
      background: '#2c2c2c',
      color: '#fff',
    });
    return;
  }

  Swal.fire({
    title: '¿Estás seguro?',
    html: `¿Estás seguro de crear el equipo **${nombreteam.value}**? <br/> ¡Serás el capitán!`,
    icon: 'question',
    showCancelButton: true,
    confirmButtonText: 'Sí, crear equipo',
    cancelButtonText: 'No, cancelar',
    confirmButtonColor: '#B8860B',
    cancelButtonColor: '#d33',
    background: '#2c2c2c',
    color: '#fff',
    customClass: {
      title: 'swal-title',
      content: 'swal-text',
      confirmButton: 'swal-button-confirm',
      cancelButton: 'swal-button-cancel'
    }
  }).then((result) => {
    if (result.isConfirmed) {
      Insertar_team();
    }
  });
};

const Insertar_team = async () => {
  const formData = new FormData();
  formData.append('nombreteam', nombreteam.value);
  formData.append('Descripcion', Descripcion.value);
  formData.append('requisitos_join', requisitos_join.value);
  formData.append('location', location.value);
  formData.append('documento_cap', documento_cap.value);
  formData.append('capitanteam', capitanteam.value);

  if (logoTeam.value) {
    formData.append('logoteam', logoTeam.value);
  }

  try {
    const insertar = await axios.post('http://localhost:8000/Teams', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });

    if (insertar.status === 200) {
      movistore.setUsuario({
        ...movistore.usuario,
        equipo_tiene: insertar.data.Id_team,
        esLider: true,
      });

      Swal.fire({
        timer: 2000,
        icon: 'success',
        title: '¡Equipo Creado!',
        text: 'Tu equipo se ha creado exitosamente. ¡A jugar! 🎉',
        confirmButtonColor: '#B8860B',
        background: '#2c2c2c',
        color: '#fff',
      });
      router.push('/equipos');
    }
  } catch (error) {
    console.error('Error completo:', error);
    console.error('Respuesta del servidor:', error.response?.data);
    
    if (error.response && error.response.status === 409) {
      Swal.fire({
        icon: 'warning',
        title: 'Error de Creación',
        text: '¡Ya eres el capitán de un equipo! No puedes crear otro.',
        confirmButtonColor: '#B8860B',
        background: '#2c2c2c',
        color: '#fff',
      });
    } else {
      const errorMessage = error.response?.data?.detail || 'Ocurrió un error al crear el equipo. Inténtalo de nuevo.';
      Swal.fire({
        icon: 'error',
        title: 'Error',
        text: errorMessage,
        confirmButtonColor: '#B8860B',
        background: '#2c2c2c',
        color: '#fff',
      });
    }
  }
};
</script>

<style scoped>
* {
  box-sizing: border-box;
}

.crear-equipo-wrapper {
  min-height: 100vh;
  padding: 2rem;
  position: relative;
  overflow-x: hidden;
}

.crear-equipo-form {
  max-width: 1400px;
  margin: 0 auto;
  position: relative;
  z-index: 1;
  animation: fadeIn 0.6s ease-out;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.contenedor-boton-volver {
  margin-bottom: 2rem;
}

.btn-volver {
  background: linear-gradient(135deg, rgba(184, 134, 11, 0.1), rgba(255, 215, 0, 0.05));
  border: 2px solid rgba(184, 134, 11, 0.6);
  color: #B8860B;
  padding: 0.85rem 1.75rem;
  border-radius: 14px;
  font-size: 1rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  display: flex;
  align-items: center;
  gap: 0.6rem;
  position: relative;
  overflow: hidden;
}

.btn-volver::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: 0;
  height: 0;
  border-radius: 50%;
  background: rgba(184, 134, 11, 0.15);
  transform: translate(-50%, -50%);
  transition: width 0.6s, height 0.6s;
}

.btn-volver:hover::before {
  width: 300px;
  height: 300px;
}

.btn-volver:hover {
  background: linear-gradient(135deg, #B8860B, #DAA520);
  color: #000;
  transform: translateX(-8px);
  box-shadow: 0 8px 25px rgba(184, 134, 11, 0.3);
  border-color: #B8860B;
}

.arrow {
  font-size: 1.3rem;
  transition: transform 0.4s ease;
  position: relative;
  z-index: 1;
}

.btn-volver:hover .arrow {
  transform: translateX(-5px);
}

.form-title {
  text-align: center;
  margin-bottom: 3.5rem;
  animation: slideDown 0.7s ease-out;
}

@keyframes slideDown {
  from {
    opacity: 0;
    transform: translateY(-40px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.form-title h1 {
  font-size: 4rem;
  font-weight: 900;
  background: linear-gradient(135deg, #B8860B 0%, #DAA520 50%, #B8860B 100%);
  background-size: 200% auto;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin: 0;
  letter-spacing: 3px;
  text-transform: uppercase;
  animation: shimmer 4s linear infinite;
  filter: drop-shadow(0 0 15px rgba(184, 134, 11, 0.3));
}

@keyframes shimmer {
  0% { background-position: 0% center; }
  100% { background-position: 200% center; }
}

.subtitle {
  color: #999;
  font-size: 1.3rem;
  margin-top: 0.75rem;
  font-weight: 600;
  animation: fadeIn 1s ease-out 0.3s both;
}

.form-content {
  display: grid;
  grid-template-columns: 1fr 1.3fr;
  gap: 3.5rem;
  animation: fadeInUp 0.8s ease-out 0.3s both;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(40px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Preview Section */
.preview-section {
  display: flex;
  flex-direction: column;
  gap: 2rem;
  position: sticky;
  top: 2rem;
  height: fit-content;
}

.team-card {
  background: linear-gradient(145deg, rgba(30, 30, 30, 0.95), rgba(40, 40, 40, 0.9));
  border-radius: 28px;
  padding: 3rem;
  border: 3px solid rgba(184, 134, 11, 0.3);
  box-shadow: 
    0 15px 50px rgba(0, 0, 0, 0.6),
    inset 0 1px 0 rgba(255, 255, 255, 0.1);
  transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
  backdrop-filter: blur(10px);
  width: 100%;
  max-width: 100%;
}

.team-card::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle, rgba(184, 134, 11, 0.1) 0%, transparent 70%);
  animation: rotate 20s linear infinite;
}

@keyframes rotate {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

.card-glow {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: radial-gradient(circle at 50% 50%, rgba(255, 215, 0, 0.1) 0%, transparent 70%);
  opacity: 0;
  transition: opacity 0.5s;
  pointer-events: none;
}

.team-card:hover {
  transform: translateY(-8px) scale(1.02);
  border-color: rgba(255, 215, 0, 0.6);
  box-shadow: 
    0 25px 70px rgba(184, 134, 11, 0.3),
    0 0 60px rgba(255, 215, 0, 0.2),
    inset 0 1px 0 rgba(255, 255, 255, 0.2);
}

.team-card:hover .card-glow {
  opacity: 1;
}

.logo-container {
  display: flex;
  justify-content: center;
  margin-bottom: 2.5rem;
  position: relative;
  z-index: 1;
}

.logo-preview-main {
  width: 200px;
  height: 200px;
  border-radius: 50%;
  overflow: hidden;
  border: 5px solid #B8860B;
  box-shadow: 
    0 0 40px rgba(184, 134, 11, 0.5),
    0 0 80px rgba(255, 215, 0, 0.3),
    inset 0 0 20px rgba(0, 0, 0, 0.5);
  animation: logoAppear 0.6s cubic-bezier(0.68, -0.55, 0.265, 1.55);
  position: relative;
}

@keyframes logoAppear {
  from {
    transform: scale(0) rotate(-180deg);
    opacity: 0;
  }
  to {
    transform: scale(1) rotate(0deg);
    opacity: 1;
  }
}

.logo-preview-main img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s ease;
}

.logo-preview-main:hover img {
  transform: scale(1.1) rotate(5deg);
}

.logo-shine {
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: linear-gradient(45deg, transparent 30%, rgba(255, 255, 255, 0.3) 50%, transparent 70%);
  animation: shine 3s infinite;
}

@keyframes shine {
  0% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
  100% { transform: translateX(100%) translateY(100%) rotate(45deg); }
}

.logo-placeholder {
  width: 200px;
  height: 200px;
  border-radius: 50%;
  background: linear-gradient(135deg, rgba(184, 134, 11, 0.15), rgba(255, 215, 0, 0.1));
  border: 4px dashed rgba(184, 134, 11, 0.5);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 0.75rem;
  transition: all 0.4s ease;
  position: relative;
  overflow: hidden;
}

.logo-placeholder::before {
  content: '';
  position: absolute;
  width: 100%;
  height: 100%;
  background: radial-gradient(circle, rgba(255, 215, 0, 0.1) 0%, transparent 70%);
  animation: pulse 2s ease-in-out infinite;
}

@keyframes pulse {
  0%, 100% { transform: scale(1); opacity: 0.5; }
  50% { transform: scale(1.1); opacity: 1; }
}

.logo-placeholder:hover {
  border-color: #FFD700;
  background: linear-gradient(135deg, rgba(184, 134, 11, 0.25), rgba(255, 215, 0, 0.2));
  transform: scale(1.05);
}

.logo-placeholder .icon {
  font-size: 5rem;
  filter: drop-shadow(0 4px 8px rgba(184, 134, 11, 0.4));
  animation: bounce 2s ease-in-out infinite;
}

@keyframes bounce {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-10px); }
}

.logo-placeholder p {
  color: #B8860B;
  font-weight: 700;
  font-size: 1rem;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.team-info-preview {
  text-align: center;
  position: relative;
  z-index: 1;
  width: 100%;
  max-width: 100%;
  overflow: hidden;
}

.team-name-preview {
  font-size: 1.8rem;
  font-weight: 900;
  background: linear-gradient(135deg, #FFD700, #FFA500);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin: 0 0 1.5rem 0;
  text-transform: uppercase;
  letter-spacing: 1px;
  filter: drop-shadow(0 4px 12px rgba(255, 215, 0, 0.3));
  min-height: 60px;
  max-height: 110px;
  overflow: hidden;
  word-wrap: break-word;
  word-break: break-word;
  overflow-wrap: break-word;
  hyphens: auto;
  display: -webkit-box;
  -webkit-line-clamp: 4;
  -webkit-box-orient: vertical;
  width: 100%;
  max-width: 100%;
  line-height: 1.3;
  padding: 0 0.25rem;
}

.team-description-preview {
  color: #ddd;
  font-size: 1.05rem;
  line-height: 1.6;
  margin-bottom: 2rem;
  height: 105px;
  overflow: hidden;
  word-wrap: break-word;
  word-break: break-word;
  overflow-wrap: break-word;
  hyphens: auto;
  display: -webkit-box;
  -webkit-line-clamp: 4;
  -webkit-box-orient: vertical;
  padding: 0 0.5rem;
  width: 100%;
  max-width: 100%;
}

.team-meta {
  display: flex;
  justify-content: center;
  gap: 2.5rem;
  padding-top: 2rem;
  border-top: 2px solid rgba(184, 134, 11, 0.3);
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  color: #FFD700;
  font-weight: 700;
  font-size: 1rem;
  transition: all 0.3s ease;
  padding: 0.5rem 1rem;
  border-radius: 12px;
  background: rgba(184, 134, 11, 0.1);
}

.meta-item:hover {
  transform: translateY(-3px);
  background: rgba(184, 134, 11, 0.2);
  box-shadow: 0 5px 15px rgba(184, 134, 11, 0.3);
}

.meta-item .icon {
  font-size: 1.5rem;
  filter: drop-shadow(0 2px 4px rgba(255, 215, 0, 0.3));
  flex-shrink: 0;
}

.meta-item span:last-child {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  max-width: 150px;
}

/* Upload Section */
.upload-section {
  width: 100%;
}

.logo-upload-label {
  display: block;
  cursor: pointer;
}

.logo-upload-label input[type="file"] {
  display: none;
}

.upload-content {
  background: linear-gradient(135deg, rgba(184, 134, 11, 0.15), rgba(255, 215, 0, 0.08));
  border: 3px dashed rgba(184, 134, 11, 0.5);
  border-radius: 20px;
  padding: 2rem;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1.25rem;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
}

.upload-content::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: 0;
  height: 0;
  border-radius: 50%;
  background: rgba(255, 215, 0, 0.2);
  transform: translate(-50%, -50%);
  transition: width 0.6s, height 0.6s;
}

.upload-content:hover::before {
  width: 400px;
  height: 400px;
}

.upload-content:hover {
  background: linear-gradient(135deg, rgba(184, 134, 11, 0.25), rgba(255, 215, 0, 0.15));
  border-color: #FFD700;
  transform: translateY(-4px);
  box-shadow: 0 10px 30px rgba(184, 134, 11, 0.3);
}

.upload-icon {
  font-size: 2.5rem;
  position: relative;
  z-index: 1;
  animation: float 3s ease-in-out infinite;
}

@keyframes float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-8px); }
}

.upload-text {
  color: #FFD700;
  font-weight: 700;
  font-size: 1.1rem;
  position: relative;
  z-index: 1;
  text-transform: uppercase;
  letter-spacing: 1px;
}

/* Form Section */
.form-section {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.input-group {
  display: flex;
  flex-direction: column;
  gap: 0.7rem;
  animation: slideInRight 0.6s ease-out;
  animation-fill-mode: both;
}

@keyframes slideInRight {
  from {
    opacity: 0;
    transform: translateX(40px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

.input-group:nth-child(1) { animation-delay: 0.1s; }
.input-group:nth-child(2) { animation-delay: 0.2s; }
.input-group:nth-child(3) { animation-delay: 0.3s; }
.input-group:nth-child(4) { animation-delay: 0.4s; }
.input-group:nth-child(5) { animation-delay: 0.5s; }

.input-group label {
  color: #DAA520;
  font-weight: 800;
  font-size: 1.05rem;
  display: flex;
  align-items: center;
  gap: 0.6rem;
  text-transform: uppercase;
  letter-spacing: 1px;
  filter: drop-shadow(0 2px 4px rgba(184, 134, 11, 0.2));
}

.label-icon {
  font-size: 1.5rem;
}

.input-group input,
.input-group textarea {
  background: linear-gradient(145deg, rgba(255, 255, 255, 0.03), rgba(255, 255, 255, 0.08));
  border: 2px solid rgba(184, 134, 11, 0.4);
  border-radius: 14px;
  padding: 1.15rem 1.5rem;
  color: #fff;
  font-size: 1.05rem;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  font-family: inherit;
  resize: none;
  box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.3);
}

.input-group input:focus,
.input-group textarea:focus {
  outline: none;
  border-color: #B8860B;
  background: linear-gradient(145deg, rgba(255, 255, 255, 0.08), rgba(255, 255, 255, 0.12));
  box-shadow: 
    0 0 25px rgba(184, 134, 11, 0.25),
    inset 0 2px 4px rgba(0, 0, 0, 0.2);
  transform: translateY(-3px);
}

.input-group input::placeholder,
.input-group textarea::placeholder {
  color: rgba(255, 255, 255, 0.35);
  font-weight: 500;
}

.input-group input[readonly] {
  background: linear-gradient(145deg, rgba(184, 134, 11, 0.08), rgba(184, 134, 11, 0.12));
  cursor: not-allowed;
  border-color: rgba(184, 134, 11, 0.3);
  color: #DAA520;
  font-weight: 600;
}

.char-count {
  font-size: 0.9rem;
  color: #888;
  text-align: right;
  font-weight: 600;
  transition: color 0.3s;
}

.input-group input:focus ~ .char-count,
.input-group textarea:focus ~ .char-count {
  color: #B8860B;
}

.boton-crear {
  background: linear-gradient(135deg, #B8860B 0%, #FFD700 50%, #B8860B 100%);
  background-size: 200% auto;
  border: none;
  color: #000;
  padding: 1.5rem 2.5rem;
  border-radius: 18px;
  font-size: 1.3rem;
  font-weight: 900;
  cursor: pointer;
  margin-top: 1.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1rem;
  text-transform: uppercase;
  letter-spacing: 2px;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 
    0 10px 30px rgba(184, 134, 11, 0.5),
    0 0 60px rgba(255, 215, 0, 0.3);
  position: relative;
  overflow: hidden;
  animation: buttonPulse 2.5s ease-in-out infinite;
}

@keyframes buttonPulse {
  0%, 100% {
    box-shadow: 
      0 10px 30px rgba(184, 134, 11, 0.5),
      0 0 60px rgba(255, 215, 0, 0.3);
  }
  50% {
    box-shadow: 
      0 15px 45px rgba(184, 134, 11, 0.7),
      0 0 80px rgba(255, 215, 0, 0.5);
  }
}

.btn-shine {
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: linear-gradient(45deg, transparent 30%, rgba(255, 255, 255, 0.4) 50%, transparent 70%);
  transform: rotate(45deg);
  animation: btnShine 3s infinite;
}

@keyframes btnShine {
  0% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
  100% { transform: translateX(100%) translateY(100%) rotate(45deg); }
}

.boton-crear:hover {
  transform: translateY(-5px) scale(1.05);
  box-shadow: 
    0 20px 50px rgba(255, 215, 0, 0.7),
    0 0 100px rgba(255, 215, 0, 0.5);
  background-position: 100% center;
}

.boton-crear:active {
  transform: translateY(-2px) scale(1.02);
}

.btn-icon {
  font-size: 1.8rem;
  filter: drop-shadow(0 2px 4px rgba(0, 0, 0, 0.3));
  animation: iconRotate 4s linear infinite;
}

@keyframes iconRotate {
  0%, 90%, 100% { transform: rotate(0deg); }
  95% { transform: rotate(20deg); }
}

/* Responsive */
@media (max-width: 1200px) {
  .form-content {
    grid-template-columns: 1fr;
    gap: 2.5rem;
  }

  .preview-section {
    position: relative;
    top: 0;
  }

  .form-title h1 {
    font-size: 3rem;
  }

  .team-card {
    padding: 2.5rem;
  }
}

@media (max-width: 768px) {
  .crear-equipo-wrapper {
    padding: 1rem;
  }

  .form-title h1 {
    font-size: 2rem;
    letter-spacing: 1px;
  }

  .subtitle {
    font-size: 1rem;
  }

  .team-card {
    padding: 2rem 1.5rem;
  }

  .team-name-preview {
    font-size: 1.2rem;
    height: 50px;
    letter-spacing: 0.8px;
    -webkit-line-clamp: 3;
    line-height: 1.35;
    min-height: 50px;
    max-height: 75px;
  }

  .team-description-preview {
    font-size: 0.9rem;
    height: 85px;
    line-height: 1.5;
    -webkit-line-clamp: 4;
    padding: 0;
  }

  .logo-preview-main,
  .logo-placeholder {
    width: 140px;
    height: 140px;
    border-width: 4px;
  }

  .logo-placeholder .icon {
    font-size: 3.5rem;
  }

  .team-meta {
    flex-direction: row;
    flex-wrap: wrap;
    gap: 0.75rem;
    justify-content: center;
  }

  .meta-item {
    font-size: 0.85rem;
    padding: 0.4rem 0.75rem;
    flex: 0 1 auto;
    max-width: 48%;
  }

  .meta-item .icon {
    font-size: 1.2rem;
  }

  .meta-item span:last-child {
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .boton-crear {
    font-size: 1.05rem;
    padding: 1.2rem 1.8rem;
  }

  .btn-icon {
    font-size: 1.4rem;
  }

  .form-content {
    gap: 2rem;
  }

  .input-group {
    gap: 0.6rem;
  }

  .input-group label {
    font-size: 0.95rem;
  }

  .label-icon {
    font-size: 1.3rem;
  }

  .input-group input,
  .input-group textarea {
    padding: 1rem 1.25rem;
    font-size: 1rem;
  }

  .upload-content {
    padding: 1.5rem;
  }

  .upload-icon {
    font-size: 2rem;
  }

  .upload-text {
    font-size: 1rem;
  }
}

@media (max-width: 480px) {
  .crear-equipo-wrapper {
    padding: 0.75rem;
    overflow-x: hidden;
  }

  .contenedor-boton-volver {
    margin-bottom: 1.5rem;
  }

  .btn-volver {
    padding: 0.7rem 1.25rem;
    font-size: 0.9rem;
  }

  .arrow {
    font-size: 1.1rem;
  }

  .form-title {
    margin-bottom: 2rem;
  }

  .form-title h1 {
    font-size: 1.5rem;
    letter-spacing: 0.5px;
  }

  .subtitle {
    font-size: 0.85rem;
  }

  .team-card {
    padding: 1.5rem 1rem;
    border-radius: 20px;
    border-width: 2px;
  }

  .logo-container {
    margin-bottom: 1.5rem;
  }

  .logo-preview-main,
  .logo-placeholder {
    width: 110px;
    height: 110px;
    border-width: 3px;
  }

  .logo-placeholder .icon {
    font-size: 2.8rem;
  }

  .logo-placeholder p {
    font-size: 0.8rem;
  }

  .team-name-preview {
    font-size: 1rem;
    height: 46px;
    margin-bottom: 1rem;
    letter-spacing: 0.4px;
    line-height: 1.4;
    -webkit-line-clamp: 3;
    padding: 0 0.25rem;
    min-height: 46px;
    max-height: 64px;
  }

  .team-description-preview {
    font-size: 0.82rem;
    height: 72px;
    line-height: 1.45;
    margin-bottom: 1.5rem;
    -webkit-line-clamp: 4;
    padding: 0;
  }

  .team-meta {
    padding-top: 1.5rem;
    gap: 0.5rem;
    flex-direction: column;
  }

  .meta-item {
    font-size: 0.8rem;
    padding: 0.35rem 0.7rem;
    max-width: 100%;
    width: 100%;
    justify-content: center;
  }

  .meta-item .icon {
    font-size: 1.1rem;
  }

  .meta-item span:last-child {
    max-width: 150px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .upload-section {
    margin-top: 0.5rem;
  }

  .upload-content {
    padding: 1.25rem 1rem;
    border-width: 2px;
    border-radius: 16px;
    flex-direction: column;
    gap: 0.5rem;
  }

  .upload-icon {
    font-size: 1.8rem;
  }

  .upload-text {
    font-size: 0.85rem;
    text-align: center;
    word-break: break-all;
    max-width: 100%;
  }

  .form-section {
    gap: 1.5rem;
  }

  .input-group {
    gap: 0.5rem;
  }

  .input-group label {
    font-size: 0.88rem;
  }

  .label-icon {
    font-size: 1.2rem;
  }

  .input-group input,
  .input-group textarea {
    padding: 0.9rem 1.1rem;
    font-size: 0.95rem;
    border-radius: 12px;
  }

  .char-count {
    font-size: 0.78rem;
  }

  .boton-crear {
    font-size: 0.95rem;
    padding: 1.05rem 1.4rem;
    margin-top: 1rem;
    gap: 0.7rem;
    border-radius: 14px;
  }

  .btn-icon {
    font-size: 1.3rem;
  }

  .form-content {
    gap: 1.5rem;
  }
}

@media (max-width: 390px) {
  .crear-equipo-wrapper {
    padding: 0.5rem;
  }

  .form-title h1 {
    font-size: 1.35rem;
  }

  .subtitle {
    font-size: 0.8rem;
  }

  .team-card {
    padding: 1.25rem 0.85rem;
  }

  .logo-preview-main,
  .logo-placeholder {
    width: 100px;
    height: 100px;
  }

  .logo-placeholder .icon {
    font-size: 2.5rem;
  }

  .logo-placeholder p {
    font-size: 0.75rem;
  }

  .team-name-preview {
    font-size: 0.92rem;
    height: 42px;
    line-height: 1.35;
    -webkit-line-clamp: 3;
    min-height: 42px;
    max-height: 58px;
  }

  .team-description-preview {
    font-size: 0.78rem;
    height: 68px;
    line-height: 1.4;
    -webkit-line-clamp: 4;
  }

  .meta-item {
    font-size: 0.75rem;
    padding: 0.3rem 0.6rem;
  }

  .meta-item span:last-child {
    max-width: 120px;
  }

  .input-group input,
  .input-group textarea {
    padding: 0.85rem 1rem;
    font-size: 0.9rem;
  }

  .input-group label {
    font-size: 0.85rem;
  }

  .boton-crear {
    font-size: 0.9rem;
    padding: 1rem 1.25rem;
  }

  .btn-icon {
    font-size: 1.2rem;
  }
}

@media (max-width: 360px) {
  .crear-equipo-wrapper {
    padding: 0.4rem;
  }

  .form-title h1 {
    font-size: 1.25rem;
  }

  .subtitle {
    font-size: 0.75rem;
  }

  .team-card {
    padding: 1.1rem 0.75rem;
  }

  .logo-preview-main,
  .logo-placeholder {
    width: 90px;
    height: 90px;
  }

  .logo-placeholder .icon {
    font-size: 2.2rem;
  }

  .logo-placeholder p {
    font-size: 0.7rem;
  }

  .team-name-preview {
    font-size: 0.85rem;
    height: 40px;
    line-height: 1.3;
    -webkit-line-clamp: 3;
    letter-spacing: 0.3px;
    min-height: 40px;
    max-height: 54px;
  }

  .team-description-preview {
    font-size: 0.75rem;
    height: 64px;
    line-height: 1.35;
    -webkit-line-clamp: 4;
  }

  .meta-item {
    font-size: 0.72rem;
    padding: 0.28rem 0.55rem;
  }

  .meta-item .icon {
    font-size: 1rem;
  }

  .meta-item span:last-child {
    max-width: 100px;
  }

  .input-group input,
  .input-group textarea {
    padding: 0.8rem 0.95rem;
    font-size: 0.88rem;
  }

  .input-group label {
    font-size: 0.82rem;
  }

  .label-icon {
    font-size: 1.1rem;
  }

  .boton-crear {
    font-size: 0.88rem;
    padding: 0.95rem 1.15rem;
  }

  .btn-icon {
    font-size: 1.15rem;
  }

  .btn-volver {
    padding: 0.65rem 1.1rem;
    font-size: 0.85rem;
  }

  .char-count {
    font-size: 0.72rem;
  }

  .upload-text {
    font-size: 0.8rem;
  }

  .upload-icon {
    font-size: 1.6rem;
  }
}
</style>