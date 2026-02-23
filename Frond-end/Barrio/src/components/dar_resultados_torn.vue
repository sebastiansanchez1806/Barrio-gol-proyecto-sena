<template>
  <div class="match-container">
    <div class="background-overlay"></div>
    <button class="btn-volver" @click="confirmExit">Volver</button>

    <div v-if="estadoEnfrentamiento === 'Finalizado' || estadoEnfrentamiento === 'Empate'">
      <div class="finalizado-container">
        <h1 class="finalizado-title">¡Partido Finalizado! ✅</h1>
        <p class="finalizado-text">Puedes ver el resultado de este partido en la sección de Historial del torneo.</p>
        <button @click="goToHistorialTorneo" class="btn-ir-historial">
          <span>Ir al Historial del Torneo</span>
        </button>
      </div>
    </div>

    <div v-else-if="isLoading" class="loading-state">
      <p>Cargando y validando tus permisos...</p>
    </div>

    <div v-else-if="!es_creador_torneo">
      <div class="error-container">
        <h1 class="error-title">Acceso Denegado ✋</h1>
        <p class="error-text">{{ errorMessage }}</p>
        <button @click="$router.go(-1)" class="btn-volver-error">Volver a Torneos</button>
      </div>
    </div>

    <div v-else>
      <div class="match-header">
        <h1 class="title">Enfrentamiento del torneo <br /> {{ nombreTorneo }}</h1>
        <p class="subtitle">ESCOGE EL GANADOR</p>
      </div>

      <div class="scoreboard">
        <div class="team-section" @click="openTeamModal(equipo1)">
          <div class="team-card team-left">
            <div class="team-logo">
              <img :src="getLogoEquipoUrl(equipo1.logo)" :alt="equipo1.nombre" />
            </div>
            <h3 class="team-name">{{ equipo1.nombre }}</h3>
            <div class="score-controls">
              <button @click.stop="decrementScore(1)" class="score-btn minus">-</button>
              <div class="score">{{ goles.equipo1 }}</div>
              <button @click.stop="incrementScore(1)" class="score-btn plus">+</button>
            </div>
          </div>
        </div>

        <div class="vs-section">
          <div class="vs-circle">
            <span>VS</span>
          </div>
        </div>

        <div class="team-section" @click="openTeamModal(equipo2)">
          <div class="team-card team-right">
            <div class="team-logo">
              <img :src="getLogoEquipoUrl(equipo2.logo)" :alt="equipo2.nombre" />
            </div>
            <h3 class="team-name">{{ equipo2.nombre }}</h3>
            <div class="score-controls">
              <button @click.stop="decrementScore(2)" class="score-btn minus">-</button>
              <div class="score">{{ goles.equipo2 }}</div>
              <button @click.stop="incrementScore(2)" class="score-btn plus">+</button>
            </div>
          </div>
        </div>
      </div>

      <div class="finish-section">
        <button @click="confirmarFinalizarEnfrentamiento" class="finish-btn">
          <span>⚔️ FINALIZAR ENFRENTAMIENTO ⚔️</span>
        </button>
      </div>
    </div>

    <div v-if="showTeamModal" class="modal-overlay" @click="closeTeamModal">
      <div class="modal" @click.stop>
        <div class="modal-header">
          <img :src="getLogoEquipoUrl(selectedTeam.logo)" :alt="selectedTeam.nombre" class="modal-logo" />
          <h2 @click="goToTeamInspection(selectedTeam.id)" style="cursor: pointer;">{{ selectedTeam.nombre }}</h2>
          <button @click="closeTeamModal" class="close-btn">×</button>
        </div>

        <div class="modal-content">
          <h3>JUGADORES</h3>
          <div class="player-search">
            <input
              type="text"
              v-model="searchTerm"
              placeholder="Buscar por nombre o documento..."
              class="search-input"
            />
          </div>
          <div class="players-grid">
            <div
              v-for="jugador in filteredJugadores"
              :key="jugador.id"
              class="player-card"
              @click="goToProfile(jugador.id)"
            >
              <div class="player-avatar">
                <img :src="jugador.avatar" :alt="jugador.nombre" />
              </div>
              <div class="player-info">
                <h4>{{ jugador.nombre }}</h4>
                <p>{{ jugador.posicion }}</p>
              </div>
              <div class="player-actions">
                <button @click.stop="mostrarTarjetas()" class="action-btn cards">Tarjetas</button>
              </div>
            </div>
            <p v-if="filteredJugadores.length === 0" class="no-results">No se encontraron jugadores con ese criterio.</p>
          </div>
        </div>
      </div>
    </div>

    <div v-if="showConfirmModal" class="modal-overlay" @click="cancelarGol">
      <div class="confirm-modal" @click.stop>
        <div class="confirm-content">
          <h3>CONFIRMAR GOL</h3>
          <p>¿Estás seguro que <strong>{{ confirmTeam }}</strong> marcó gol?</p>
          <div class="confirm-actions">
            <button @click="confirmarGol" class="confirm-btn yes">¡SÍ, MARCÓ!</button>
            <button @click="cancelarGol" class="confirm-btn no">CANCELAR</button>
          </div>
        </div>
      </div>
    </div>

    <div v-if="showWinnerModal" class="modal-overlay" @click="cerrarModal">
      <div class="winner-modal" @click.stop>
        <div class="winner-content">
          <h2>🏆 {{ ganador.nombre === "EMPATE ÉPICO" ? '¡EMPATE ÉPICO!' : '¡VICTORIA ÉPICA!' }} 🏆</h2>
          <div class="winner-team" v-if="ganador.nombre !== 'EMPATE ÉPICO'">
            <img :src="getLogoEquipoUrl(ganador.logo)" :alt="ganador.nombre" />
            <h3>{{ ganador.nombre }}</h3>
            <p>¡CONQUISTÓ LA CANCHA!</p>
          </div>
          <div class="final-score">
            <p>Resultado Final: {{ goles.equipo1 }} - {{ goles.equipo2 }}</p>
          </div>
          <button @click="cerrarModal" class="winner-btn">SALIR DEL COLISEO</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, reactive, onMounted, computed, onBeforeUnmount, onActivated } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import axios from 'axios';
import Swal from 'sweetalert2';
import { useUsuarios } from "@/stores/usuario";

export default {
  name: 'MarcadorGoles',
  setup() {
    const route = useRoute();
    const router = useRouter();
    const id_enfrentamiento = ref(null);

    const usuarioStore = useUsuarios();
    const es_creador_torneo = ref(false);
    const isLoading = ref(true);
    const errorMessage = ref(null);
    const nombreTorneo = ref('');
    const estadoEnfrentamiento = ref(null);
    const idTorneo = ref(null);

    const goles = reactive({
      equipo1: 0,
      equipo2: 0
    });

    const showTeamModal = ref(false);
    const showConfirmModal = ref(false);
    const showWinnerModal = ref(false);

    const selectedTeam = ref({});
    const confirmTeam = ref('');
    const confirmAction = ref(null);
    const ganador = ref({});

    const equipo1 = reactive({
      id: null,
      nombre: "",
      logo: "",
      miembros: []
    });

    const equipo2 = reactive({
      id: null,
      nombre: "",
      logo: "",
      miembros: []
    });

    const searchTerm = ref('');
    const storageKey = computed(() => `marcador_${id_enfrentamiento.value}`);
    const modalStateKey = computed(() => `modal_state_${id_enfrentamiento.value}`);

    const getLogoEquipoUrl = (logoPath) => {
      if (!logoPath) return '';
      if (logoPath.startsWith('http://') || logoPath.startsWith('https://')) {
        return logoPath;
      }
      return `http://localhost:8000/${logoPath}`;
    };

    const getAvatarUsuarioUrl = (avatarPath) => {
      if (!avatarPath) return '/default-avatar.png';
      if (avatarPath.startsWith('http://') || avatarPath.startsWith('https://')) {
        return avatarPath;
      }
      return `http://localhost:8000/${avatarPath}`;
    };

    const incrementScore = (equipoNum) => {
      const nombreEquipo = equipoNum === 1 ? equipo1.nombre : equipo2.nombre;
      confirmTeam.value = nombreEquipo;
      confirmAction.value = () => {
        if (equipoNum === 1) goles.equipo1++;
        else goles.equipo2++;
        saveState();
      };
      showConfirmModal.value = true;
    };

    const decrementScore = (equipoNum) => {
      if (equipoNum === 1 && goles.equipo1 > 0) {
        goles.equipo1--;
        saveState();
      } else if (equipoNum === 2 && goles.equipo2 > 0) {
        goles.equipo2--;
        saveState();
      }
    };

    const confirmarGol = () => {
      if (confirmAction.value) {
        confirmAction.value();
      }
      showConfirmModal.value = false;
      confirmTeam.value = '';
      confirmAction.value = null;
    };

    const cancelarGol = () => {
      showConfirmModal.value = false;
      confirmTeam.value = '';
      confirmAction.value = null;
    };

    const openTeamModal = (equipo) => {
      const equipoData = {
        ...equipo,
        jugadores: equipo.miembros.map(m => ({
          id: m.documento,
          nombre: m.nombre,
          posicion: m.posicion || 'Jugador',
          avatar: getAvatarUsuarioUrl(m.imagen)
        }))
      };
      selectedTeam.value = equipoData;
      searchTerm.value = '';
      showTeamModal.value = true;
      saveModalState(equipo.id);
    };

    const closeTeamModal = () => {
      showTeamModal.value = false;
      selectedTeam.value = {};
      searchTerm.value = '';
      localStorage.removeItem(modalStateKey.value);
    };

    const goToTeamInspection = (teamId) => {
      closeTeamModal();
      router.push(`/inspeccion_equipo/${teamId}`);
    };

    const goToProfile = (documentoJugador) => {
      closeTeamModal();
      if (documentoJugador) {
        router.push(`/perfiles/${documentoJugador}`);
      } else {
        console.error('Error: No se puede navegar al perfil, el documento del jugador es nulo.');
        Swal.fire({
          title: 'Error de navegación',
          text: 'No se pudo encontrar el perfil de este jugador.',
          icon: 'error',
          confirmButtonText: 'Entendido'
        });
      }
    };

    const saveState = () => {
      localStorage.setItem(storageKey.value, JSON.stringify(goles));
    };

    const saveModalState = (teamId) => {
      localStorage.setItem(modalStateKey.value, teamId);
    };

    const loadState = () => {
      const savedGoles = localStorage.getItem(storageKey.value);
      if (savedGoles) {
        Object.assign(goles, JSON.parse(savedGoles));
      }
    };

    const loadModalState = () => {
      const savedTeamId = localStorage.getItem(modalStateKey.value);
      if (savedTeamId) {
        const team = savedTeamId == equipo1.id ? equipo1 : equipo2;
        if (team) {
          openTeamModal(team);
        }
      }
    };

    const confirmExit = () => {
      Swal.fire({
        title: '¿Estás seguro?',
        text: "Si vuelves, el resultado de este partido se perderá y tendrás que volver a iniciar.",
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#d33',
        cancelButtonColor: '#3085d6',
        confirmButtonText: 'Sí, volver',
        cancelButtonText: 'Cancelar',
        customClass: {
          popup: 'swal-custom-popup',
          title: 'swal-custom-title',
          content: 'swal-custom-content',
          confirmButton: 'swal-custom-confirm-button',
          cancelButton: 'swal-custom-cancel-button'
        },
        buttonsStyling: false
      }).then((result) => {
        if (result.isConfirmed) {
          localStorage.removeItem(storageKey.value);
          localStorage.removeItem(modalStateKey.value);
          router.go(-1);
        }
      });
    };

    const mostrarTarjetas = () => {
      Swal.fire({
        title: 'Función en desarrollo',
        text: '¡Próximamente podrás gestionar las tarjetas aquí!',
        icon: 'info',
        confirmButtonText: 'Entendido',
        customClass: {
          popup: 'swal-custom-popup',
          title: 'swal-custom-title',
          content: 'swal-custom-content',
          confirmButton: 'swal-custom-confirm-button'
        },
        buttonsStyling: false
      });
    };

    const confirmarFinalizarEnfrentamiento = () => {
      Swal.fire({
        title: '¿Estás seguro?',
        text: "¡No podrás revertir el resultado del enfrentamiento!",
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#3085d6',
        cancelButtonColor: '#d33',
        confirmButtonText: 'Sí, finalizar',
        cancelButtonText: 'Cancelar',
        customClass: {
          popup: 'swal-custom-popup',
          title: 'swal-custom-title',
          content: 'swal-custom-content',
          confirmButton: 'swal-custom-confirm-button',
          cancelButton: 'swal-custom-cancel-button'
        },
        buttonsStyling: false
      }).then((result) => {
        if (result.isConfirmed) {
          finalizarEnfrentamiento();
        }
      });
    };

    const finalizarEnfrentamiento = async () => {
      try {
        const response = await axios.put(`http://localhost:8000/enfrentamientos/${id_enfrentamiento.value}/resultado`, {
          id_equipo_1: equipo1.id,
          goles_equipo_1: goles.equipo1,
          id_equipo_2: equipo2.id,
          goles_equipo_2: goles.equipo2
        });

        const data = response.data;
        const enfrentamientoActualizado = data.enfrentamiento_actualizado;

        if (enfrentamientoActualizado.estado === "Finalizado") {
          const idGanador = parseInt(enfrentamientoActualizado.ganador);
          if (idGanador === equipo1.id) {
            ganador.value = { ...equipo1 };
          } else if (idGanador === equipo2.id) {
            ganador.value = { ...equipo2 };
          } else {
            ganador.value = { nombre: "EMPATE ÉPICO", logo: "" };
          }
          showWinnerModal.value = true;
        } else if (enfrentamientoActualizado.estado === "Empate") {
          ganador.value = { nombre: "EMPATE ÉPICO", logo: "" };
          showWinnerModal.value = true;
        }

        Swal.fire({
          title: '¡Éxito!',
          text: data.mensaje,
          icon: 'success',
          confirmButtonText: 'Aceptar',
          customClass: {
            popup: 'swal-custom-popup',
            title: 'swal-custom-title',
            content: 'swal-custom-content',
            confirmButton: 'swal-custom-confirm-button'
          },
          buttonsStyling: false
        });

      } catch (error) {
        console.error("Error al finalizar el enfrentamiento:", error);
        const errorMessage = error.response?.data?.detail || "Ha ocurrido un error al finalizar el enfrentamiento.";
        Swal.fire({
          title: 'Error',
          text: errorMessage,
          icon: 'error',
          confirmButtonText: 'Aceptar',
          customClass: {
            popup: 'swal-custom-popup',
            title: 'swal-custom-title',
            content: 'swal-custom-content',
            confirmButton: 'swal-custom-confirm-button'
          },
          buttonsStyling: false
        });
      }
    };

    const cerrarModal = () => {
      showWinnerModal.value = false;
      localStorage.removeItem(storageKey.value);
      localStorage.removeItem(modalStateKey.value);
      router.go(-1);
    };

    const goToHistorialTorneo = () => {
      localStorage.removeItem(storageKey.value);
      localStorage.removeItem(modalStateKey.value);
      router.push({ name: 'historial', params: { id: idTorneo.value } });
    };

    const filteredJugadores = computed(() => {
      if (!searchTerm.value) {
        return selectedTeam.value.jugadores || [];
      }
      const lowerCaseSearchTerm = searchTerm.value.toLowerCase();
      return (selectedTeam.value.jugadores || []).filter(jugador => {
        const matchByName = jugador.nombre.toLowerCase().includes(lowerCaseSearchTerm);
        const matchById = String(jugador.id).toLowerCase().includes(lowerCaseSearchTerm);
        return matchByName || matchById;
      });
    });

    onMounted(async () => {
      id_enfrentamiento.value = route.params.id_enfrentamiento;

      if (!id_enfrentamiento.value) {
        errorMessage.value = "Error: Falta el ID del enfrentamiento.";
        isLoading.value = false;
        return;
      }

      try {
        const estadoResponse = await axios.get(`http://localhost:8000/enfrentamientos/${id_enfrentamiento.value}/estado`);
        estadoEnfrentamiento.value = estadoResponse.data.estado;

        if (estadoEnfrentamiento.value === "Finalizado" || estadoEnfrentamiento.value === "Empate") {
          const creadorResponse = await axios.get(`http://localhost:8000/enfrentamientos/${id_enfrentamiento.value}/creador_torneo`);
          idTorneo.value = creadorResponse.data.id_torneo;
          isLoading.value = false;
          return;
        }

        const creadorResponse = await axios.get(`http://localhost:8000/enfrentamientos/${id_enfrentamiento.value}/creador_torneo`);
        const { creador_documento, nombre_torneo, id_torneo } = creadorResponse.data;
        nombreTorneo.value = nombre_torneo;
        idTorneo.value = id_torneo;

        const usuarioLogueadoDocumento = usuarioStore.usuario.documento;

        if (creador_documento === usuarioLogueadoDocumento) {
          es_creador_torneo.value = true;

          const response = await axios.get(`http://localhost:8000/enfrentamientos/${id_enfrentamiento.value}/equipos`);
          const data = response.data;

          if (data.equipo_a) {
            Object.assign(equipo1, data.equipo_a);
          }
          if (data.equipo_b) {
            Object.assign(equipo2, data.equipo_b);
          }

          loadState();
          loadModalState();

        } else {
          errorMessage.value = "Error: No eres el creador de este torneo. No puedes registrar los resultados.";
        }
      } catch (error) {
        console.error("Error al obtener datos o validar el enfrentamiento:", error);
        errorMessage.value = error.response?.data?.detail || "No se pudieron cargar los datos del enfrentamiento. Por favor, inténtalo de nuevo.";
      } finally {
        isLoading.value = false;
        if (!es_creador_torneo.value && errorMessage.value && estadoEnfrentamiento.value !== "Finalizado" && estadoEnfrentamiento.value !== "Empate") {
          Swal.fire({
            title: 'Acceso Denegado',
            text: errorMessage.value,
            icon: 'error',
            confirmButtonText: 'Entendido',
            customClass: {
              popup: 'swal-custom-popup',
              title: 'swal-custom-title',
              content: 'swal-custom-content',
              confirmButton: 'swal-custom-confirm-button'
            },
            buttonsStyling: false
          }).then(() => {
            router.go(-1);
          });
        }
      }
    });

    return {
      goles,
      equipo1,
      equipo2,
      showTeamModal,
      showConfirmModal,
      showWinnerModal,
      selectedTeam,
      confirmTeam,
      ganador,
      searchTerm,
      filteredJugadores,
      incrementScore,
      decrementScore,
      confirmarGol,
      cancelarGol,
      openTeamModal,
      closeTeamModal,
      goToTeamInspection,
      goToProfile,
      mostrarTarjetas,
      confirmarFinalizarEnfrentamiento,
      cerrarModal,
      getLogoEquipoUrl,
      getAvatarUsuarioUrl,
      es_creador_torneo,
      isLoading,
      errorMessage,
      nombreTorneo,
      estadoEnfrentamiento,
      goToHistorialTorneo,
      confirmExit
    };
  }
};
</script>

<style scoped>
/* Estilos generales */
.match-container {
  min-height: 100vh;
  position: relative;
  color: white;
  font-family: 'Cinzel', serif;
  overflow-x: hidden;
}

.background-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(
    135deg,
    rgba(0, 0, 0, 0.9) 0%,
    rgba(255, 215, 0, 0.1) 50%,
    rgba(0, 0, 0, 0.9) 100%
  ),
  url('../assets/imagenes/fondo_perfil.jpeg');
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
  z-index: -1;
}

.btn-volver, .btn-volver-error {
  position: fixed;
  top: 20px;
  left: 20px;
  background-color: rgba(0, 0, 0, 0.7);
  color: gold;
  border: 2px solid gold;
  padding: 10px 16px;
  border-radius: 8px;
  font-size: 16px;
  cursor: pointer;
  transition: background-color 0.3s, transform 0.3s;
  z-index: 100;
}

.btn-volver:hover, .btn-volver-error:hover {
  background-color: #222;
  transform: translateY(-2px);
}

.match-header {
  text-align: center;
  padding: 2rem 0;
  border-bottom: 2px solid #FFD700;
  margin-bottom: 3rem;
}

.title {
  font-size: 3rem;
  font-weight: bold;
  color: #FFD700;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.8);
  margin: 0;
  letter-spacing: 3px;
}

.subtitle {
  font-size: 1.2rem;
  color: #C0C0C0;
  margin: 0.5rem 0 0 0;
  letter-spacing: 1px;
}

.scoreboard {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 2rem;
  padding: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}

.team-section {
  cursor: pointer;
  transition: transform 0.3s ease;
}

.team-section:hover {
  transform: scale(1.05);
}

.team-card {
  border-radius: 20px;
  padding: 2rem;
  text-align: center;
  min-width: 300px;
  backdrop-filter: blur(10px);
  transition: all 0.4s ease;
  position: relative;
  overflow: hidden;
}

.team-left {
  background: linear-gradient(145deg,
    rgba(255, 69, 0, 0.2),
    rgba(255, 140, 0, 0.1),
    rgba(0, 0, 0, 0.8)
  );
  border: 2px solid #FF4500;
  box-shadow: 0 0 20px rgba(255, 69, 0, 0.3);
}

.team-left::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle, rgba(255, 69, 0, 0.1) 0%, transparent 70%);
  animation: fireGlow 3s ease-in-out infinite alternate;
  pointer-events: none;
}

.team-right {
  background: linear-gradient(145deg,
    rgba(0, 191, 255, 0.2),
    rgba(30, 144, 255, 0.1),
    rgba(0, 0, 0, 0.8)
  );
  border: 2px solid #00BFFF;
  box-shadow: 0 0 20px rgba(0, 191, 255, 0.3);
}

.team-right::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle, rgba(0, 191, 255, 0.1) 0%, transparent 70%);
  animation: waterFlow 4s ease-in-out infinite alternate;
  pointer-events: none;
}

.team-left:hover {
  border-color: #FF6347;
  box-shadow:
    0 0 40px rgba(255, 69, 0, 0.6),
    inset 0 0 20px rgba(255, 69, 0, 0.2);
  transform: scale(1.05) translateY(-5px);
}

.team-right:hover {
  border-color: #87CEEB;
  box-shadow:
    0 0 40px rgba(0, 191, 255, 0.6),
    inset 0 0 20px rgba(0, 191, 255, 0.2);
  transform: scale(1.05) translateY(-5px);
}

@keyframes fireGlow {
  0% {
    opacity: 0.3;
    transform: rotate(0deg) scale(1);
  }
  100% {
    opacity: 0.7;
    transform: rotate(5deg) scale(1.1);
  }
}

@keyframes waterFlow {
  0% {
    opacity: 0.2;
    transform: translateX(-10px) scale(1);
  }
  100% {
    opacity: 0.6;
    transform: translateX(10px) scale(1.05);
  }
}

.team-logo {
  width: 80px;
  height: 80px;
  margin: 0 auto 1rem;
  border-radius: 50%;
  overflow: hidden;
  position: relative;
  transition: all 0.4s ease;
}

.team-left .team-logo {
  border: 3px solid #FF4500;
  box-shadow: 0 0 15px rgba(255, 69, 0, 0.5);
}

.team-right .team-logo {
  border: 3px solid #00BFFF;
  box-shadow: 0 0 15px rgba(0, 191, 255, 0.5);
}

.team-logo:hover {
  transform: scale(1.2) rotate(360deg);
}

.team-logo img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: all 0.4s ease;
}

.team-logo:hover img {
  filter: brightness(1.3) contrast(1.2);
}

.team-name {
  font-size: 1.5rem;
  font-weight: bold;
  margin: 1rem 0;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.8);
  transition: all 0.3s ease;
  position: relative;
}

.team-left .team-name {
  color: #FF6347;
  text-shadow:
    0 0 10px rgba(255, 69, 0, 0.8),
    2px 2px 4px rgba(0, 0, 0, 0.8);
}

.team-right .team-name {
  color: #87CEEB;
  text-shadow:
    0 0 10px rgba(0, 191, 255, 0.8),
    2px 2px 4px rgba(0, 0, 0, 0.8);
}

.team-name:hover {
  transform: scale(1.1);
  letter-spacing: 2px;
}

.score-controls {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1rem;
  margin-top: 1.5rem;
}

.score-btn {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  cursor: pointer;
  font-size: 1.5rem;
  font-weight: bold;
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
}

.team-left .score-btn {
  border: 2px solid #FF4500;
  background: rgba(255, 69, 0, 0.2);
  color: #FF6347;
}

.team-left .score-btn:hover {
  background: #FF4500;
  color: white;
  transform: scale(1.2);
  box-shadow: 0 0 20px rgba(255, 69, 0, 0.7);
}

.team-right .score-btn {
  border: 2px solid #00BFFF;
  background: rgba(0, 191, 255, 0.2);
  color: #87CEEB;
}

.team-right .score-btn:hover {
  background: #00BFFF;
  color: white;
  transform: scale(1.2);
  box-shadow: 0 0 20px rgba(0, 191, 255, 0.7);
}

.score {
  font-size: 4rem;
  font-weight: bold;
  text-shadow:
    0 0 20px currentColor,
    2px 2px 4px rgba(0, 0, 0, 0.8);
  min-width: 100px;
  transition: all 0.3s ease;
  animation: scoreGlow 2s ease-in-out infinite alternate;
}

.team-left .score {
  color: #FF6347;
}

.team-right .score {
  color: #87CEEB;
}

@keyframes scoreGlow {
  0% {
    text-shadow:
      0 0 20px currentColor,
      2px 2px 4px rgba(0, 0, 0, 0.8);
  }
  100% {
    text-shadow:
      0 0 30px currentColor,
      0 0 40px currentColor,
      2px 2px 4px rgba(0, 0, 0, 0.8);
  }
}

.vs-section {
  display: flex;
  align-items: center;
  justify-content: center;
}

.vs-circle {
  width: 80px;
  height: 80px;
  border: 3px solid #FFD700;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(0, 0, 0, 0.8);
  font-size: 1.5rem;
  font-weight: bold;
  color: #FFD700;
  animation: vsElectric 3s infinite;
  position: relative;
  overflow: hidden;
}

.vs-circle::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: linear-gradient(45deg,
    transparent,
    rgba(255, 215, 0, 0.2),
    transparent,
    rgba(255, 215, 0, 0.2),
    transparent
  );
  animation: electricSpin 2s linear infinite;
}

@keyframes vsElectric {
  0%, 100% {
    transform: scale(1);
    box-shadow: 0 0 20px rgba(255, 215, 0, 0.5);
  }
  50% {
    transform: scale(1.1);
    box-shadow:
      0 0 30px rgba(255, 215, 0, 0.8),
      0 0 50px rgba(255, 215, 0, 0.3);
  }
}

@keyframes electricSpin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.finish-section {
  text-align: center;
  margin: 3rem 0;
}

.finish-btn {
  background: linear-gradient(45deg, #FFD700, #FFA500, #FF6347);
  border: none;
  padding: 1.2rem 3.5rem;
  font-size: 1.3rem;
  font-weight: bold;
  color: black;
  border-radius: 15px;
  cursor: pointer;
  transition: all 0.4s ease;
  text-transform: uppercase;
  letter-spacing: 2px;
  position: relative;
  overflow: hidden;
  box-shadow: 0 5px 15px rgba(255, 215, 0, 0.3);
}

.finish-btn::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.4), transparent);
  transition: left 0.5s;
}

.finish-btn:hover::before {
  left: 100%;
}

.finish-btn:hover {
  transform: translateY(-5px) scale(1.05);
  box-shadow:
    0 15px 35px rgba(255, 215, 0, 0.5),
    0 0 30px rgba(255, 215, 0, 0.3);
  background: linear-gradient(45deg, #FFA500, #FF6347, #FFD700);
}

.finalizado-container, .error-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  height: 80vh;
  padding: 2rem;
  background: linear-gradient(145deg, rgba(0, 0, 0, 0.8), rgba(255, 215, 0, 0.1));
  border: 2px solid #FFD700;
  border-radius: 20px;
  box-shadow: 0 10px 30px rgba(255, 215, 0, 0.4);
  max-width: 600px;
  margin: 5vh auto;
  animation: fadeInScale 0.5s ease-out;
}

.finalizado-title, .error-title {
  font-size: 3rem;
  color: #FFD700;
  text-shadow: 0 0 15px rgba(255, 215, 0, 0.7);
  margin-bottom: 1rem;
}

.finalizado-text, .error-text {
  font-size: 1.2rem;
  color: #e0e0e0;
  line-height: 1.5;
  margin-bottom: 2rem;
}

.btn-ir-historial, .btn-volver-error {
  background: linear-gradient(45deg, #FFD700, #FFA500);
  border: none;
  padding: 1rem 2.5rem;
  font-size: 1.1rem;
  font-weight: bold;
  color: black;
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.3s ease;
  text-transform: uppercase;
}

.btn-ir-historial:hover, .btn-volver-error:hover {
  transform: translateY(-3px) scale(1.02);
  box-shadow: 0 5px 20px rgba(255, 215, 0, 0.5);
}

/* Estilos de modales */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background: rgba(0, 0, 0, 0.85);
  display: flex !important;
  align-items: center;
  justify-content: center;
  z-index: 9999;
  backdrop-filter: blur(5px);
}

.modal {
  background: linear-gradient(145deg, #1a1a1a 0%, #0d0d0d 100%);
  border: 2px solid #FFD700;
  border-radius: 15px;
  padding: 30px;
  max-width: 550px;
  width: 90%;
  max-height: 85vh;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 25px;
  box-shadow: 0 15px 40px rgba(0, 0, 0, 0.4);
  color: #f0f0f0;
  animation: fadeInScale 0.3s ease-out forwards;
}

@keyframes fadeInScale {
  0% {
    opacity: 0;
    transform: scale(0.8) translateY(-30px);
  }
  100% {
    opacity: 1;
    transform: scale(1) translateY(0);
  }
}

.modal-header {
  display: flex;
  align-items: center;
  position: relative;
  margin-bottom: 10px;
}

.modal-logo {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  margin-right: 1rem;
  border: 2px solid #FFD700;
}

.modal-header h2 {
  color: #FFD700;
  margin: 0;
  font-size: 1.8rem;
  flex: 1;
}

.close-btn {
  position: absolute;
  right: 0;
  top: 0;
  background: rgba(255, 215, 0, 0.1);
  border: 1px solid #FFD700;
  color: #FFD700;
  font-size: 1.5rem;
  cursor: pointer;
  width: 35px;
  height: 35px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
}

.close-btn:hover {
  background: #FFD700;
  color: black;
  transform: scale(1.1);
}

.modal-content {
  flex: 1;
}

.modal-content h3 {
  color: #FFD700;
  text-align: center;
  margin-bottom: 1.5rem;
  font-size: 1.5rem;
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.5);
}

.player-search {
  margin-bottom: 20px;
  width: 100%;
  display: flex;
  justify-content: center;
}

.player-search .search-input {
  width: 80%;
  padding: 12px 15px;
  border: 2px solid #FFD700;
  border-radius: 8px;
  background-color: #1a1a1a;
  color: #FFD700;
  font-size: 1.1em;
  outline: none;
  box-shadow: 0 0 8px rgba(255, 215, 0, 0.4);
  transition: all 0.3s ease;
}

.player-search .search-input::placeholder {
  color: rgba(255, 215, 0, 0.7);
}

.player-search .search-input:focus {
  border-color: #FFEA00;
  box-shadow: 0 0 15px rgba(255, 215, 0, 0.7);
}

.players-grid {
  display: grid;
  gap: 1rem;
}

.player-card {
  display: flex;
  align-items: center;
  background: rgba(0, 0, 0, 0.6);
  border: 1px solid #FFD700;
  border-radius: 12px;
  padding: 1rem;
  transition: all 0.4s ease;
  position: relative;
  overflow: hidden;
  cursor: pointer;
}

.player-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 215, 0, 0.1), transparent);
  transition: left 0.4s ease;
}

.player-card:hover::before {
  left: 100%;
}

.player-card:hover {
  background: rgba(255, 215, 0, 0.15);
  transform: translateX(10px) scale(1.02);
  border-color: #FFA500;
  box-shadow: 0 5px 20px rgba(255, 215, 0, 0.3);
}

.player-avatar {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  overflow: hidden;
  border: 2px solid #FFD700;
  margin-right: 1rem;
}

.player-avatar img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.player-info {
  flex: 1;
}

.player-info h4 {
  color: #FFD700;
  margin: 0;
  font-size: 1.1rem;
}

.player-info p {
  color: #C0C0C0;
  margin: 0.2rem 0 0 0;
  font-size: 0.9rem;
}

.player-actions {
  display: flex;
  gap: 0.5rem;
}

.action-btn {
  padding: 0.6rem 1.2rem;
  border: 1px solid #FFD700;
  background: rgba(0, 0, 0, 0.8);
  color: #FFD700;
  border-radius: 8px;
  cursor: pointer;
  font-size: 0.85rem;
  font-weight: 600;
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
}

.action-btn::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: 0;
  height: 0;
  background: #FFD700;
  border-radius: 50%;
  transition: all 0.3s ease;
  transform: translate(-50%, -50%);
}

.action-btn:hover::before {
  width: 300px;
  height: 300px;
}

.action-btn:hover {
  color: black;
  border-color: #FFA500;
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(255, 215, 0, 0.4);
}

.confirm-modal {
  background: linear-gradient(145deg, rgba(0, 0, 0, 0.9), rgba(255, 215, 0, 0.1));
  border: 2px solid #FFD700;
  border-radius: 20px;
  padding: 2rem;
  text-align: center;
  max-width: 400px;
}

.confirm-content h3 {
  color: #FFD700;
  margin-bottom: 1rem;
  font-size: 1.5rem;
}

.confirm-content p {
  color: white;
  margin-bottom: 2rem;
  font-size: 1.1rem;
}

.confirm-actions {
  display: flex;
  gap: 1rem;
  justify-content: center;
}

.confirm-btn {
  padding: 0.8rem 1.5rem;
  border: none;
  border-radius: 10px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
}

.confirm-btn.yes {
  background: #FFD700;
  color: black;
}

.confirm-btn.no {
  background: #C0C0C0;
  color: black;
}

.confirm-btn:hover {
  transform: translateY(-2px);
}

.winner-modal {
  background: linear-gradient(145deg, rgba(0, 0, 0, 0.9), rgba(255, 215, 0, 0.2));
  border: 3px solid #FFD700;
  border-radius: 20px;
  padding: 3rem;
  text-align: center;
  max-width: 500px;
}

.winner-content h2 {
  color: #FFD700;
  font-size: 2.5rem;
  margin-bottom: 2rem;
  animation: bounce 1s infinite;
}

@keyframes bounce {
  0%, 20%, 50%, 80%, 100% { transform: translateY(0); }
  40% { transform: translateY(-10px); }
  60% { transform: translateY(-5px); }
}

.winner-team {
  margin: 2rem 0;
}

.winner-team img {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  border: 3px solid #FFD700;
  margin-bottom: 1rem;
}

.winner-team h3 {
  color: #FFD700;
  font-size: 2rem;
  margin: 1rem 0;
}

.winner-team p {
  color: #C0C0C0;
  font-size: 1.2rem;
}

.final-score {
  margin: 2rem 0;
  font-size: 1.3rem;
  color: white;
}

.winner-btn {
  background: linear-gradient(45deg, #FFD700, #FFA500);
  border: none;
  padding: 1rem 2rem;
  font-size: 1.1rem;
  font-weight: bold;
  color: black;
  border-radius: 15px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.winner-btn:hover {
  transform: scale(1.05);
}

/* Estilos responsive */
@media (max-width: 768px) {
  .scoreboard {
    flex-direction: column;
    gap: 1rem;
    padding: 1rem;
  }

  .match-header {
    padding: 1.5rem 0;
    margin-bottom: 1.5rem;
  }

  .title {
    font-size: 1.8rem;
    letter-spacing: 1px;
  }

  .subtitle {
    font-size: 1rem;
  }

  .team-card {
    min-width: unset;
    width: 85%;
    padding: 1rem;
  }

  .team-logo {
    width: 60px;
    height: 60px;
  }

  .team-name {
    font-size: 1.2rem;
  }

  .score-controls {
    gap: 0.5rem;
  }

  .score-btn {
    width: 40px;
    height: 40px;
    font-size: 1.2rem;
  }

  .score {
    font-size: 3rem;
    min-width: 80px;
  }

  .vs-circle {
    width: 60px;
    height: 60px;
    font-size: 1.2rem;
  }

  .finish-btn {
    padding: 1rem 2rem;
    font-size: 1rem;
  }

  .modal {
    padding: 20px;
  }

  .modal-header h2 {
    font-size: 1.5rem;
  }

  .modal-logo {
    width: 50px;
    height: 50px;
  }

  .close-btn {
    width: 30px;
    height: 30px;
    font-size: 1.2rem;
  }

  .modal-content h3 {
    font-size: 1.2rem;
  }

  .player-card {
    padding: 0.8rem;
    /* Se asegura que el cursor sea un puntero para indicar que es clickeable */
    cursor: pointer;
  }

  .player-avatar {
    width: 40px;
    height: 40px;
  }

  .player-info h4 {
    font-size: 1rem;
  }

  .player-info p {
    font-size: 0.8rem;
  }

  .player-actions {
    /* Ajusta el espaciado para que el botón de tarjetas se vea mejor */
    justify-content: flex-end;
    gap: 0;
  }

  .action-btn {
    padding: 0.5rem 1rem;
    font-size: 0.75rem;
  }

  /* Ocultar el botón 'Ver Perfil' en móviles */
  .action-btn.profile {
    display: none;
  }

  .confirm-modal, .winner-modal, .finalizado-container, .error-container {
    padding: 1.5rem;
    max-width: 90%;
    margin: 5vh auto;
  }

  .finalizado-title, .error-title {
    font-size: 2rem;
  }

  .finalizado-text, .error-text {
    font-size: 1rem;
  }

  .btn-ir-historial, .btn-volver-error {
    padding: 0.8rem 1.5rem;
    font-size: 1rem;
  }

  .winner-content h2 {
    font-size: 2rem;
  }

  .winner-team img {
    width: 80px;
    height: 80px;
  }

  .winner-team h3 {
    font-size: 1.5rem;
  }

  .winner-team p {
    font-size: 1rem;
  }

  .final-score {
    font-size: 1rem;
  }

  .winner-btn {
    padding: 0.8rem 1.5rem;
    font-size: 1rem;
  }
}
</style>