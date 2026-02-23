<template>
  <div class="player-profile-wrapper">
    <header>
      <div class="d-none d-md-block">
        <headerapp></headerapp>
      </div>
      <div class="d-block d-md-none">
        <headermobile></headermobile>
      </div>
    </header>

    <main class="profile-main-content">
      <h1 class="section-title" data-text="PERFIL DE JUGADOR">PERFIL DE JUGADOR</h1>

      <section class="profile-card-container" v-if="isUserLoaded">
        <div class="card-actions-top-outside">
          <router-link class="action-button config-button" to="/actualizar_perfil">
            <i class="fas fa-cog"></i> Configuración
          </router-link>
          <router-link class="action-button team-button" to="/equipos">
            <img class="clan-icon" src="@/assets/iconos header/clan.gif" alt="Icono de Clan" />
            Equipo
          </router-link>
        </div>

        <div class="player-card-flip-wrapper" :class="{ 'flipped': isFlipped }">
          <div class="player-card" @click="toggleFlip">
            <div class="card-face front-face">
              <div class="card-top-banner">
                <span class="team-name">BARRIO GOL</span>
                <span class="player-rank">LEGENDARIO</span>
              </div>

              <div class="player-photo-container">
                <img :src="url" alt="Foto de perfil del jugador" class="player-photo" />
                <div class="player-photo-position-overlay">{{ documento.slice(-2) }}</div>
              </div>

              <h2 class="player-name">{{ nombreFormateado }}</h2>
              <p class="player-tagline">JUGADOR DE BARRIO GOL</p>

              <div class="player-position-plate">
                <span class="plate-label">POSICIÓN</span>
                <span class="plate-value">{{ posicion }}</span>
              </div>
            </div>

            <div class="card-face back-face">
              <div class="card-back-header">
                <h3 class="back-title">Detalles del Jugador</h3>
                <img :src="url" alt="Foto de perfil" class="player-photo-small" />
              </div>

              <div class="back-details-grid">
                <div class="detail-item-back">
                  <span class="detail-label-back">ID:</span>
                  <span class="detail-value-back">{{ documento }}</span>
                </div>
                <div class="detail-item-back">
                  <span class="detail-label-back">Ciudad:</span>
                  <span class="detail-value-back">{{ ciudad }}</span>
                </div>
                <div class="detail-item-back">
                  <span class="detail-label-back">Edad:</span>
                  <span class="detail-value-back">{{ edad }}</span>
                </div>
                <div class="detail-item-back">
                  <span class="detail-label-back">Posición:</span>
                  <span class="detail-value-back">{{ posicion }}</span>
                </div>
              </div>

              <div class="player-description-box-back">
                <p class="description-heading-back">Descripción:</p>
                <div class="description-text-scroll">
                  <p class="description-text-back">{{ descripcion }}</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <article class="videos-section">
        <div class="video-container">
          <videos_de_usuario></videos_de_usuario>
        </div>
      </article>
    </main>
  </div>
</template>
<script setup>
import headerapp from './Headerapp.vue';
import headermobile from './headermobile.vue';
import { ref, onMounted, onUnmounted, computed } from 'vue';
import videos_de_usuario from './videos_de_usuario.vue';
import { useUsuarios } from '@/stores/usuario';

const usuariosStore = useUsuarios();

const isMobile = ref(false);
const isFlipped = ref(false);

const toggleFlip = () => {
  if (isMobile.value) {
    isFlipped.value = !isFlipped.value;
  }
};

// Computed properties para obtener los valores directamente del store
const nombre = computed(() => usuariosStore.usuario?.nombreUsuario || 'Jugador Anónimo');
const correo = computed(() => usuariosStore.usuario?.correo || 'correo@barriogol.com');
const ciudad = computed(() => usuariosStore.usuario?.ciudad || 'Ciudad Escondida');
const descripcion = computed(() => usuariosStore.usuario?.descripcion || 'Un jugador misterioso con gran potencial. Su estilo de juego es una mezcla de velocidad y estrategia, siempre buscando la oportunidad perfecta para dominar el campo. Discreto fuera de la cancha, explosivo dentro de ella.');
const edad = computed(() => usuariosStore.usuario?.Edad || 'Desconocida');
const posicion = computed(() => usuariosStore.usuario?.posicion || 'Posición Secreta');
const documento = computed(() => usuariosStore.usuario?.documento || '000000000');
const celular = computed(() => usuariosStore.usuario?.celular || 'No disponible');
const equipoTiene = computed(() => usuariosStore.usuario?.equipo_tiene || 'Sin equipo asignado');
const esLider = computed(() => usuariosStore.usuario?.esLider || false);

// Formatea el nombre para mostrar el primer nombre y el segundo apellido (si existe)
const nombreFormateado = computed(() => {
  const partes = nombre.value.split(' ');
  if (partes.length >= 3) {
    return `${partes[0]} ${partes[2]}`;
  }
  return nombre.value;
});

// Computed para obtener la URL de la imagen
const url = computed(() => {
  return usuariosStore.usuario?.fileInput
    ? `http://127.0.0.1:8000/${usuariosStore.usuario.fileInput}`
    : 'https://via.placeholder.com/200/222222/FFD700?text=JUGADOR';
});

const isUserLoaded = ref(false);

onMounted(() => {
  isUserLoaded.value = true;
  isMobile.value = window.innerWidth <= 768;
  window.addEventListener('resize', () => {
    isMobile.value = window.innerWidth <= 768;
  });

  const fontAwesomeLink = document.createElement('link');
  fontAwesomeLink.href = 'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css';
  fontAwesomeLink.rel = 'stylesheet';
  document.head.appendChild(fontAwesomeLink);

  const googleFontsLink = document.createElement('link');
  googleFontsLink.href = 'https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&family=Montserrat:wght@400;700&family=Roboto:wght@400;700&display=swap';
  googleFontsLink.rel = 'stylesheet';
  document.head.appendChild(googleFontsLink);

  document.body.style.background = `
    radial-gradient(circle at 10% 20%, rgba(255, 215, 0, 0.1) 0%, transparent 60%),
    radial-gradient(circle at 90% 80%, rgba(255, 215, 0, 0.08) 0%, transparent 50%),
    linear-gradient(180deg, #101010 0%, #000000 50%, #050505 100%)
  `;
  document.body.style.backgroundAttachment = 'fixed';
  document.body.style.backgroundSize = 'cover';

  if (!document.getElementById('starEffectStyle')) {
    const style = document.createElement('style');
    style.id = 'starEffectStyle';
    style.textContent = `
      @keyframes sparkle {
        0%, 100% { opacity: 0.6; transform: scale(0.8); }
        50% { opacity: 0.9; transform: scale(1.2); }
      }
      @keyframes float {
        0%, 100% { transform: translateY(0) translateX(0); opacity: 0.5; }
        50% { transform: translateY(-10px) translateX(10px); opacity: 0.8; }
      }
      @keyframes lightning-fall {
        0% { transform: translateY(-100%); opacity: 0; }
        10% { opacity: 0.8; }
        20% { opacity: 0; }
        100% { transform: translateY(200%); opacity: 0; }
      }
    `;
    document.head.appendChild(style);
  }

  if (!document.getElementById('starEffectContainer')) {
    const container = document.createElement('div');
    container.id = 'starEffectContainer';
    container.style.cssText = `
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: -2;
      overflow: hidden;
    `;
    document.body.appendChild(container);

    for (let i = 0; i < 120; i++) {
      const star = document.createElement('div');
      const size = Math.random() * 2 + 0.6;
      const x = Math.random() * 100;
      const y = Math.random() * 100;
      const delay = Math.random() * 5;
      star.style.cssText = `
        position: absolute;
        width: ${size}px;
        height: ${size}px;
        background-color: rgba(255, 255, 255, ${Math.random() * 0.5 + 0.3});
        border-radius: 50%;
        box-shadow: 0 0 ${size * 1.5}px rgba(255, 215, 0, 0.5);
        top: ${y}%;
        left: ${x}%;
        animation: sparkle ${Math.random() * 3 + 2}s infinite alternate ease-in-out ${delay}s;
      `;
      container.appendChild(star);
    }

    for (let i = 0; i < 50; i++) {
      const dust = document.createElement('div');
      const size = Math.random() * 1.2 + 0.5;
      const x = Math.random() * 100;
      const y = Math.random() * 100;
      const delay = Math.random() * 8;
      dust.style.cssText = `
        position: absolute;
        width: ${size}px;
        height: ${size}px;
        background-color: rgba(255, 215, 0, ${Math.random() * 0.3 + 0.15});
        border-radius: 50%;
        top: ${y}%;
        left: ${x}%;
        animation: float ${Math.random() * 6 + 4}s infinite alternate ease-in-out ${delay}s;
      `;
      container.appendChild(dust);
    }

    for (let i = 0; i < 15; i++) {
      const lightning = document.createElement('div');
      const width = Math.random() * 5 + 2;
      const height = Math.random() * 80 + 50;
      const x = Math.random() * 100;
      const delay = Math.random() * 10;
      const duration = Math.random() * 5 + 5;
      lightning.style.cssText = `
        position: absolute;
        width: ${width}px;
        height: ${height}px;
        background: linear-gradient(to bottom, rgba(255, 215, 0, 0.8), rgba(255, 215, 0, 0.1));
        top: -${height}px;
        left: ${x}%;
        transform: translateX(-50%);
        opacity: 0;
        animation: lightning-fall ${duration}s infinite linear ${delay}s;
        filter: blur(1px) drop-shadow(0 0 10px rgba(255, 215, 0, 0.9));
      `;
      container.appendChild(lightning);
    }
  }
});

onUnmounted(() => {
  document.body.style.background = '';
  document.body.style.backgroundAttachment = '';
  document.body.style.backgroundSize = '';

  const fontAwesomeLink = document.querySelector('link[href*="font-awesome"]');
  if (fontAwesomeLink) {
    fontAwesomeLink.remove();
  }
  const googleFontsLink = document.querySelector('link[href*="fonts.googleapis.com"]');
  if (googleFontsLink) {
    googleFontsLink.remove();
  }

  const starEffectStyle = document.getElementById('starEffectStyle');
  if (starEffectStyle) {
    starEffectStyle.remove();
  }
  const starEffectContainer = document.getElementById('starEffectContainer');
  if (starEffectContainer) {
    starEffectContainer.remove();
  }
});
</script>
<style scoped>
/* Importa las fuentes */
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&family=Montserrat:wght@400;700&family=Roboto:wght@400;700&display=swap');
/* Importa Font Awesome */
@import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css');

/* --- Estilos Globales y Contenedor Principal --- */
.player-profile-wrapper {
  font-family: 'Montserrat', sans-serif;
  color: #FFFFFF;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 20px;
  margin-top: 8%;
  position: relative;
  z-index: 0;
}

.profile-main-content {
  width: 100%;
  max-width: 1200px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 50px;
  padding-top: 80px;
}

/* --- Título de Sección con Efecto Glitch --- */
.section-title {
  font-family: 'Orbitron', sans-serif;
  font-size: 3.5em;
  color: #FFFFFF;
  text-transform: uppercase;
  letter-spacing: 5px;
  margin-bottom: 60px;
  text-shadow: 0 0 15px rgba(255, 215, 0, 0.7), 0 0 30px rgba(255, 215, 0, 0.5), 0 0 8px rgba(255, 255, 255, 0.6);
  position: relative;
  overflow: hidden;
  text-align: center;
}

.section-title::before,
.section-title::after {
  content: attr(data-text);
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  color: #FFEB3B;
  z-index: -1;
}

@keyframes glitch-anim-1 {
  0% { transform: translate(0); }
  20% { transform: translate(-2px, 2px); }
  40% { transform: translate(-2px, -2px); }
  60% { transform: translate(2px, 2px); }
  80% { transform: translate(2px, -2px); }
  100% { transform: translate(0); }
}

@keyframes glitch-anim-2 {
  0% { transform: translate(0); }
  20% { transform: translate(2px, -2px); }
  40% { transform: translate(2px, 2px); }
  60% { transform: translate(-2px, -2px); }
  80% { transform: translate(-2px, 2px); }
  100% { transform: translate(0); }
}

/* --- Contenedor de la Tarjeta de Perfil y Acciones --- */
.profile-card-container {
  width: 100%;
  max-width: 800px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 50px;
  position: relative;
}

.card-actions-top-outside {
  position: absolute;
  top: -60px;
  width: 100%;
  display: flex;
  justify-content: space-between;
  padding: 0 20px;
  box-sizing: border-box;
  z-index: 5;
}

.action-button {
  padding: 10px 20px;
  border-radius: 8px;
  font-family: 'Roboto', sans-serif;
  font-weight: 700;
  font-size: 0.95em;
  text-decoration: none;
  display: flex;
  align-items: center;
  gap: 8px;
  transition: all 0.3s ease;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.4);
  text-transform: uppercase;
}

.config-button {
  background-color: #333333;
  color: #FFFFFF;
  border: 2px solid #FFD700;
}

.config-button:hover {
  background-color: #FFFFFF;
  color: #0A0A0A;
  transform: translateY(-3px);
  box-shadow: 0 6px 12px rgba(255, 215, 0, 0.4);
  border-color: #FFD700;
}

.team-button {
  background-color: #0A0A0A;
  color: #FFD700;
  border: 2px solid #FFD700;
}

.team-button:hover {
  background-color: #FFD700;
  color: #0A0A0A;
  transform: translateY(-3px);
  box-shadow: 0 6px 12px rgba(255, 215, 0, 0.6);
  border-color: #FFD700;
}

.clan-icon {
  width: 25px;
  height: 25px;
  filter: drop-shadow(0 0 7px rgba(255, 215, 0, 0.7));
}

/* --- Estilos de la Tarjeta de Jugador --- */
.player-card-flip-wrapper {
  perspective: 1200px;
  width: 100%;
  max-width: 450px;
  height: 600px;
  margin: 0 auto;
}

.player-card {
  width: 100%;
  height: 100%;
  position: relative;
  transition: transform 0.8s cubic-bezier(0.68, -0.55, 0.265, 1.55);
  transform-style: preserve-3d;
  border-radius: 20px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.7), 0 0 30px rgba(255, 215, 0, 0.5);
  transform: translateZ(0); /* Evita el desenfoque en la animación 3D */
}

/* Flip on hover for desktop */
@media (min-width: 769px) {
  .player-card-flip-wrapper:hover .player-card {
    transform: rotateY(180deg);
  }
}

/* Flip on click for mobile */
@media (max-width: 768px) {
  .player-card {
    cursor: pointer;
  }

  .player-card-flip-wrapper.flipped .player-card {
    transform: rotateY(180deg);
  }
}

.card-face {
  position: absolute;
  width: 100%;
  height: 100%;
  backface-visibility: hidden;
  border-radius: 20px;
  background: #1C1C1C;
  padding: 30px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
  box-sizing: border-box;
  overflow: hidden;
}

.front-face {
  background: linear-gradient(rgba(0, 0, 0, 0.6), rgba(0, 0, 0, 0.6)), url('../assets/imagenes/fondo_perfil.jpeg');
  background-size: cover;
  background-position: center;
  border: 4px solid #FFD700;
  box-shadow: inset 0 0 15px rgba(255, 215, 0, 0.3);
}

.back-face {
  transform: rotateY(180deg);
  background: linear-gradient(to bottom, #1C1C1C, #0A0A0A);
  border: 4px solid #AAAAAA;
  box-shadow: inset 0 0 15px rgba(0, 0, 0, 0.7), 0 0 15px rgba(255, 215, 0, 0.2);
}

/* --- Elementos de la Cara Frontal --- */
.card-top-banner {
  width: calc(100% + 60px);
  background: linear-gradient(to right, #DAA520, #FFD700);
  color: #0A0A0A;
  padding: 10px 0;
  margin-top: -30px;
  margin-left: -30px;
  margin-right: -30px;
  text-align: center;
  font-family: 'Orbitron', sans-serif;
  font-weight: 700;
  font-size: 1.1em;
  text-transform: uppercase;
  letter-spacing: 1px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-left: 30px;
  padding-right: 30px;
  box-shadow: 0 3px 10px rgba(0, 0, 0, 0.4);
  border-bottom: 2px solid #FFFFFF;
}

.player-rank {
  background-color: #0A0A0A;
  color: #FFEB3B;
  padding: 5px 10px;
  border-radius: 5px;
  font-size: 0.8em;
  border: 1px solid #FFEB3B;
  box-shadow: 0 0 8px rgba(255, 215, 0, 0.7);
}

.player-photo-container {
  width: 180px;
  height: 180px;
  border-radius: 50%;
  overflow: hidden;
  border: 6px solid #FFEB3B;
  box-shadow: 0 0 35px rgba(255, 215, 0, 0.8);
  position: relative;
  margin-top: 20px;
  display: flex;
  justify-content: center;
  align-items: center;
  background-color: #1C1C1C;
}

.player-photo {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s ease;
}

@media (min-width: 769px) {
  .player-photo:hover {
    transform: scale(1.05);
  }
}

.player-photo-position-overlay {
  position: absolute;
  bottom: 0;
  right: 0;
  background: linear-gradient(to top right, #FFD700, #FFEB3B);
  color: #0A0A0A;
  font-family: 'Orbitron', sans-serif;
  font-weight: 700;
  font-size: 1.4em;
  padding: 5px 15px;
  border-top-left-radius: 10px;
  box-shadow: 0 -5px 10px rgba(0, 0, 0, 0.5), 0 0 10px rgba(255, 215, 0, 0.8);
  text-transform: uppercase;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}


.player-name {
  font-family: 'Orbitron', sans-serif;
  font-size: 2.5em;
  color: #FFD700;
  text-transform: uppercase;
  letter-spacing: 3px;
  text-shadow: 0 0 20px rgba(255, 215, 0, 0.9), 0 0 8px rgba(255, 255, 255, 0.7);
  margin-top: 20px;
  margin-bottom: 5px;
}

.player-tagline {
  font-family: 'Roboto', sans-serif;
  font-size: 1.2em;
  color: #AAAAAA;
  font-style: italic;
  margin-bottom: 20px;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.5);
}

.player-position-plate {
  background: linear-gradient(to right, #FFD700, #FFEB3B, #DAA520);
  color: #0A0A0A;
  font-family: 'Orbitron', sans-serif;
  font-weight: 700;
  text-transform: uppercase;
  padding: 15px 25px;
  border-radius: 10px;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.5), 0 0 20px rgba(255, 215, 0, 0.8);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 5px;
  margin-top: auto;
  width: 80%;
  max-width: 250px;
  text-align: center;
}

.plate-label {
  font-size: 0.9em;
  letter-spacing: 1px;
  color: #444444;
}

.plate-value {
  font-size: 1.8em;
  letter-spacing: 2px;
  color: #0A0A0A;
}


/* --- Elementos de la Cara Trasera --- */
.card-back-header {
  display: flex;
  align-items: center;
  gap: 15px;
  width: 100%;
  margin-bottom: 25px;
  padding-bottom: 15px;
  border-bottom: 2px solid rgba(255, 215, 0, 0.5);
}

.back-title {
  font-family: 'Orbitron', sans-serif;
  font-size: 1.8em;
  color: #FFD700;
  text-transform: uppercase;
  letter-spacing: 1px;
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.7);
  flex-grow: 1;
  text-align: left;
}

.player-photo-small {
  width: 70px;
  height: 70px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #FFEB3B;
  box-shadow: 0 0 15px rgba(255, 215, 0, 0.6);
}

.back-details-grid {
  width: 100%;
  display: grid;
  grid-template-columns: 1fr;
  gap: 15px;
  text-align: left;
  margin-bottom: 30px;
}

.detail-item-back {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 10px;
  border-bottom: 1px dashed rgba(255, 255, 255, 0.3);
}

.detail-item-back:last-child {
  border-bottom: none;
}

.detail-label-back {
  font-family: 'Roboto', sans-serif;
  font-weight: 600;
  color: #FFFFFF;
  font-size: 1.05em;
  flex-shrink: 0;
  margin-right: 15px;
}

.detail-value-back {
  font-family: 'Roboto', sans-serif;
  color: #FFEB3B;
  font-size: 1.05em;
  text-align: right;
  word-break: break-all;
  text-shadow: 0 0 7px rgba(255, 215, 0, 0.5);
  flex-grow: 1;
}

.player-description-box-back {
  width: 100%;
  background-color: rgba(0, 0, 0, 0.5);
  border: 1px solid rgba(255, 215, 0, 0.6);
  border-radius: 10px;
  padding: 20px;
  box-shadow: inset 0 0 15px rgba(0, 0, 0, 0.7), 0 0 10px rgba(255, 215, 0, 0.4);
  text-align: left;
  margin-top: 20px;
  flex-grow: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
}

.description-heading-back {
  font-family: 'Orbitron', sans-serif;
  font-size: 1.2em;
  color: #FFD700;
  margin-bottom: 10px;
  text-transform: uppercase;
  letter-spacing: 0.8px;
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.7);
  text-align: center;
  width: 100%;
}

.description-text-scroll {
  max-height: 150px;
  overflow-y: auto;
  padding-right: 10px;
  scrollbar-width: thin;
  scrollbar-color: #FFD700 #2C2C2C;
}

/* Custom scrollbar for Webkit browsers */
.description-text-scroll::-webkit-scrollbar {
  width: 8px;
}

.description-text-scroll::-webkit-scrollbar-track {
  background: #2C2C2C;
  border-radius: 10px;
}

.description-text-scroll::-webkit-scrollbar-thumb {
  background-color: #FFD700;
  border-radius: 10px;
  border: 2px solid #2C2C2C;
}


.description-text-back {
  font-family: 'Roboto', sans-serif;
  font-size: 1.05em;
  line-height: 1.6;
  color: #FFFFFF;
  text-align: center;
  word-wrap: break-word; /* Esta propiedad es clave para la descripción */
  white-space: normal;
}

/* --- Sección de Videos --- */
.videos-section {
  width: 100%;
  max-width: 1200px;
  margin-top: 80px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 30px;
}

.videos-title {
  font-family: 'Orbitron', sans-serif;
  font-size: 2.8em;
  color: #FFD700;
  text-transform: uppercase;
  letter-spacing: 4px;
  text-shadow: 0 0 18px rgba(255, 215, 0, 0.8), 0 0 6px rgba(255, 255, 255, 0.7);
  text-align: center;
}

.video-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 30px;
  width: 100%;
  padding: 25px;
  background-color: rgba(0, 0, 0, 0.4);
  border-radius: 15px;
  box-shadow: inset 0 0 20px rgba(0, 0, 0, 0.7), 0 0 15px rgba(255, 215, 0, 0.4);
  border: 1px solid rgba(255, 215, 0, 0.3);
}

/* --- Media Queries para Responsividad --- */
@media (max-width: 768px) {
  .section-title {
    font-size: 2.5em;
    letter-spacing: 3px;
  }

  .profile-card-container {
    max-width: 90%;
  }

  .card-actions-top-outside {
    top: -50px;
    padding: 0 10px;
  }

  .action-button {
    padding: 8px 15px;
    font-size: 0.9em;
  }

  .clan-icon {
    width: 22px;
    height: 22px;
  }

  .player-card-flip-wrapper {
    height: 550px;
  }

  .player-name {
    font-size: 2em;
  }

  .player-tagline {
    font-size: 1.1em;
  }

  .player-position-plate {
    padding: 12px 20px;
    font-size: 0.9em;
  }
  .plate-value {
    font-size: 1.6em;
  }

  .videos-title {
    font-size: 2.2em;
    letter-spacing: 2px;
  }

  .video-container {
    grid-template-columns: 1fr;
    padding: 15px;
    gap: 15px;
  }

  .card-top-banner {
    font-size: 1em;
    padding-left: 20px;
    padding-right: 20px;
  }

  .player-photo-container {
    width: 150px;
    height: 150px;
    border-width: 4px;
  }
  .player-photo-position-overlay {
    font-size: 1.2em;
    padding: 4px 12px;
  }

  .back-title {
    font-size: 1.5em;
  }
  .player-photo-small {
    width: 60px;
    height: 60px;
  }
  .detail-label-back, .detail-value-back {
    font-size: 0.95em;
  }
  .description-heading-back {
    font-size: 1.1em;
  }
  .description-text-back {
    font-size: 0.95em;
  }
}

@media (max-width: 480px) {
  .player-profile-wrapper {
    padding: 10px;
  }

  .section-title {
    font-size: 2em;
    letter-spacing: 2px;
    margin-bottom: 40px;
  }

  .profile-main-content {
    gap: 30px;
    padding-top: 60px;
  }

  .card-actions-top-outside {
    top: -40px;
    padding: 0 5px;
  }

  .action-button {
    padding: 6px 12px;
    font-size: 0.85em;
    gap: 5px;
  }

  .player-card-flip-wrapper {
    height: 500px;
  }

  .card-face {
    padding: 20px;
  }

  .card-top-banner {
    font-size: 0.9em;
    padding: 8px 15px;
    margin-top: -20px;
    margin-left: -20px;
    margin-right: -20px;
  }

  .player-photo-container {
    width: 120px;
    height: 120px;
    border-width: 3px;
  }
  .player-photo-position-overlay {
    font-size: 1em;
    padding: 3px 10px;
  }

  .player-name {
    font-size: 1.8em;
    margin-top: 15px;
  }

  .player-tagline {
    font-size: 1em;
  }

  .player-position-plate {
    padding: 10px 18px;
    font-size: 0.8em;
  }
  .plate-value {
    font-size: 1.4em;
  }

  .back-title {
    font-size: 1.3em;
  }
  .player-photo-small {
    width: 50px;
    height: 50px;
  }
  .detail-label-back, .detail-value-back {
    font-size: 0.9em;
  }
  .player-description-box-back {
    padding: 15px;
  }
  .description-heading-back {
    font-size: 1.05em;
  }
  .description-text-back {
    font-size: 0.85em;
  }

  .videos-title {
    font-size: 1.8em;
    letter-spacing: 1px;
  }
  .video-container {
    padding: 10px;
  }
}
</style>