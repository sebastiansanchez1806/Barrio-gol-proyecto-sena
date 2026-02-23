<template>
  <div class="torneos-container">
    <div class="header">
      <button @click="$router.push('/equipos')" class="btn-volver">
        <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor"
          stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="m12 19-7-7 7-7" />
          <path d="M19 12H5" />
        </svg>
        Volver
      </button>

      <h1 class="titulo-principal">
        <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none"
          stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="soccer-icon">
          <circle cx="12" cy="12" r="10" />
          <path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20" />
          <path d="M2 12a14.5 14.5 0 0 1 20 0 14.5 14.5 0 0 1-20 0" />
        </svg>
        TORNEOS DISPONIBLES
      </h1>
    </div>

    <div class="buscador-container">
      <div class="search-wrapper">
        <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none"
          stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="search-icon">
          <circle cx="11" cy="11" r="8" />
          <Path d="m21 21-4.35-4.35" />
        </svg>
        <input v-model="searchTerm" type="text" placeholder="Buscar por nombre, fecha o lugar..." class="search-input">
      </div>
    </div>

    <div v-if="loading" class="mensaje-estado">Cargando torneos...</div>
    <div v-if="error" class="mensaje-estado error">{{ error }}</div>
    <div v-if="!loading && !torneos.length && !error" class="mensaje-estado">No hay torneos disponibles para tu equipo en
      este momento.</div>

    <div class="torneos-grid">
      <div v-for="torneo in torneosFiltrados" :key="torneo.id_torneo" class="torneo-card"
        :class="{ 'en-juego': torneo.estado === 'en juego', 'en-espera': torneo.estado === 'en espera' }">
        <div class="estado-badge" :class="torneo.estado.replace(' ', '-')">
          {{ torneo.estado.toUpperCase() }}
        </div>

        <div class="logo-torneo">
          <img v-if="torneo.torneo_logo" :src="torneo.torneo_logo" :alt="torneo.nombre">
          <div v-else class="logo-placeholder">
            <svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 24 24" fill="none"
              stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="12" cy="12" r="10" />
              <path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20" />
              <path d="M2 12a14.5 14.5 0 0 1 20 0 14.5 14.5 0 0 1-20 0" />
            </svg>
          </div>
        </div>

        <div class="torneo-info">
          <h3 class="torneo-nombre">{{ torneo.nombre }}</h3>
          <p class="modalidad">{{ torneo.tp_futbol }} - {{ torneo.tipo_torneo }}</p>
          <p class="fecha-hora">📅 {{ torneo.fecha_inicio }}</p>
          <p class="lugar">📍 {{ torneo.lugar }}</p>

          <div class="creador-info">
            <div class="creador-avatar">
              <img v-if="torneo.logo_creador" :src="torneo.logo_creador" :alt="torneo.nombre_creador">
              <div v-else class="avatar-placeholder">👤</div>
            </div>
            <span class="creador-nombre">{{ torneo.nombre_creador || 'Organizador' }}</span>
          </div>

          <div class="premio">
            <span class="premio-label">🏆 Premio:</span>
            <span class="premio-valor">{{ torneo.premiacion }}</span>
          </div>
        </div>

        <div class="card-actions">
          <button @click="entrarTorneo(torneo)" class="btn-entrar">
            ⚽ ENTRAR
          </button>
          <button @click="verDetalles(torneo)" class="btn-detalles">
            👁️ VER DETALLES
          </button>
        </div>
      </div>
    </div>

    <div v-if="showModal" class="modal-overlay" @click="closeModal">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h2>{{ torneoSeleccionado?.nombre }}</h2>
          <button @click="closeModal" class="close-btn">✕</button>
        </div>

        <div class="modal-body" v-if="torneoSeleccionado">
          <div class="cancha-image" v-if="torneoSeleccionado.imagen_cancha">
            <img :src="torneoSeleccionado.imagen_cancha" alt="Cancha del torneo">
          </div>

          <div class="detalles-grid">
            <div class="detalle-item">
              <strong>🏃‍♂️ Modalidad:</strong>
              <span>{{ torneoSeleccionado.tp_futbol }}</span>
            </div>

            <div class="detalle-item">
              <strong>🏆 Tipo:</strong>
              <span>{{ torneoSeleccionado.tipo_torneo }}</span>
            </div>

            <div class="detalle-item">
              <strong>📅 Fecha:</strong>
              <span>{{ torneoSeleccionado.fecha_inicio }}</span>
            </div>

            <div class="detalle-item">
              <strong>📍 Ubicación:</strong>
              <span>{{ torneoSeleccionado.ubicacion }}</span>
            </div>

            <div class="detalle-item">
              <strong>🗺️ Lugar:</strong>
              <span>{{ torneoSeleccionado.lugar }}</span>
            </div>

            <div class="detalle-item" v-if="torneoSeleccionado.como_llegar">
              <strong>🚗 Cómo llegar:</strong>
              <span>{{ torneoSeleccionado.como_llegar }}</span>
            </div>

            <div class="detalle-item">
              <strong>👥 Participantes:</strong>
              <span>{{ torneoSeleccionado.numero_participantes }}</span>
            </div>

            <div class="detalle-item">
              <strong>🎯 Categorías:</strong>
              <span>{{ torneoSeleccionado.categorias }}</span>
            </div>

            <div class="detalle-item">
              <strong>💰 Costo Inscripcion:</strong>
              <span>${{ torneoSeleccionado.costo_inscripcion?.toLocaleString() }}</span>
            </div>

            <div class="detalle-item">
              <strong>📊 Estado:</strong>
              <span class="estado-text" :class="torneoSeleccionado.estado.replace(' ', '-')">
                {{ torneoSeleccionado.estado.toUpperCase() }}
              </span>
            </div>
          </div>

          <div class="premio-detalle">
            <strong>🏆 Premiación:</strong>
            <p>{{ torneoSeleccionado.premiacion }}</p>
          </div>

          <div class="reglas-detalle">
            <strong>📋 Reglas:</strong>
            <p>{{ torneoSeleccionado.reglas }}</p>
          </div>

          <div class="creador-detalle">
            <strong>👤 Organizador:</strong>
            <div class="creador-completo">
              <div class="creador-avatar-large">
                <img v-if="torneoSeleccionado.logo_creador" :src="torneoSeleccionado.logo_creador"
                  :alt="torneoSeleccionado.nombre_creador">
                <div v-else class="avatar-placeholder-large">👤</div>
              </div>
              <div class="creador-data">
                <p class="creador-nombre-large">{{ torneoSeleccionado.nombre_creador || 'Organizador' }}</p>
                <p class="creador-doc">Id: {{ torneoSeleccionado.documento_creador }}</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted, onUnmounted } from 'vue';
import { useUsuarios } from '@/stores/usuario';
import axios from 'axios';

export default {
  name: 'TorneosDisponibles',
  setup() {
    const searchTerm = ref('');
    const showModal = ref(false);
    const torneoSeleccionado = ref(null);
    const torneos = ref([]);
    const loading = ref(true);
    const error = ref(null);

    const movistore = useUsuarios();
    const team_Id = computed(() => movistore.usuario?.equipo_tiene);

    const fetchTorneos = async () => {
      loading.value = true;
      error.value = null;
      if (!team_Id.value) {
        error.value = "No se ha encontrado el ID de tu equipo. Asegúrate de que estés logueado y tu usuario tenga un equipo asociado.";
        loading.value = false;
        return;
      }

      try {
        const response = await axios.get(`http://localhost:8000/torneos_por_equipo/${team_Id.value}`);

        if (response.data && response.data.torneos) {
          const BASE_IMAGE_URL = 'http://localhost:8000/';

          torneos.value = response.data.torneos.map(torneo => {
            return {
              ...torneo,
              torneo_logo: torneo.torneo_logo
                ? (torneo.torneo_logo.startsWith('http') ? torneo.torneo_logo : `${BASE_IMAGE_URL}${torneo.torneo_logo}`)
                : null,
              logo_creador: torneo.logo_creador
                ? (torneo.logo_creador.startsWith('http') ? torneo.logo_creador : `${BASE_IMAGE_URL}${torneo.logo_creador}`)
                : null,
              imagen_cancha: torneo.imagen_cancha
                ? (torneo.imagen_cancha.startsWith('http') ? torneo.imagen_cancha : `${BASE_IMAGE_URL}${torneo.imagen_cancha}`)
                : null
            };
          });

        } else {
          torneos.value = [];
        }
      } catch (err) {
        console.error('Error al obtener torneos:', err);
        if (err.response && err.response.status === 404) {
          error.value = "No se encontraron torneos para tu equipo.";
        } else {
          error.value = "Hubo un error al cargar los torneos. Intenta de nuevo más tarde.";
        }
        torneos.value = [];
      } finally {
        loading.value = false;
      }
    };

    onMounted(() => {
      fetchTorneos();
      // Aplica el fondo negro con degradado al body cuando el componente se monta
      document.body.style.background = "linear-gradient(135deg, #0a0a0a)";
    });

    onUnmounted(() => {
      // Restaura el fondo del body al salir del componente
      document.body.style.background = "";
    });

    const torneosFiltrados = computed(() => {
      if (!searchTerm.value) return torneos.value;

      const term = searchTerm.value.toLowerCase();
      return torneos.value.filter(torneo =>
        torneo.nombre.toLowerCase().includes(term) ||
        torneo.fecha_inicio.toLowerCase().includes(term) ||
        torneo.lugar.toLowerCase().includes(term) ||
        torneo.ubicacion.toLowerCase().includes(term)
      );
    });

    const volver = () => {
      // Puedes usar router.back() si estás usando Vue Router
      // O router.push('/ruta-anterior')
      console.log('Volver a la página anterior');
    };

    const entrarTorneo = (torneo) => {
      console.log('Entrar al torneo:', torneo.nombre);
      // Lógica para inscribirse o navegar al torneo específico
    };

    const verDetalles = (torneo) => {
      torneoSeleccionado.value = torneo;
      showModal.value = true;
    };

    const closeModal = () => {
      showModal.value = false;
      torneoSeleccionado.value = null;
    };

    return {
      searchTerm,
      showModal,
      torneoSeleccionado,
      torneos,
      torneosFiltrados,
      loading,
      error,
      volver,
      entrarTorneo,
      verDetalles,
      closeModal
    };
  }
};
</script>

---

<style scoped>
.torneos-container {
  min-height: 100vh;
  padding: 20px;
  font-family: 'Arial', sans-serif;
  position: relative;
  overflow-x: hidden;
}

/* Fondo de partículas amarillas */
.torneos-container::before {
  content: '';
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  /* Degradado radial para simular partículas amarillas */
  background:
    repeating-radial-gradient(
      circle at 0 0,
      rgba(255, 215, 0, 0.05) 0,
      rgba(255, 215, 0, 0.05) 2px,
      transparent 3px,
      transparent 150px
    ),
    repeating-radial-gradient(
      circle at 100% 100%,
      rgba(255, 215, 0, 0.03) 0,
      rgba(255, 215, 0, 0.03) 1px,
      transparent 2px,
      transparent 200px
    );
  pointer-events: none; /* Permite interactuar con los elementos debajo */
  z-index: 1; /* Asegura que esté detrás del contenido */
  opacity: 0.8; /* Ajusta la opacidad si son muy brillantes */
  animation: moveParticles 20s linear infinite; /* Animación de movimiento sutil */
}

@keyframes moveParticles {
  0% { background-position: 0 0; }
  100% { background-position: 100% 100%; }
}


.torneos-container > * {
  position: relative;
  z-index: 2;
}

.header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 30px;
  flex-wrap: wrap;
  gap: 20px;
}

.btn-volver {
  background: linear-gradient(45deg, #FFD700, #FFA500, #FF8C00);
  color: #000;
  border: none;
  padding: 12px 20px;
  border-radius: 25px;
  cursor: pointer;
  font-weight: bold;
  display: flex;
  align-items: center;
  gap: 8px;
  transition: all 0.4s ease;
  box-shadow:
    0 4px 15px rgba(255, 215, 0, 0.4),
    inset 0 1px 0 rgba(255, 255, 255, 0.2);
  position: relative;
  overflow: hidden;
}

.btn-volver::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
  transition: left 0.5s ease;
}

.btn-volver:hover::before {
  left: 100%;
}

.btn-volver:hover {
  transform: translateY(-3px) scale(1.05);
  box-shadow:
    0 8px 25px rgba(255, 215, 0, 0.6),
    0 0 20px rgba(255, 215, 0, 0.3),
    inset 0 1px 0 rgba(255, 255, 255, 0.3);
}

.titulo-principal {
  background: linear-gradient(45deg, #FFD700, #FFA500, #FF8C00, #FFD700);
  background-size: 300% 300%;
  animation: gradientShift 3s ease infinite;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  text-align: center;
  font-size: 2.5rem;
  font-weight: bold;
  text-shadow: 0 0 30px rgba(255, 215, 0, 0.5);
  display: flex;
  align-items: center;
  gap: 15px;
  margin: 0;
  flex: 1;
  justify-content: center;
  position: relative;
}

.titulo-principal::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 120%;
  height: 120%;
  background: radial-gradient(circle, rgba(255, 215, 0, 0.1) 0%, transparent 70%);
  border-radius: 50%;
  z-index: -1;
}

@keyframes gradientShift {
  0% {
    background-position: 0% 50%;
  }

  50% {
    background-position: 100% 50%;
  }

  100% {
    background-position: 0% 50%;
  }
}

.soccer-icon {
  color: #FFD700;
  filter:
    drop-shadow(0 0 10px rgba(255, 215, 0, 0.8))
    drop-shadow(0 0 20px rgba(255, 193, 7, 0.6))
    drop-shadow(0 0 30px rgba(255, 140, 0, 0.4));
  animation: footballSpin 4s linear infinite;
}

@keyframes footballSpin {
  0% {
    transform: rotate(0deg);
  }

  100% {
    transform: rotate(360deg);
  }
}

.buscador-container {
  margin-bottom: 30px;
  display: flex;
  justify-content: center;
}

.search-wrapper {
  position: relative;
  max-width: 500px;
  width: 100%;
}

.search-icon {
  position: absolute;
  left: 15px;
  top: 50%;
  transform: translateY(-50%);
  color: #FFD700;
  filter: drop-shadow(0 0 5px rgba(255, 215, 0, 0.5));
}

.search-input {
  width: 100%;
  padding: 15px 15px 15px 50px;
  border: 2px solid #FFD700;
  border-radius: 25px;
  background: rgba(0, 0, 0, 0.7);
  color: white;
  font-size: 16px;
  backdrop-filter: blur(10px);
  transition: all 0.4s ease;
  box-shadow:
    0 4px 15px rgba(255, 215, 0, 0.2),
    inset 0 1px 0 rgba(255, 255, 255, 0.1);
}

.search-input::placeholder {
  color: rgba(255, 215, 0, 0.7);
}

.search-input:focus {
  outline: none;
  border-color: #FFA500;
  box-shadow:
    0 0 20px rgba(255, 215, 0, 0.4),
    0 0 40px rgba(255, 193, 7, 0.2),
    inset 0 1px 0 rgba(255, 255, 255, 0.2);
  transform: scale(1.02);
}

.torneos-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 25px;
  max-width: 1400px;
  margin: 0 auto;
}

.torneo-card {
  background:
    linear-gradient(145deg, rgba(0, 0, 0, 0.9), rgba(26, 26, 26, 0.9)),
    radial-gradient(circle at 70% 30%, rgba(255, 215, 0, 0.05) 0%, transparent 50%);
  border: 2px solid rgba(255, 215, 0, 0.3);
  border-radius: 20px;
  padding: 25px;
  backdrop-filter: blur(15px);
  position: relative;
  transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
  overflow: hidden;
  box-shadow:
    0 8px 32px rgba(0, 0, 0, 0.3),
    0 2px 8px rgba(255, 215, 0, 0.1);
}

.torneo-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: linear-gradient(90deg, #FFD700, #FFA500, #FF8C00);
  background-size: 200% 100%;
  animation: shimmer 2s ease-in-out infinite;
}

.torneo-card::after {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(45deg, transparent, rgba(255, 215, 0, 0.05), transparent);
  opacity: 0;
  transition: opacity 0.5s ease;
  pointer-events: none;
}

.torneo-card.en-juego::before {
  background: linear-gradient(90deg, #ffffff, #ff5e00, #cd3232);
  background-size: 200% 100%;
}

.torneo-card:hover {
  transform: translateY(-10px) scale(1.02);
  box-shadow:
    0 20px 60px rgba(0, 0, 0, 0.4),
    0 5px 20px rgba(255, 215, 0, 0.3),
    0 0 0 1px rgba(255, 215, 0, 0.5);
  border-color: rgba(255, 215, 0, 0.8);
}

.torneo-card:hover::after {
  opacity: 1;
}

@keyframes shimmer {
  0% {
    background-position: -200% 0;
  }

  100% {
    background-position: 200% 0;
  }
}

.estado-badge {
  position: absolute;
  top: 15px;
  right: 15px;
  padding: 6px 12px;
  border-radius: 15px;
  font-size: 12px;
  font-weight: bold;
  text-transform: uppercase;
}

.estado-badge.en-espera {
  background: linear-gradient(45deg, #FFD700, #FFA500);
  color: #000;
  box-shadow: 0 2px 8px rgba(255, 215, 0, 0.4);
}

.estado-badge.en-juego {
  background: linear-gradient(45deg, #fff205, #ffe100);
  color: #000;
  box-shadow: 0 2px 8px rgb(255, 255, 255);
  border: solid white 2px;
}

.logo-torneo {
  text-align: center;
  margin-bottom: 20px;
}

.logo-torneo img {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #FFD700;
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.4);
}

.logo-placeholder {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  background: linear-gradient(45deg, #FFD700, #FFA500);
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto;
  color: #000;
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.4);
  font-weight: bold;
}

.torneo-info {
  color: white;
  margin-bottom: 20px;
}

.torneo-nombre {
  font-size: 1.4rem;
  font-weight: bold;
  background: linear-gradient(45deg, #FFD700, #FFA500);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin-bottom: 10px;
  text-align: center;
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.3);
}

.modalidad,
.fecha-hora,
.lugar {
  margin-bottom: 8px;
  font-size: 14px;
  opacity: 0.9;
}

.creador-info {
  display: flex;
  align-items: center;
  gap: 10px;
  margin: 15px 0;
  padding: 10px;
  background: linear-gradient(90deg, rgba(255, 215, 0, 0.1), rgba(255, 165, 0, 0.1));
  border-radius: 10px;
  border: 1px solid rgba(255, 215, 0, 0.2);
}

.creador-avatar {
  width: 30px;
  height: 30px;
  border-radius: 50%;
  overflow: hidden;
}

.creador-avatar img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.avatar-placeholder {
  width: 30px;
  height: 30px;
  background: linear-gradient(45deg, #FFD700, #FFA500);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  color: #000;
  font-weight: bold;
}

.creador-nombre {
  font-size: 14px;
  font-weight: 500;
}

.premio {
  background: linear-gradient(90deg, rgba(255, 215, 0, 0.15), rgba(255, 140, 0, 0.15));
  padding: 12px;
  border-radius: 10px;
  margin-top: 10px;
  border: 1px solid rgba(255, 215, 0, 0.3);
  position: relative;
  overflow: hidden;
}

.premio::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.1), transparent);
  transition: left 0.5s ease;
}

.premio:hover::before {
  left: 100%;
}

.premio-label {
  font-weight: bold;
  color: #FFD700;
  text-shadow: 0 0 5px rgba(255, 215, 0, 0.3);
}

.premio-valor {
  display: block;
  margin-top: 5px;
  font-size: 14px;
}

.card-actions {
  display: flex;
  gap: 10px;
}

.btn-entrar,
.btn-detalles {
  flex: 1;
  padding: 12px;
  border: none;
  border-radius: 15px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  font-size: 14px;
  position: relative;
  overflow: hidden;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.btn-entrar {
  background-color: transparent;
  /* Makes the background transparent */
  color: #FFA500;
  /* Orange text color */
  border: 2px solid #FFA500;
  /* Orange border */
  box-shadow: 0 0 10px rgba(255, 165, 0, 0.5);
  /* Subtle orange glow */
  transition: all 0.3s ease;
  /* Smooth transition for all changes */
}

.btn-entrar:hover {
  background-color: rgba(255, 165, 0, 0.1);
  /* Slight orange tint on hover */
  transform: translateY(-2px);
  /* Lifts the button slightly */
  box-shadow: 0 0 20px rgba(255, 165, 0, 0.8);
  /* Stronger glow on hover */
}

.btn-detalles {
  background: linear-gradient(45deg, #FFD700, #FFA500, #FF8C00);
  background-size: 200% 100%;
  color: #000;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.3);
}

.btn-detalles::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
  transition: left 0.5s ease;
}

.btn-detalles:hover::before {
  left: 100%;
}

.btn-detalles:hover {
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.5);
  background-position: 100% 0;
}

/* Modal Styles */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background:
    radial-gradient(circle at 50% 50%, rgba(255, 215, 0, 0.1) 0%, rgba(0, 0, 0, 0.9) 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: 20px;
  backdrop-filter: blur(10px);
  animation: modalFadeIn 0.3s ease-out;
}

@keyframes modalFadeIn {
  from {
    opacity: 0;
  }

  to {
    opacity: 1;
  }
}

.modal-content {
  background:
    linear-gradient(145deg, rgba(0, 0, 0, 0.95), rgba(26, 26, 26, 0.95)),
    radial-gradient(circle at 30% 70%, rgba(255, 215, 0, 0.05) 0%, transparent 50%);
  border: 2px solid rgba(255, 215, 0, 0.4);
  border-radius: 25px;
  max-width: 600px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  color: white;
  backdrop-filter: blur(20px);
  box-shadow:
    0 25px 50px rgba(0, 0, 0, 0.5),
    0 0 0 1px rgba(255, 215, 0, 0.2),
    inset 0 1px 0 rgba(255, 255, 255, 0.1);
  animation: modalSlideIn 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}

@keyframes modalSlideIn {
  from {
    opacity: 0;
    transform: scale(0.9) translateY(20px);
  }

  to {
    opacity: 1;
    transform: scale(1) translateY(0);
  }
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px;
  border-bottom: 1px solid rgba(255, 107, 53, 0.3);
}

.modal-header h2 {
  color: #ff6b35;
  margin: 0;
  font-size: 1.5rem;
}

.close-btn {
  background: none;
  border: none;
  color: #ff6b35;
  font-size: 24px;
  cursor: pointer;
  padding: 5px;
  border-radius: 50%;
  transition: all 0.3s ease;
}

.close-btn:hover {
  background: rgba(255, 107, 53, 0.1);
  transform: rotate(90deg);
}

.modal-body {
  padding: 20px;
}

.cancha-image {
  margin-bottom: 20px;
  text-align: center;
}

.cancha-image img {
  max-width: 100%;
  height: 200px;
  object-fit: cover;
  border-radius: 10px;
}

.detalles-grid {
  display: grid;
  gap: 15px;
  margin-bottom: 20px;
}

.detalle-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px;
  background: rgba(255, 107, 53, 0.1);
  border-radius: 8px;
  gap: 10px;
}

.detalle-item strong {
  color: #f7931e;
  min-width: 120px;
}

.estado-text.en-espera {
  color: #ff6b35;
}

.estado-text.en-juego {
  color: #00ff88;
}

.premio-detalle,
.reglas-detalle,
.creador-detalle {
  margin-bottom: 20px;
  padding: 15px;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 10px;
}

.premio-detalle strong,
.reglas-detalle strong,
.creador-detalle strong {
  color: #f7931e;
  display: block;
  margin-bottom: 10px;
}

.creador-completo {
  display: flex;
  align-items: center;
  gap: 15px;
}

.creador-avatar-large {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  overflow: hidden;
}

.creador-avatar-large img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.avatar-placeholder-large {
  width: 50px;
  height: 50px;
  background: #ff6b35;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
}

.creador-nombre-large {
  font-weight: bold;
  margin: 0;
}

.creador-doc {
  opacity: 0.7;
  margin: 5px 0 0 0;
  font-size: 14px;
}



/* Responsive Design */
@media (max-width: 768px) {
  .header {
    flex-direction: column;
    text-align: center;
  }

  .titulo-principal {
    font-size: 2rem;
  }

  .torneos-grid {
    grid-template-columns: 1fr;
  }

  .modal-content {
    margin: 10px;
    max-height: 95vh;
  }

  .detalles-grid {
    grid-template-columns: 1fr;
  }

  .detalle-item {
    flex-direction: column;
    align-items: flex-start;
  }
}
</style>