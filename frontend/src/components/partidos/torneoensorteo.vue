<template>
  <div class="tournament-container">
    <button class="btn-volver" @click="$router.go(-1)">Volver</button>
    <header class="header">
      <p class="welcome-message">{{ welcomeMessage }}</p>
      <p class="tournament-message"></p>
      <p class="subtitle">
        <span class="trophy-icon">🏆</span>
        {{ tournamentMessage }}
      </p>
    </header>

    <nav class="main-nav">
      <button class="mobile-menu-btn" @click="toggleMobileMenu">
        <span class="icon-bar"></span>
        <span class="icon-bar"></span>
        <span class="icon-bar"></span>
      </button>
      <div :class="['nav-tabs', { 'is-open': isMobileMenuOpen }]">
        <button @click="changeView('teams')" :class="['nav-btn', { active: currentView === 'teams' }]">
          Equipos Disponibles
        </button>
        <button @click="changeView('matchroom')" :class="['nav-btn', { active: currentView === 'matchroom' }]">
          Sala de Enfrentamiento
          <span v-if="selectedTeams.length > 0" class="badge">{{ selectedTeams.length }}</span>
        </button>
        <button @click="changeView('scheduled')" :class="['nav-btn', { active: currentView === 'scheduled' }]">
          Partidos Agendados
          <span v-if="scheduledMatches.length > 0" class="badge">{{ scheduledMatches.length }}</span>
        </button>
        <button @click="changeView('eliminated')" :class="['nav-btn', { active: currentView === 'eliminated' }]">
          Equipos Eliminados
          <span v-if="eliminatedTeams.length > 0" class="badge">{{ eliminatedTeams.length }}</span>
        </button>
      </div>
    </nav>

    <main class="main-content">
      <div v-if="tournamentData?.estado === 'terminado'" class="tournament-finished-view">
        <div class="finished-icon">🎉</div>
        <h2>¡Torneo Finalizado!</h2>
        <p v-if="tournamentData?.id_ganador">
          El gran ganador es: <span class="winner-name">{{ winnerTeamName }}</span>
        </p>
        <p v-else>El torneo ha terminado.</p>
        <button @click="goToTournamentList" class="action-btn primary mt-4">Ver Mis Torneos</button>
      </div>
      <template v-else>
        <div v-if="currentView === 'teams'" class="teams-view">
          <div class="section-header">
            <h2>Equipos Disponibles</h2>
            <div class="teams-count">{{ filteredTeams.length }} equipos</div>
          </div>
          
          <div class="search-container">
            <div class="search-box">
              <span class="search-icon">🔍</span>
              <input 
                type="text" 
                v-model="teamSearchQuery" 
                placeholder="Buscar equipo..." 
                class="search-input"
              />
              <button 
                v-if="teamSearchQuery" 
                @click="clearSearch" 
                class="clear-search-btn"
              >
                ✕
              </button>
            </div>
          </div>
          
          <div class="teams-grid">
            <div v-for="(team, index) in displayedTeams" :key="team.id"
              :class="['team-card', { 'is-selected': isTeamSelected(team) }]"
              @click="openTeamModal(team, 'available')">
              <img :src="getLogoEquipoUrl(team.logo)" alt="Team Logo" class="team-logo-img" />
              <div class="team-name">{{ team.name }}</div>
            </div>
          </div>
          <button v-if="filteredTeams.length > 6" @click="toggleShowAllTeams" class="expand-btn">
            <span v-if="!showAllTeams">
              Mostrar todos ({{ filteredTeams.length - 6 }} más)
              <span class="chevron">▼</span>
            </span>
            <span v-else>
              Mostrar menos
              <span class="chevron">▲</span>
            </span>
          </button>
        </div>
        <div v-if="currentView === 'matchroom'" class="matchroom-view">
          <div class="section-header">
            <h2>Sala de Enfrentamiento</h2>
            <div class="selected-count">{{ selectedTeams.length }}/2 equipos</div>
          </div>
          <div v-if="selectedTeams.length === 0" class="empty-state">
            <div class="empty-icon">⚔️</div>
            <p>Selecciona equipos desde "Equipos Disponibles" para crear un enfrentamiento</p>
          </div>
          <div v-else class="selected-teams">
            <div class="team-vs-container">
              <div v-for="team in selectedTeams" :key="team.id" class="selected-team">
                <img :src="getLogoEquipoUrl(team.logo)" alt="Team Logo" class="team-logo-img" />
                <div class="team-name">{{ team.name }}</div>
                <button @click="removeFromSelected(team.id)" class="remove-btn">✕</button>
              </div>
              <div v-if="selectedTeams.length === 2" class="vs-divider">VS</div>
            </div>
            <div v-if="selectedTeams.length === 2" class="match-details-inputs">
              <input type="date" v-model="matchDate" class="date-input" />
              <input type="time" v-model="matchTime" class="time-input" />
            </div>
            <button v-if="selectedTeams.length === 2" @click="scheduleMatch" class="schedule-btn">
              ⚡ Agendar Enfrentamiento
            </button>
          </div>
        </div>
        <Partidos_Agendados_tor v-if="currentView === 'scheduled'" :scheduled-matches="scheduledMatches"
          @play-match="playMatch" @cancel-match="cancelMatchAndReload" />
        <equipos_eliminados_tor v-if="currentView === 'eliminated'" :id-torneo="idTorneo" @open-team-modal="openTeamModal"
          :eliminated-teams="eliminatedTeams" />
      </template>
    </main>

    <div class="tournament-controls">
      <button @click="finalizeTournament" class="finalize-btn">
        🏆 Finalizar Torneo
      </button>
      <div class="bottom-controls">
        <button class="control-btn secondary">Cancelar</button>
        <button class="control-btn secondary" @click="openTournamentInfoModal">Info.</button>
        <button class="control-btn secondary" @click="$router.push({ name: 'historial', params: { id: idTorneo } })">
          Historial
        </button>
      </div>
    </div>

    <Teleport to="body">
      <div v-if="showTeamModal" class="modal-overlay" @click="closeModal">
        <div class="modal" @click.stop>
          <div class="modal-header">
            <h3>{{ selectedTeam?.name }}</h3>
            <button @click="closeModal" class="close-btn">✕</button>
          </div>
          <div class="modal-content">
            <div class="team-info">
              <img :src="getLogoEquipoUrl(selectedTeam?.logo)" alt="Team Logo" class="team-logo-img large" />
              <div class="team-details">
                <p><strong>ID:</strong> {{ selectedTeam?.id }}</p>
                <p><strong>Nombre:</strong> {{ selectedTeam?.name }}</p>
              </div>
            </div>
          </div>
          <div class="modal-actions">
            <template v-if="modalType === 'available'">
              <button @click="selectTeam" class="action-btn primary">
                {{ isModalTeamSelected ? 'Deseleccionar' : 'Seleccionar' }}
              </button>
              <button @click="eliminateTeam" class="action-btn danger">Eliminar</button>
              <button @click="viewTeamProfile" class="action-btn secondary">Ver Equipo</button>
            </template>
            <template v-if="modalType === 'eliminated'">
              <button @click="viewTeamProfile" class="action-btn secondary">Ver Perfil</button>
              <button @click="repechageTeam" class="action-btn primary">Repechaje</button>
            </template>
          </div>
        </div>
      </div>
    </Teleport>
    <div v-if="showWinnerModal" class="modal-overlay" @click="closeWinnerModal">
      <div class="modal" @click.stop>
        <div class="modal-header">
          <h3>Finalizar Torneo</h3>
          <button @click="closeWinnerModal" class="close-btn">✕</button>
        </div>
        <div class="modal-content">
          <div v-if="availableTeams.length === 1" class="winner-announcement">
            <div class="winner-icon">🎉</div>
            <h2>¡Ganador!</h2>
            <div class="winner-team">
              <img :src="getLogoEquipoUrl(availableTeams[0].logo)" alt="Team Logo" class="team-logo-img large" />
              <div class="team-name">{{ availableTeams[0].name }}</div>
            </div>
          </div>
          <div v-else class="select-winner">
            <p>Selecciona el ganador del torneo:</p>
            <div class="winner-options">
              <div v-for="team in availableTeams" :key="team.id" class="winner-option" @click="selectWinner(team)">
                <img :src="getLogoEquipoUrl(team.logo)" alt="Team Logo" class="team-logo-img" />
                <div class="team-name">{{ team.name }}</div>
              </div>
            </div>
          </div>
        </div>
        <div v-if="selectedWinner" class="modal-actions">
          <button class="action-btn secondary">Ver Perfil</button>
          <button @click="confirmWinner" class="action-btn primary">Escoger como Ganador</button>
        </div>
      </div>
    </div>
    <Teleport to="body">
      <div v-if="showTournamentInfoModal" class="modal-overlay" @click="closeTournamentInfoModal">
        <div class="modal tournament-info-modal" @click.stop>
          <div class="modal-header">
            <h3 class="inf_tor">Información del Torneo</h3>
            <button @click="closeTournamentInfoModal" class="close-btn">✕</button>
          </div>
          <div class="modal-content info-content">
            <div v-if="tournamentInfo" class="info-grid">
              <div class="info-section logo-section">
                <img :src="getLogoTorneoUrl(tournamentInfo.torneo_logo)" alt="Logo del Torneo"
                  class="tournament-logo" />
                <div class="info-group">
                  <p class="info-item"><strong>Nombre:</strong> {{ tournamentInfo.nombre }}</p>
                  <p class="info-item"><strong>Tipo:</strong> {{ tournamentInfo.tipo_torneo }}</p>
                </div>
              </div>
              <div class="info-section">
                <h4 class="section-title">Creador del Torneo</h4>
                <div class="creator-info">
                  <img :src="getLogoTorneoUrl(tournamentInfo.creador?.imagen)" alt="Imagen del Creador"
                    class="creator-image" />
                  <div class="creator-details">
                    <p class="info-item"><strong>Nombre:</strong> {{ tournamentInfo.creador?.nombre }}</p>
                    <p class="info-item"><strong>Documento:</strong> {{ tournamentInfo.creador?.documento }}</p>
                  </div>
                </div>
              </div>
              <div class="info-section">
                <h4 class="section-title">Detalles Generales</h4>
                <div class="details-grid">
                  <div class="detail-item">
                    <span class="detail-icon">📅</span>
                    <p class="info-item"><strong>Fecha de Inicio:</strong> {{ formatDate(tournamentInfo.fecha_inicio) }}
                    </p>
                  </div>
                  <div class="detail-item">
                    <span class="detail-icon">📍</span>
                    <p class="info-item"><strong>Ubicación:</strong> {{ tournamentInfo.ubicacion }}</p>
                  </div>
                  <div class="detail-item">
                    <span class="detail-icon">🏟️</span>
                    <p class="info-item"><strong>Lugar:</strong> {{ tournamentInfo.lugar }}</p>
                  </div>
                  <div class="detail-item">
                    <span class="detail-icon">👥</span>
                    <p class="info-item"><strong>Participantes:</strong> {{ tournamentInfo.numero_participantes }}</p>
                  </div>
                  <div class="detail-item">
                    <span class="detail-icon">💰</span>
                    <p class="info-item"><strong>Costo:</strong> {{ formatCurrency(tournamentInfo.costo_inscripcion) }}
                    </p>
                  </div>
                  <div class="detail-item">
                    <span class="detail-icon">⚽</span>
                    <p class="info-item"><strong>Tipo de Fútbol:</strong> {{ tournamentInfo.tp_futbol }}</p>
                  </div>
                </div>
              </div>
              <div class="info-section full-width">
                <h4 class="section-title">Reglas y Premiación</h4>
                <p class="info-item"><strong>Premiación:</strong> {{ tournamentInfo.premiacion }}</p>
                <div class="rules-container">
                  <p class="info-item"><strong>Reglas:</strong></p>
                  <p class="rules-text">{{ tournamentInfo.reglas }}</p>
                </div>
              </div>
              <div class="info-section full-width">
                <h4 class="section-title">Información Adicional</h4>
                <div class="additional-info-grid">
                  <div class="info-group">
                    <p class="info-item"><strong>Cómo llegar:</strong></p>
                    <p class="rules-text">{{ tournamentInfo.como_llegar }}</p>
                  </div>
                  <div class="info-group">
                    <p class="info-item"><strong>Imagen de la Cancha:</strong></p>
                    <img :src="getLogoTorneoUrl(tournamentInfo.imagen_cancha)" alt="Imagen de la Cancha"
                      class="court-image" />
                  </div>
                </div>
              </div>
            </div>
            <div v-else class="loading-state">
              <p>Cargando información del torneo...</p>
            </div>
          </div>
        </div>
      </div>
    </Teleport>
  </div>
</template>
<script setup>
import { ref, computed, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import axios from 'axios';
<<<<<<< HEAD:Frond-end/Barrio/src/components/torneoensorteo.vue
import Swal from 'sweetalert2';
import Partidos_Agendados_tor from './torneos/Partidos_Agendados_tor.vue';
import equipos_eliminados_tor from './torneos/equipos_eliminados_tor.vue';
import { useUsuarios } from "@/stores/usuario"; // Importa tu store

// --- ESTADO Y PROPIEDADES REACTIVAS ---
const currentView = ref('teams');
const selectedTeams = ref([]);
const showTeamModal = ref(false);
const showWinnerModal = ref(false);
const showAllTeams = ref(false);
const showTournamentInfoModal = ref(false);
const modalType = ref('');
const selectedTeam = ref(null);
const selectedWinner = ref(null);
const matchDate = ref('');
const matchTime = ref('');
const tournamentData = ref(null);
const tournamentInfo = ref(null);
const availableTeams = ref([]);
const eliminatedTeams = ref([]);
const scheduledMatches = ref([]);
const teamSearchQuery = ref(''); // Nuevo para búsqueda
=======
import Headerapp from '../layout/Headerapp.vue';
import headermobile from '../layout/headermobile.vue';
import { useRoute } from 'vue-router';
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/partidos/torneoensorteo.vue
const route = useRoute();
const router = useRouter();
const idTorneo = route.params.id_torneo;
const isMobileMenuOpen = ref(false);
const movistore = useUsuarios(); // Instancia tu store

// --- PROPIEDADES COMPUTADAS ---
const filteredTeams = computed(() => {
  if (!teamSearchQuery.value.trim()) {
    return availableTeams.value;
  }
  return availableTeams.value.filter(team => 
    team.name.toLowerCase().includes(teamSearchQuery.value.toLowerCase())
  );
});

const displayedTeams = computed(() => {
  return showAllTeams.value ? filteredTeams.value : filteredTeams.value.slice(0, 6);
});

const tournamentNameDisplay = computed(() => {
  if (tournamentData.value && tournamentData.value.nombre) {
    return tournamentData.value.nombre;
  }
  if (tournamentData.value && tournamentData.value.estado === 'error') {
    return 'Error al cargar el torneo';
  }
  return 'Cargando...';
});

const welcomeMessage = computed(() => {
  if (tournamentInfo.value) {
    const creatorName = tournamentInfo.value.creador?.nombre?.split(' ')[0] || 'creador desconocido';
    return `Panel de control de ${creatorName}`;
  }
  return 'Cargando...';
});

const isTeamSelected = (team) => {
  return selectedTeams.value.some(t => t.id === team.id);
};

const tournamentMessage = computed(() => {
  if (tournamentInfo.value) {
    return `${tournamentInfo.value.nombre}`;
  }
  return 'Cargando...';
});

const winnerTeamName = computed(() => {
  if (tournamentData.value && tournamentData.value.id_ganador) {
    const winner = availableTeams.value.find(team => team.id === tournamentData.value.id_ganador);
    return winner ? winner.name : `ID: ${tournamentData.value.id_ganador}`;
  }
  return 'No definido';
});

const isModalTeamSelected = computed(() => {
  if (!selectedTeam.value) return false;
  return selectedTeams.value.some(t => t.id === selectedTeam.value.id);
});

// --- MÉTODOS Y FUNCIONES ---
const clearSearch = () => {
  teamSearchQuery.value = '';
};

const getLogoEquipoUrl = (logoEquipo) => {
  if (!logoEquipo || logoEquipo.startsWith('http')) {
    return logoEquipo || '';
  }
  return `http://localhost:8000/${logoEquipo}`;
};

const getLogoTorneoUrl = (logo) => {
  if (!logo || logo.startsWith('http')) {
    return logo || '';
  }
  return `http://localhost:8000/${logo}`;
};

const formatCurrency = (amount) => {
  if (amount === null || amount === undefined) return 'N/A';
  return `$${amount.toLocaleString('es-CO', { minimumFractionDigits: 0, maximumFractionDigits: 0 })}`;
};

const formatDate = (dateString) => {
  if (!dateString) return 'N/A';
  const options = { year: 'numeric', month: 'long', day: 'numeric' };
  return new Date(dateString).toLocaleDateString('es-ES', options);
};

const handleTeamCardClick = (team) => {
  const index = selectedTeams.value.findIndex(t => t.id === team.id);

  if (index !== -1) {
    selectedTeams.value.splice(index, 1);
  } else {
    if (selectedTeams.value.length < 2) {
      selectedTeams.value.push(team);
    } else {
      Swal.fire('Atención', 'Ya has seleccionado dos equipos para el enfrentamiento. Para seleccionar otro, deselecciona uno primero.', 'info');
      return;
    }
  }

  if (selectedTeams.value.length === 2) {
    changeView('matchroom');
  }
};

const fetchAvailableTeams = async () => {
  try {
    const response = await axios.get(`http://localhost:8000/solicitudes_aceptadas/${idTorneo}`);
    if (Array.isArray(response.data)) {
      availableTeams.value = response.data.map(team => ({
        id: team.id_equipo,
        name: team.nombre_equipo,
        logo: team.logo_equipo,
      }));
    } else {
      availableTeams.value = [];
    }
  } catch (error) {
    console.error("Error fetching accepted teams:", error);
    availableTeams.value = [];
  }
};

const fetchEliminatedTeams = async () => {
  try {
    const response = await axios.get(`http://localhost:8000/solicitudes_eliminadas/${idTorneo}`);
    if (Array.isArray(response.data)) {
      eliminatedTeams.value = response.data.map(team => ({
        id: team.id_equipo,
        name: team.nombre_equipo,
        logo: team.logo_equipo,
        estado: team.estado
      }));
    } else {
      eliminatedTeams.value = [];
    }
  } catch (error) {
    console.error("Error fetching eliminated teams:", error);
    eliminatedTeams.value = [];
  }
};

const fetchScheduledMatches = async () => {
  try {
    const response = await axios.get(`http://localhost:8000/enfrentamientos_torneo/${idTorneo}`);
    if (Array.isArray(response.data)) {
      scheduledMatches.value = await Promise.all(response.data.map(async (match) => {
        const team1Details = await fetchTeamDetails(match.equipo_a);
        const team2Details = await fetchTeamDetails(match.equipo_b);
        return {
          id: match.id_enfrentamiento,
          team1: team1Details,
          team2: team2Details,
          date: match.fecha,
          time: match.hora,
          resultado_a: match.resultado_a,
          resultado_b: match.resultado_b,
          ganador: match.ganador,
        };
      }));
    } else {
      scheduledMatches.value = [];
    }
  } catch (error) {
    console.error("Error fetching scheduled matches:", error);
    scheduledMatches.value = [];
  }
};

const fetchTeamDetails = async (teamId) => {
  try {
    const response = await axios.get(`http://localhost:8000/equipos/${teamId}`);
    return {
      id: response.data.Id_team,
      name: response.data.nombreteam,
      logo: response.data.logoTeam,
    };
  } catch (teamError) {
    console.warn(`No se pudieron obtener los detalles para el equipo ID: ${teamId}`, teamError);
    return { id: teamId, name: `Equipo ${teamId}`, logo: '❓' };
  }
};

const fetchTournamentDetails = async () => {
  try {
    const response = await axios.get(`http://localhost:8000/torneos/${idTorneo}`);
    tournamentData.value = response.data;
  } catch (error) {
    console.error("Error fetching tournament details:", error);
    tournamentData.value = { nombre: 'Error al cargar el torneo', estado: 'error' };
  }
};

const fetchTournamentInfo = async () => {
  try {
    const response = await axios.get(`http://localhost:8000/torneos_informacion/${idTorneo}`);
    tournamentInfo.value = response.data.torneo;
  } catch (error) {
    console.error("Error fetching tournament info:", error);
    const errorMessage = error.response?.data?.detail || "No se pudo cargar la información del torneo.";
  }
};

const toggleShowAllTeams = () => {
  showAllTeams.value = !showAllTeams.value;
};

const openTeamModal = (team, type) => {
  selectedTeam.value = team;
  modalType.value = type;
  showTeamModal.value = true;
};

const closeModal = () => {
  showTeamModal.value = false;
  selectedTeam.value = null;
};

const closeWinnerModal = () => {
  showWinnerModal.value = false;
  selectedWinner.value = null;
};

const openTournamentInfoModal = async () => {
  showTournamentInfoModal.value = true;
  await fetchTournamentInfo();
};

const closeTournamentInfoModal = () => {
  showTournamentInfoModal.value = false;
};

const selectTeam = () => {
  if (!selectedTeam.value) return;

  const teamId = selectedTeam.value.id;
  const index = selectedTeams.value.findIndex(t => t.id === teamId);

  if (index !== -1) {
    selectedTeams.value.splice(index, 1);
    Swal.fire('Deseleccionado', `El equipo ${selectedTeam.value.name} ha sido deseleccionado.`, 'info');
  } else {
    if (selectedTeams.value.length < 2) {
      selectedTeams.value.push(selectedTeam.value);
      Swal.fire('Seleccionado', `El equipo ${selectedTeam.value.name} ha sido seleccionado.`, 'success');
    } else {
      Swal.fire('Límite de equipos', 'Ya has seleccionado dos equipos para el enfrentamiento. Debes deseleccionar uno primero.', 'warning');
      closeModal();
      return;
    }
  }
  if (selectedTeams.value.length === 2) {
    changeView('matchroom');
  }

  closeModal();
};

const eliminateTeam = async () => {
  if (!selectedTeam.value || !idTorneo) {
    console.error("Missing team or tournament ID for elimination.");
    return;
  }
  const hasScheduledMatch = scheduledMatches.value.some(match =>
    match.team1?.id === selectedTeam.value.id || match.team2?.id === selectedTeam.value.id
  );
  if (hasScheduledMatch) {
    Swal.fire('Error', `El equipo ${selectedTeam.value.name} no puede ser eliminado porque tiene un partido agendado. Por favor, cancela o juega el partido primero.`, 'error');
    closeModal();
    return;
  }
  const teamName = selectedTeam.value.name;
  Swal.fire({
    title: `¿Estás seguro de eliminar a ${teamName}?`,
    text: "Este equipo será marcado como 'eliminado' y no podrá participar en más partidos en este torneo.",
    icon: 'warning',
    showCancelButton: true,
    confirmButtonColor: '#d33',
    cancelButtonColor: '#3085d6',
    confirmButtonText: 'Sí, eliminar',
    cancelButtonText: 'Cancelar'
  }).then(async (result) => {
    if (result.isConfirmed) {
      try {
        await axios.put(`http://localhost:8000/solicitud_torneo/eliminar/${idTorneo}/${selectedTeam.value.id}`);
        Swal.fire('¡Eliminado!', `Has eliminado a ${teamName} del torneo.`, 'success');
        await fetchAvailableTeams();
        await fetchEliminatedTeams();
        const selectedIndex = selectedTeams.value.findIndex(t => t.id === selectedTeam.value.id);
        if (selectedIndex !== -1) {
          selectedTeams.value.splice(selectedIndex, 1);
        }
        closeModal();
      } catch (error) {
        const errorMessage = error.response?.data?.detail || "Hubo un error al eliminar el equipo.";
        Swal.fire('Error', errorMessage, 'error');
      }
    }
  });
};

const repechageTeam = async () => {
  if (!selectedTeam.value || !idTorneo) {
    console.error("Missing team or tournament ID for repechage.");
    return;
  }
  const teamName = selectedTeam.value.name;
  Swal.fire({
    title: `¿Estás seguro de repescar a ${teamName}?`,
    text: "Este equipo volverá a estar disponible para el torneo.",
    icon: 'question',
    showCancelButton: true,
    confirmButtonColor: '#3085d6',
    cancelButtonColor: '#d33',
    confirmButtonText: 'Sí, repescar',
    cancelButtonText: 'Cancelar'
  }).then(async (result) => {
    if (result.isConfirmed) {
      try {
        await axios.put(`http://localhost:8000/solicitud_torneo/repichaje/${idTorneo}/${selectedTeam.value.id}`);
        Swal.fire('¡Repescado!', `El equipo ${teamName} ha sido repescado.`, 'success');
        await fetchAvailableTeams();
        await fetchEliminatedTeams();
        closeModal();
      } catch (error) {
        const errorMessage = error.response?.data?.detail || "Hubo un error al repescar el equipo.";
        Swal.fire('Error', errorMessage, 'error');
      }
    }
  });
};

const scheduleMatch = async () => {
  if (selectedTeams.value.length !== 2) {
    Swal.fire('Error', 'Debes seleccionar exactamente dos equipos para agendar un enfrentamiento.', 'error');
    return;
  }
  if (!matchDate.value || !matchTime.value) {
    Swal.fire('Error', 'Por favor, selecciona una fecha y hora para el enfrentamiento.', 'error');
    return;
  }
  try {
    const payload = {
      id_torneo: idTorneo,
      fecha: matchDate.value,
      hora: matchTime.value,
      equipo_a: selectedTeams.value[0].id,
      equipo_b: selectedTeams.value[1].id,
      resultado_a: null,
      resultado_b: null,
      ganador: null,
    };
    const response = await axios.post('http://localhost:8000/agregar-enfrentamiento', payload);
    Swal.fire('¡Enfrentamiento Agendado!', response.data.mensaje, 'success');
    selectedTeams.value = [];
    matchDate.value = '';
    matchTime.value = '';
    currentView.value = 'scheduled';
    await fetchScheduledMatches();
  } catch (error) {
    const errorMessage = error.response?.data?.detail || "Hubo un error al agendar el enfrentamiento.";
    Swal.fire('Error', errorMessage, 'error');
  }
};

const cancelMatchAndReload = async (matchId) => {
  if (!matchId) {
    console.error("Missing match ID for cancellation.");
    return;
  }
  Swal.fire({
    title: `¿Estás seguro de cancelar este enfrentamiento?`,
    text: "Esta acción no se puede deshacer.",
    icon: 'warning',
    showCancelButton: true,
    confirmButtonColor: '#d33',
    cancelButtonColor: '#3085d6',
    confirmButtonText: 'Sí, cancelar',
    cancelButtonText: 'No, mantener'
  }).then(async (result) => {
    if (result.isConfirmed) {
      try {
        const response = await axios.delete(`http://localhost:8000/enfrentamientos/${matchId}/cancelar`);
        Swal.fire('¡Cancelado!', response.data.mensaje, 'success');
        await fetchScheduledMatches();
      } catch (error) {
        const errorMessage = error.response?.data?.detail || "Hubo un error al cancelar el enfrentamiento.";
        Swal.fire('Error', errorMessage, 'error');
      }
    }
  });
};

const playMatch = (idEnfrentamiento) => {
  router.push({
    name: 'result_torneo',
    params: { id_enfrentamiento: idEnfrentamiento }
  });
};

const viewTeamProfile = () => {
  if (selectedTeam.value) {
    router.push({
      name: 'inspeccion_equipo',
      params: { id: selectedTeam.value.id }
    });
    closeModal();
  }
};

const removeFromSelected = (teamId) => {
  const index = selectedTeams.value.findIndex(t => t.id === teamId);
  if (index !== -1) {
    selectedTeams.value.splice(index, 1);
  }
};

const finalizeTournament = () => {
  showWinnerModal.value = true;
};

const selectWinner = (team) => {
  selectedWinner.value = team;
};

const confirmWinner = async () => {
  if (!selectedWinner.value || !idTorneo) {
    Swal.fire('Error', 'No se ha seleccionado un ganador o el ID del torneo no está disponible.', 'error');
    return;
  }
  try {
    const response = await axios.put(
      `http://localhost:8000/torneos/${idTorneo}/finalizar?id_ganador=${selectedWinner.value.id}`
    );
    Swal.fire('¡Torneo Finalizado!', response.data.mensaje, 'success');
    closeWinnerModal();
    location.reload();
  } catch (error) {
    const errorMessage = error.response?.data?.detail || "Hubo un error al finalizar el torneo.";
    Swal.fire('Error', errorMessage, 'error');
  }
};

const goToTournamentList = () => {
  router.push('/mis-torneos');
};

const toggleMobileMenu = () => {
  isMobileMenuOpen.value = !isMobileMenuOpen.value;
};

const changeView = (viewName) => {
  currentView.value = viewName;
  isMobileMenuOpen.value = false;
};

// --- CICLO DE VIDA ---
const checkCreatorAccess = async () => {
  try {
    // Primero, obtén la información del torneo
    const response = await axios.get(`http://localhost:8000/listar_torneo/${idTorneo}`);
    const torneo = response.data;
 
    // Verifica si el documento del usuario logueado coincide con el del creador del torneo
    if (movistore.usuario.documento !== torneo.creador.documento) {
      Swal.fire({
        title: 'Acceso Denegado ✋',
        text: 'Solo el creador del torneo puede ver esta página.',
        icon: 'error',
        background: '#1a1a1a',
        color: '#ffffff',
        confirmButtonColor: "#D4AF37"
      }).then(() => {
        router.push('/torneo_creados');
      });
      return false; // Detiene la ejecución del resto del mounted
    }
    return true; // Continúa con la carga de datos
  } catch (error) {
    console.error("Error al verificar el acceso al torneo:", error);
    Swal.fire({
      title: 'Error',
      text: 'No se pudo verificar la propiedad del torneo.',
      icon: 'error',
      background: '#1a1a1a',
      color: '#ffffff',
      confirmButtonColor: "#D4AF37"
    });
    router.push('/torneo_creados');
    return false;
  }
};

onMounted(async () => {
  // 1. Verifica el acceso del creador primero
  const hasAccess = await checkCreatorAccess();

  // 2. Si tiene acceso, carga el resto de los datos
  if (hasAccess && idTorneo) {
    fetchTournamentDetails();
    fetchTournamentInfo();
    fetchAvailableTeams();
    fetchEliminatedTeams();
    fetchScheduledMatches();
  }
});
</script>
<style scoped>
/* Estilos globales y reutilizables */
.welcome-message,
.tournament-message {
  font-size: 1.5em;
  font-weight: bold;
  color: #333;
  text-align: center;
  margin: 0;
  line-height: 1.2;
}

.welcome-message {
  margin-bottom: 0.2em;
}

.tournament-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #000000 0%, #1A1A1A 100%);
  color: #FFFFFF;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  position: relative;
  overflow-x: hidden;
  padding-top: 100px;
  padding-bottom: 150px;
}

/* Header principal */
.header {
  background: linear-gradient(135deg, #000000 0%, #2C2C2C 50%, #1A1A1A 100%);
  padding: 2rem 1.5rem;
  text-align: center;
  border-bottom: 4px solid #D4AF37;
  position: relative;
  box-shadow: 0 4px 20px rgba(212, 175, 55, 0.2);
}

.header::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='60' height='60' viewBox='0 0 60 60'%3E%3Cg fill-opacity='0.03'%3E%3Cpath fill='%23D4AF37' d='M30 30c0-11.046 8.954-20 20-20s20 8.954 20 20-8.954 20-20 20-20-8.954-20-20z'/%3E%3C/g%3E%3C/svg%3E") repeat;
  opacity: 0.1;
  pointer-events: none;
}

.welcome-message,
.tournament-message {
  font-size: 1.8rem;
  font-weight: 700;
  text-align: center;
  margin: 0.3rem 0;
  line-height: 1.3;
  text-shadow: 2px 2px 8px rgba(0, 0, 0, 0.7);
  position: relative;
  z-index: 1;
}

.welcome-message {
  color: #CCCCCC;
  font-size: 1.6rem;
}

.tournament-message {
  color: #FFFFFF;
  font-weight: 800;
}

.subtitle {
  display: flex;
  align-items: center;
  justify-content: center;
  margin-top: 1rem;
  font-size: 1.4rem;
  font-weight: 600;
  color: #D4AF37;
  text-shadow: 1px 1px 4px rgba(0, 0, 0, 0.5);
  position: relative;
  z-index: 1;
}

.trophy-icon {
  margin-right: 12px;
  font-size: 2.2rem;
  filter: drop-shadow(0 0 8px rgba(212, 175, 55, 0.6));
  animation: trophyPulse 2s ease-in-out infinite;
}

@keyframes trophyPulse {
  0%,
  100% {
    transform: scale(1);
  }

  50% {
    transform: scale(1.1);
  }
}

/* Botón volver */
.btn-volver {
  position: fixed;
  top: 20px;
  left: 20px;
  background: linear-gradient(135deg, #2C2C2C 0%, #1A1A1A 100%);
  color: #D4AF37;
  border: 2px solid #D4AF37;
  padding: 12px 24px;
  border-radius: 25px;
  cursor: pointer;
  font-weight: 600;
  font-size: 0.95rem;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
  z-index: 100;
}

.btn-volver:hover {
  background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%);
  color: #000000;
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.4);
}

/* Navegación por pestañas y menú móvil */
.main-nav {
  position: fixed;
  top: 20px;
  right: 20px;
  z-index: 101;
  display: flex;
  justify-content: flex-end;
  align-items: center;
}

.mobile-menu-btn {
  background: linear-gradient(135deg, #2C2C2C 0%, #1A1A1A 100%);
  border: 2px solid #D4AF37;
  padding: 12px;
  border-radius: 25px;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  gap: 5px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
}

.icon-bar {
  width: 25px;
  height: 3px;
  background-color: #D4AF37;
  transition: all 0.3s ease;
}
  
.nav-tabs {
  position: absolute;
  top: 100%;
  right: 0;
  display: none;
  flex-direction: column;
  background: linear-gradient(135deg, #2C2C2C 0%, #1A1A1A 100%);
  border: 2px solid #D4AF37;
  border-radius: 10px;
  padding: 15px;
  gap: 10px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
  width: 250px;
  transform: translateY(10px);
  opacity: 0;
  transition: transform 0.3s ease, opacity 0.3s ease;
}

.nav-tabs.is-open {
  display: flex;
  transform: translateY(0);
  opacity: 1;
}

.nav-btn {
  flex: 1;
  padding: 18px 24px;
  background: none;
  border: none;
  color: #CCCCCC;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  white-space: nowrap;
  position: relative;
  font-weight: 600;
  font-size: 1rem;
  border-bottom: 3px solid transparent;
  text-align: left;
}

.nav-btn::before {
  content: '';
  position: absolute;
  top: 0;
  left: 50%;
  width: 0;
  height: 2px;
  background: #D4AF37;
  transition: all 0.3s ease;
  transform: translateX(-50%);
}

.nav-btn:hover {
  background: linear-gradient(180deg, transparent 0%, rgba(212, 175, 55, 0.1) 100%);
  color: #D4AF37;
}

.nav-btn:hover::before {
  width: 80%;
}

.nav-btn.active {
  background: linear-gradient(180deg, #D4AF37 0%, #B8860B 100%);
  color: #000000;
  font-weight: 700;
  border-bottom-color: #8B7500;
}

.nav-btn.active::before {
  width: 100%;
  background: #8B7500;
}

.badge {
  position: absolute;
  top: 8px;
  right: 8px;
  background: linear-gradient(135deg, #EF4444 0%, #DC2626 100%);
  color: #FFFFFF;
  border-radius: 50%;
  padding: 4px 8px;
  font-size: 0.7rem;
  min-width: 20px;
  height: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  box-shadow: 0 2px 8px rgba(239, 68, 68, 0.4);
  animation: badgePulse 1.5s ease-in-out infinite;
}

@keyframes badgePulse {
  0%,
  100% {
    transform: scale(1);
  }

  50% {
    transform: scale(1.1);
  }
}

/* Contenido principal */
.main-content {
  padding: 2rem;
  min-height: 60vh;
  position: relative;
  margin-top: 80px;
  max-width: 100%;
  width: 100%;
  box-sizing: border-box;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
  padding-bottom: 1rem;
  border-bottom: 2px solid #444444;
  position: relative;
  width: 100%;
}

.section-header::after {
  content: '';
  position: absolute;
  bottom: -2px;
  left: 0;
  width: 60px;
  height: 2px;
  background: #D4AF37;
}

.section-header h2 {
  color: #D4AF37;
  margin: 0;
  font-size: 2rem;
  font-weight: 700;
  text-shadow: 1px 1px 4px rgba(0, 0, 0, 0.5);
}

.teams-count,
.selected-count,
.matches-count,
.eliminated-count {
  background: linear-gradient(135deg, #2C2C2C 0%, #444444 100%);
  color: #D4AF37;
  padding: 8px 16px;
  border-radius: 20px;
  font-size: 0.9rem;
  font-weight: 600;
  border: 1px solid #D4AF37;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
}

/* Estilos del buscador */
.search-container {
  margin-bottom: 2rem;
  width: 100%;
  display: flex;
  justify-content: center;
}

.search-box {
  position: relative;
  max-width: 500px;
  width: 100%;
  display: flex;
  align-items: center;
  background: linear-gradient(135deg, #2C2C2C 0%, #1A1A1A 100%);
  border: 2px solid #444444;
  border-radius: 30px;
  overflow: hidden;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.search-box:focus-within {
  border-color: #D4AF37;
  box-shadow: 0 0 20px rgba(212, 175, 55, 0.3);
  transform: translateY(-2px);
}

.search-icon {
  padding: 0 15px;
  color: #D4AF37;
  font-size: 1.2rem;
  display: flex;
  align-items: center;
}

.search-input {
  flex: 1;
  padding: 16px 0;
  background: transparent;
  border: none;
  color: #FFFFFF;
  font-size: 1rem;
  font-weight: 500;
  outline: none;
}

.search-input::placeholder {
  color: #999999;
  font-style: italic;
}

.clear-search-btn {
  padding: 0 15px;
  background: none;
  border: none;
  color: #999999;
  cursor: pointer;
  font-size: 1.2rem;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
}

.clear-search-btn:hover {
  color: #D4AF37;
  transform: scale(1.1);
}

/* Vista de equipos */
.teams-view {
  animation: fadeInUp 0.6s ease-out;
  width: 100%;
}

.teams-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 1.5rem;
  margin-bottom: 2rem;
  width: 100%;
}

.team-card {
  background: linear-gradient(145deg, #2C2C2C 0%, #1A1A1A 100%);
  border: 2px solid #444444;
  border-radius: 16px;
  padding: 1.5rem;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.team-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(212, 175, 55, 0.1), transparent);
  transition: left 0.5s;
}

.team-card:hover {
  border-color: #D4AF37;
  transform: translateY(-8px) scale(1.02);
  box-shadow: 0 15px 35px rgba(212, 175, 55, 0.2);
}

.team-card:hover::before {
  left: 100%;
}

.team-card.eliminated {
  opacity: 0.6;
  border-color: #666666;
  background: linear-gradient(145deg, #444444 0%, #2C2C2C 100%);
}

.team-logo-img {
  width: 64px;
  height: 64px;
  object-fit: cover;
  border-radius: 50%;
  border: 3px solid #D4AF37;
  margin-bottom: 1rem;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
}

.team-logo-img.large {
  width: 96px;
  height: 96px;
  border-width: 4px;
}

.team-logo-img:hover {
  transform: scale(1.1);
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.4);
}

.team-name {
  font-weight: 700;
  color: #FFFFFF;
  font-size: 1.1rem;
  text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.5);
}

.eliminated-badge {
  position: absolute;
  top: -8px;
  right: -8px;
  background: linear-gradient(135deg, #EF4444 0%, #DC2626 100%);
  color: #FFFFFF;
  padding: 6px 12px;
  border-radius: 15px;
  font-size: 0.7rem;
  font-weight: 700;
  box-shadow: 0 2px 8px rgba(239, 68, 68, 0.4);
}

.expand-btn {
  display: block;
  margin: 2rem auto;
  padding: 14px 32px;
  background: linear-gradient(135deg, #2C2C2C 0%, #444444 100%);
  border: 2px solid #D4AF37;
  border-radius: 30px;
  color: #D4AF37;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  font-weight: 700;
  font-size: 1rem;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.expand-btn:hover {
  background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%);
  color: #000000;
  transform: translateY(-3px);
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.3);
}

.chevron {
  margin-left: 8px;
  font-weight: 700;
  transition: transform 0.3s ease;
}

.expand-btn:hover .chevron {
  transform: translateY(2px);
}

/* Vista de sala de enfrentamiento */
.matchroom-view {
  animation: fadeInUp 0.6s ease-out;
  width: 100%;
}

.empty-state {
  text-align: center;
  padding: 4rem 2rem;
  color: #666666;
  background: linear-gradient(135deg, #1A1A1A 0%, #2C2C2C 100%);
  border-radius: 20px;
  border: 2px dashed #444444;
  margin: 2rem 0;
  width: 100%;
  box-sizing: border-box;
}

.empty-icon {
  font-size: 5rem;
  margin-bottom: 1.5rem;
  opacity: 0.7;
  filter: grayscale(50%);
}

.empty-state p {
  font-size: 1.1rem;
  font-weight: 500;
}

.selected-teams {
  background: linear-gradient(135deg, #1A1A1A 0%, #2C2C2C 100%);
  border-radius: 20px;
  padding: 2.5rem;
  border: 2px solid #D4AF37;
  box-shadow: 0 8px 30px rgba(212, 175, 55, 0.1);
  position: relative;
  overflow: hidden;
  width: 100%;
  box-sizing: border-box;
}

.selected-teams::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: linear-gradient(90deg, #D4AF37, #B8860B, #D4AF37);
  animation: shimmer 2s linear infinite;
}

@keyframes shimmer {
  0% {
    transform: translateX(-100%);
  }

  100% {
    transform: translateX(100%);
  }
}

.team-vs-container {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 2rem;
  margin-bottom: 2rem;
  flex-wrap: wrap;
  width: 100%;
}

.selected-team {
  background: linear-gradient(145deg, #2C2C2C 0%, #1A1A1A 100%);
  border: 3px solid #D4AF37;
  border-radius: 16px;
  padding: 2rem;
  text-align: center;
  position: relative;
  min-width: 180px;
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.2);
  animation: teamSelect 0.5s ease-out;
}

@keyframes teamSelect {
  from {
    transform: scale(0.8);
    opacity: 0;
  }

  to {
    transform: scale(1);
    opacity: 1;
  }
}

.remove-btn {
  position: absolute;
  top: -12px;
  right: -12px;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: linear-gradient(135deg, #EF4444 0%, #DC2626 100%);
  border: 2px solid #FFFFFF;
  color: #FFFFFF;
  cursor: pointer;
  font-weight: 700;
  font-size: 1rem;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(239, 68, 68, 0.3);
}

.remove-btn:hover {
  transform: scale(1.2);
  box-shadow: 0 6px 20px rgba(239, 68, 68, 0.5);
}

.vs-divider {
  font-size: 2.5rem;
  font-weight: 900;
  color: #D4AF37;
  background: linear-gradient(135deg, #2C2C2C 0%, #1A1A1A 100%);
  padding: 20px 24px;
  border-radius: 50%;
  border: 4px solid #D4AF37;
  text-shadow: 2px 2px 8px rgba(0, 0, 0, 0.7);
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.3);
  animation: vsAnimation 1s ease-in-out infinite alternate;
}

@keyframes vsAnimation {
  from {
    transform: scale(1);
  }

  to {
    transform: scale(1.05);
  }
}

.match-details-inputs {
  display: flex;
  gap: 1rem;
  margin: 2rem 0;
  justify-content: center;
  flex-wrap: wrap;
  width: 100%;
}

.date-input,
.time-input {
  padding: 12px 16px;
  border: 2px solid #D4AF37;
  border-radius: 12px;
  background: #2C2C2C;
  color: #FFFFFF;
  font-size: 1rem;
  font-weight: 500;
  min-width: 160px;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.date-input:focus,
.time-input:focus {
  outline: none;
  border-color: #B8860B;
  box-shadow: 0 0 15px rgba(212, 175, 55, 0.3);
  transform: translateY(-2px);
}

.schedule-btn {
  display: block;
  margin: 2rem auto 0;
  padding: 16px 48px;
  background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%);
  border: none;
  border-radius: 30px;
  color: #000000;
  font-weight: 700;
  font-size: 1.2rem;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.3);
  text-transform: uppercase;
  letter-spacing: 1px;
}

.schedule-btn:hover {
  transform: translateY(-4px) scale(1.05);
  box-shadow: 0 15px 40px rgba(212, 175, 55, 0.4);
}

.schedule-btn:active {
  transform: translateY(-2px) scale(1.02);
}

/* Vista de torneo finalizado */
.tournament-finished-view {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 4rem 2rem;
  background: linear-gradient(135deg, #22C55E 10%, #059669 90%);
  border-radius: 20px;
  box-shadow: 0 15px 40px rgba(34, 197, 94, 0.2);
  text-align: center;
  margin: 2rem auto;
  max-width: 100%;
  width: 100%;
  box-sizing: border-box;
  animation: fadeInScale 0.8s ease-out;
}

@keyframes fadeInScale {
  from {
    opacity: 0;
    transform: scale(0.9) translateY(20px);
  }

  to {
    opacity: 1;
    transform: scale(1) translateY(0);
  }
}

.finished-icon {
  font-size: 6rem;
  margin-bottom: 2rem;
  animation: celebrationBounce 1s ease-in-out infinite alternate;
}

@keyframes celebrationBounce {
  from {
    transform: translateY(0);
  }

  to {
    transform: translateY(-10px);
  }
}

.tournament-finished-view h2 {
  font-size: 3rem;
  color: #FFFFFF;
  margin-bottom: 1.5rem;
  font-weight: 900;
  text-shadow: 2px 2px 8px rgba(0, 0, 0, 0.5);
}

.tournament-finished-view p {
  font-size: 1.3rem;
  color: #FFFFFF;
  margin-bottom: 2rem;
  font-weight: 500;
}

.winner-name {
  font-weight: 900;
  color: #D4AF37;
  font-size: 1.6em;
  text-shadow: 2px 2px 8px rgba(0, 0, 0, 0.7);
}

/* Controles del torneo */
.tournament-controls {
  padding: 2rem;
  background: linear-gradient(135deg, #000000 0%, #1A1A1A 100%);
  border-top: 3px solid #D4AF37;
  box-shadow: 0 -4px 20px rgba(0, 0, 0, 0.3);
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  z-index: 100;
  width: 100%;
  box-sizing: border-box;
}

.finalize-btn {
  display: block;
  margin: 0 auto 2rem;
  padding: 18px 48px;
  background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%);
  border: none;
  border-radius: 30px;
  color: #000000;
  font-weight: 700;
  font-size: 1.3rem;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.3);
  text-transform: uppercase;
  letter-spacing: 1px;
}

.finalize-btn:hover {
  transform: translateY(-4px) scale(1.05);
  box-shadow: 0 15px 40px rgba(212, 175, 55, 0.4);
}

.finalize-btn:active {
  transform: translateY(-2px) scale(1.02);
}

.bottom-controls {
  display: flex;
  gap: 1rem;
  justify-content: center;
  flex-wrap: wrap;
  width: 100%;
}

.control-btn {
  padding: 12px 24px;
  border: 2px solid #666666;
  border-radius: 25px;
  background: linear-gradient(135deg, #2C2C2C 0%, #1A1A1A 100%);
  color: #CCCCCC;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  font-weight: 600;
  font-size: 0.95rem;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.control-btn:hover {
  border-color: #D4AF37;
  color: #D4AF37;
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(212, 175, 55, 0.2);
}

.control-btn.secondary:hover {
  background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%);
  color: #000000;
}

/* Modales */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.8);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  animation: fadeInOverlay 0.3s ease-out;
}

@keyframes fadeInOverlay {
  from {
    opacity: 0;
  }

  to {
    opacity: 1;
  }
}

.modal {
  background: linear-gradient(145deg, #1A1A1A 0%, #000000 100%);
  border: 3px solid #D4AF37;
  border-radius: 20px;
  padding: 0;
  max-width: 600px;
  width: 90%;
  max-height: 90vh;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
  color: #FFFFFF;
  animation: modalSlideIn 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  box-sizing: border-box;
}

@keyframes modalSlideIn {
  from {
    opacity: 0;
    transform: scale(0.9) translateY(-50px);
  }

  to {
    opacity: 1;
    transform: scale(1) translateY(0);
  }
}

.modal.tournament-info-modal {
  max-width: 900px;
}

.modal-header {
  background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%);
  color: #000000;
  padding: 1.5rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-radius: 17px 17px 0 0;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
}

.modal-header h3 {
  margin: 0;
  font-weight: 700;
  font-size: 1.4rem;
  text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.2);
}

.close-btn {
  background: none;
  border: none;
  color: #000000;
  font-size: 2rem;
  cursor: pointer;
  padding: 0;
  width: 36px;
  height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  transition: all 0.3s ease;
  font-weight: 700;
}

.close-btn:hover {
  background: rgba(0, 0, 0, 0.2);
  transform: scale(1.1);
}

.modal-content {
  padding: 2rem;
  flex-grow: 1;
}

.modal-content.info-content {
  padding: 2rem 2.5rem;
}

.team-info {
  text-align: center;
  padding: 1rem 0;
}

.team-details {
  margin-top: 1.5rem;
  text-align: left;
}

.team-details p {
  margin: 1rem 0;
  color: #CCCCCC;
  font-size: 1.1rem;
  font-weight: 500;
}

.team-details strong {
  color: #D4AF37;
  font-weight: 700;
  font-size: 1.05em;
}

.modal-actions {
  padding: 2rem;
  display: flex;
  gap: 1rem;
  justify-content: center;
  border-top: 2px solid #444444;
  background: linear-gradient(135deg, #2C2C2C 0%, #1A1A1A 100%);
  border-radius: 0 0 17px 17px;
}

.action-btn {
  padding: 12px 24px;
  border: none;
  border-radius: 25px;
  cursor: pointer;
  font-weight: 700;
  font-size: 1rem;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  min-width: 120px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.action-btn.primary {
  background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%);
  color: #000000;
}

.action-btn.primary:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.4);
}

.action-btn.danger {
  background: linear-gradient(135deg, #EF4444 0%, #DC2626 100%);
  color: #FFFFFF;
}

.action-btn.danger:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 25px rgba(239, 68, 68, 0.4);
}

.action-btn.secondary {
  background: linear-gradient(135deg, #666666 0%, #444444 100%);
  color: #FFFFFF;
}

.action-btn.secondary:hover {
  background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%);
  color: #000000;
  transform: translateY(-3px);
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.4);
}

/* Información del torneo en modal */
.info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 2rem;
  width: 100%;
}

.info-section {
  background: linear-gradient(135deg, #2C2C2C 0%, #1A1A1A 100%);
  padding: 2rem;
  border-radius: 16px;
  border: 2px solid #444444;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.info-section:hover {
  border-color: #D4AF37;
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.1);
}

.full-width {
  grid-column: 1 / -1;
}

.section-title {
  color: #D4AF37;
  border-bottom: 3px solid #D4AF37;
  padding-bottom: 0.8rem;
  margin-bottom: 1.5rem;
  font-size: 1.3rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.info-item {
  margin-bottom: 1rem;
  font-size: 1rem;
  color: #FFFFFF;
  line-height: 1.5;
  font-weight: 500;
}

.info-item strong {
  color: #D4AF37;
  font-weight: 700;
  font-size: 1.05em;
}

.logo-section {
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.tournament-logo {
  width: 140px;
  height: 140px;
  border-radius: 50%;
  object-fit: cover;
  border: 4px solid #D4AF37;
  margin-bottom: 1.5rem;
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.3);
  transition: all 0.3s ease;
}

.tournament-logo:hover {
  transform: scale(1.05);
  box-shadow: 0 12px 35px rgba(212, 175, 55, 0.4);
}

.creator-info {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  margin-top: 1.5rem;
  padding: 1rem;
  background: linear-gradient(135deg, #000000 0%, #2C2C2C 100%);
  border-radius: 12px;
  border: 1px solid #D4AF37;
}

.creator-image {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #D4AF37;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
}

.creator-image:hover {
  transform: scale(1.1);
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.4);
}

.creator-details .info-item {
  margin-bottom: 0.5rem;
}

.details-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.5rem;
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  background: linear-gradient(135deg, #000000 0%, #2C2C2C 100%);
  border-radius: 12px;
  border: 1px solid #D4AF37;
  transition: all 0.3s ease;
}

.detail-item:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(212, 175, 55, 0.1);
}

.detail-icon {
  font-size: 2rem;
  color: #D4AF37;
  filter: drop-shadow(0 0 8px rgba(212, 175, 55, 0.4));
}

.rules-container {
  margin-top: 1.5rem;
  padding: 1.5rem;
  background: linear-gradient(135deg, #000000 0%, #2C2C2C 100%);
  border-radius: 12px;
  border: 2px solid #D4AF37;
}

.rules-text {
  font-style: italic;
  font-size: 1rem;
  white-space: pre-wrap;
  color: #CCCCCC;
  line-height: 1.6;
  margin-top: 1rem;
}

.additional-info-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
}

.info-group {
  padding: 1rem;
  background: linear-gradient(135deg, #000000 0%, #2C2C2C 100%);
  border-radius: 12px;
  border: 1px solid #D4AF37;
}

.court-image {
  width: 100%;
  max-height: 250px;
  object-fit: cover;
  border-radius: 12px;
  border: 3px solid #D4AF37;
  margin-top: 1rem;
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.2);
  transition: all 0.3s ease;
}

.court-image:hover {
  transform: scale(1.02);
  box-shadow: 0 12px 35px rgba(212, 175, 55, 0.3);
}

.loading-state {
  text-align: center;
  padding: 4rem 2rem;
  font-style: italic;
  opacity: 0.8;
  color: #666666;
  font-size: 1.2rem;
}

/* Selección de ganador */
.winner-announcement {
  text-align: center;
  padding: 2rem;
}

.winner-icon {
  font-size: 6rem;
  margin-bottom: 2rem;
  animation: celebrationBounce 1s ease-in-out infinite alternate;
}

.winner-announcement h2 {
  color: #D4AF37;
  font-size: 2.5rem;
  font-weight: 900;
  margin-bottom: 2rem;
  text-shadow: 2px 2px 8px rgba(0, 0, 0, 0.5);
}

.winner-team {
  background: linear-gradient(135deg, #2C2C2C 0%, #1A1A1A 100%);
  border: 3px solid #D4AF37;
  border-radius: 20px;
  padding: 2rem;
  margin: 2rem 0;
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.3);
}

.select-winner {
  text-align: center;
  padding: 2rem;
}

.select-winner p {
  font-size: 1.3rem;
  color: #FFFFFF;
  margin-bottom: 2rem;
  font-weight: 600;
}

.winner-options {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
  gap: 1.5rem;
  margin: 2rem 0;
}

.winner-option {
  background: linear-gradient(135deg, #2C2C2C 0%, #1A1A1A 100%);
  border: 2px solid #444444;
  border-radius: 16px;
  padding: 1.5rem;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  text-align: center;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.winner-option:hover {
  border-color: #D4AF37;
  transform: translateY(-5px) scale(1.02);
  box-shadow: 0 12px 30px rgba(212, 175, 55, 0.2);
}

.winner-option.selected {
  border-color: #D4AF37;
  background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%);
  color: #000000;
  transform: translateY(-5px) scale(1.05);
  box-shadow: 0 15px 35px rgba(212, 175, 55, 0.4);
}

.winner-option .team-name {
  font-weight: 700;
  font-size: 1.1rem;
}

/* Animaciones generales */
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }

  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Estilos para equipos seleccionados */
.team-card.is-selected {
  background: linear-gradient(145deg, #D4AF37 0%, #B8860B 100%);
  border-color: #FFD700;
  transform: translateY(-10px) scale(1.05);
  box-shadow: 0 20px 50px rgba(212, 175, 55, 0.6), 0 0 30px rgba(255, 215, 0, 0.5);
  animation: pulsate-gold 2s ease-in-out infinite alternate;
}

.team-card.is-selected .team-name {
  color: #1a1a1a;
  text-shadow: 1px 1px 3px rgba(255, 255, 255, 0.5);
}

.team-card.is-selected .team-logo-img {
  border-color: #1a1a1a;
}

@keyframes pulsate-gold {
  0% {
    transform: translateY(-10px) scale(1.05);
    box-shadow: 0 20px 50px rgba(212, 175, 55, 0.6), 0 0 30px rgba(255, 215, 0, 0.5);
  }
  100% {
    transform: translateY(-8px) scale(1.06);
    box-shadow: 0 25px 60px rgba(212, 175, 55, 0.8), 0 0 40px rgba(255, 215, 0, 0.8);
  }
}

/* Media queries para responsividad */
@media (max-width: 1024px) {
  .info-grid {
    grid-template-columns: 1fr;
  }

  .details-grid {
    grid-template-columns: 1fr;
  }

  .additional-info-grid {
    grid-template-columns: 1fr;
  }
  
  .main-content {
    padding: 1.5rem;
  }
  
  .search-container {
    padding: 0 1rem;
  }
}

@media (max-width: 768px) {
  .header {
    padding: 1.5rem 1rem;
  }

  .welcome-message,
  .tournament-message {
    font-size: 1.4rem;
  }

  .subtitle {
    font-size: 1.2rem;
  }

  .trophy-icon {
    font-size: 1.8rem;
  }

  .main-content {
    padding: 1rem;
    max-width: 100%;
  }

  .nav-tabs {
    width: 280px;
  }

  .nav-btn {
    padding: 16px 20px;
    font-size: 0.95rem;
  }

  .btn-volver {
    z-index: 102;
    top: 20px;
    left: 20px;
    position: fixed;
  }

  .tournament-controls {
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;
    z-index: 100;
    padding: 1.5rem 1rem;
  }

  .teams-grid {
    grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
    gap: 1rem;
  }

  .team-vs-container {
    flex-direction: column;
    gap: 1.5rem;
  }

  .vs-divider {
    order: 2;
    font-size: 2rem;
    padding: 16px 20px;
  }

  .selected-teams {
    padding: 2rem 1.5rem;
  }

  .match-details-inputs {
    flex-direction: column;
    align-items: center;
  }

  .date-input,
  .time-input {
    min-width: 200px;
    width: 100%;
  }

  .bottom-controls {
    flex-direction: row;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
  }

  .control-btn {
    min-width: unset;
    padding: 12px 8px;
    font-size: 0.8rem;
  }

  .modal {
    width: 95%;
    margin: 1rem;
    max-height: 95vh;
  }

  .modal-actions {
    flex-direction: column;
    gap: 0.8rem;
  }

  .action-btn {
    width: 100%;
    min-width: auto;
  }

  .winner-options {
    grid-template-columns: 1fr;
    gap: 1rem;
  }

  .section-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }

  .section-header h2 {
    font-size: 1.6rem;
  }

  .search-container {
    margin-bottom: 1.5rem;
  }

  .search-box {
    max-width: 100%;
  }
}

@media (max-width: 480px) {
  .main-content {
    padding: 1rem 0.5rem;
    margin-top: 60px;
  }

  .header {
    padding: 1rem;
  }

  .welcome-message,
  .tournament-message {
    font-size: 1.2rem;
  }

  .subtitle {
    font-size: 1rem;
  }

  .trophy-icon {
    font-size: 1.5rem;
    margin-right: 8px;
  }

  .teams-grid {
    grid-template-columns: 1fr;
    gap: 1rem;
  }

  .team-card {
    padding: 1rem;
  }

  .team-logo-img {
    width: 48px;
    height: 48px;
  }

  .selected-teams {
    padding: 1.5rem 1rem;
  }

  .schedule-btn {
    padding: 14px 32px;
    font-size: 1rem;
  }

  .finalize-btn {
    padding: 16px 32px;
    font-size: 1.1rem;
  }

  .modal-content {
    padding: 1.5rem;
  }

  .modal-content.info-content {
    padding: 1.5rem;
  }

  .tournament-logo {
    width: 100px;
    height: 100px;
  }

  .creator-info {
    flex-direction: column;
    text-align: center;
    gap: 1rem;
  }

  .creator-image {
    width: 60px;
    height: 60px;
  }

  .court-image {
    max-height: 200px;
  }

  .tournament-finished-view {
    padding: 3rem 1.5rem;
    max-width: 100%;
  }

  .tournament-finished-view h2 {
    font-size: 2.2rem;
  }

  .finished-icon {
    font-size: 4rem;
  }

  .search-input {
    font-size: 0.95rem;
    padding: 14px 0;
  }

  .search-box {
    border-radius: 25px;
  }

  .nav-tabs {
    width: 250px;
    right: -10px;
  }

  .tournament-controls {
    padding: 1rem;
  }

  .bottom-controls {
    gap: 0.3rem;
  }

  .control-btn {
    padding: 10px 6px;
    font-size: 0.75rem;
    min-width: 70px;
  }
}

/* Scrollbar personalizado */
::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}

::-webkit-scrollbar-track {
  background: #1A1A1A;
  border-radius: 4px;
}

::-webkit-scrollbar-thumb {
  background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%);
  border-radius: 4px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
}

::-webkit-scrollbar-thumb:hover {
  background: linear-gradient(135deg, #B8860B 0%, #8B7500 100%);
}

/* Focus states para accesibilidad */
.nav-btn:focus,
.team-card:focus,
.action-btn:focus,
.schedule-btn:focus,
.finalize-btn:focus,
.control-btn:focus,
.btn-volver:focus,
.search-input:focus {
  outline: 3px solid #D4AF37;
  outline-offset: 2px;
}

.date-input:focus,
.time-input:focus {
  outline: 2px solid #D4AF37;
  outline-offset: 1px;
}

/* Asegurar que todos los contenedores principales tengan 100% de ancho */
.teams-view,
.matchroom-view,
.tournament-finished-view {
  width: 100%;
  max-width: 100%;
  box-sizing: border-box;
}

.teams-grid {
  width: 100%;
  max-width: 100%;
}

.selected-teams,
.empty-state {
  width: 100%;
  max-width: 100%;
  box-sizing: border-box;
}

/* Mejoras para el buscador en mobile */
@media (max-width: 768px) {
  .search-container {
    padding: 0;
  }

  .search-box {
    margin: 0 1rem;
    max-width: calc(100% - 2rem);
  }
}

@media (max-width: 480px) {
  .search-box {
    margin: 0 0.5rem;
    max-width: calc(100% - 1rem);
  }

  .search-input {
    padding: 12px 0;
  }

  .search-icon,
  .clear-search-btn {
    padding: 0 12px;
  }
}
</style>