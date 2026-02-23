<template>
  <div class="tournament-finale">
    <div class="cinematic-bg">
      <div class="smoke-overlay"></div>
      <div class="battle-scars"></div>
    </div>
    <header class="tournament-header">
      <div class="tournament-info">
        <img :src="getImagenUrl(tournament.logo)" alt="Logo Torneo" class="tournament-logo" v-if="tournament.logo">
        <img src="https://via.placeholder.com/80x80/FFD700/000000?text=T" alt="Logo Torneo Placeholder" class="tournament-logo" v-else>
        <div class="tournament-details">
          <h1 class="tournament-name">{{ tournament.nombre }}</h1>
          <p class="tournament-subtitle">Guerreros del barrio</p>
        </div>
      </div>
      <div class="creator-info" v-if="tournament.creador" @click="goToCreatorProfile">
        <img :src="getImagenUrl(tournament.creador.imagen)" alt="Logo Creador" class="creator-logo" v-if="tournament.creador.imagen">
        <img src="https://via.placeholder.com/50x50/C0C0C0/000000?text=C" alt="Logo Creador Placeholder" class="creator-logo" v-else>
        <span class="creator-name">{{ tournament.creador.nombre }}</span>
      </div>
    </header>
    <div class="defeated-battlefield">
      <div v-for="(team, index) in defeatedTeams" :key="team.id"
           class="fallen-team"
           :style="getFallenTeamPosition(index)">
        <img :src="getImagenUrl(team.logo)" :alt="team.nombre" class="fallen-logo" v-if="team.logo">
        <img src="https://via.placeholder.com/80x80/696969/000000?text=EQ" alt="Logo Equipo Placeholder" class="fallen-logo" v-else>
        <span class="fallen-name">{{ team.nombre }}</span>
        <div class="defeat-shroud"></div>
      </div>
    </div>
    <div class="champion-throne">
      <div class="victory-crown">
        <svg viewBox="0 0 120 80" class="crown-imperial">
          <defs>
            <linearGradient id="imperialGold" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" style="stop-color:#FFD700"/>
              <stop offset="30%" style="stop-color:#FFA500"/>
              <stop offset="70%" style="stop-color:#FFD700"/>
              <stop offset="100%" style="stop-color:#B8860B"/>
            </linearGradient>
          </defs>
          <path d="M10 60 L25 30 L35 45 L45 25 L55 40 L65 20 L75 45 L85 30 L100 60 L95 70 L15 70 Z"
                fill="url(#imperialGold)" stroke="#8B7355" stroke-width="2"/>
          <circle cx="35" cy="40" r="4" fill="#DC143C"/>
          <circle cx="60" cy="35" r="5" fill="#4169E1"/>
          <circle cx="85" cy="40" r="4" fill="#DC143C"/>
          <rect x="57" y="25" width="6" height="15" fill="url(#imperialGold)"/>
        </svg>
      </div>
      <div class="champion-shield" v-if="champion.logo">
        <div class="shield-glow"></div>
        <img :src="getImagenUrl(champion.logo)" :alt="champion.nombre" class="champion-emblem">
        <div class="victory-aura"></div>
      </div>
        <div class="champion-shield" v-else>
        <div class="shield-glow"></div>
        <img src="https://via.placeholder.com/150x150/000000/FFFFFF?text=Campeon" alt="Campeon Placeholder" class="champion-emblem">
        <div class="victory-aura"></div>
      </div>
      <div class="champion-proclamation" v-if="champion.nombre">
        <h2 class="champion-title" @click="goToWinnerTeamInspection">{{ champion.nombre }}</h2>
        <div class="divider-line"></div>
      <h3 class="victory-declaration">REY DE LA CANCHA</h3>
      <p class="battle-summary">Desde la primera patada hasta el último silbato, luchó como un guerrero y se coronó como el orgullo del barrio</p>
      </div>
    </div>
    <div class="action-buttons">
      <button @click="goBack" class="btn btn-exit">
        <svg class="icon" viewBox="0 0 24 24" fill="currentColor">
          <path d="M19 7v4H5.83l3.58-3.59L8 6l-6 6 6 6 1.41-1.41L5.83 13H19v4l5-5-5-5z"/>
        </svg>
        Salir
      </button>
      <button @click="toggleInfo" class="btn btn-info">
        <svg class="icon" viewBox="0 0 24 24" fill="currentColor">
          <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-6h2v6zm0-8h-2V7h2v2z"/>
        </svg>
        Información
      </button>
      <button @click="goToHistory" class="btn btn-secondary">
        <svg class="icon" viewBox="0 0 24 24" fill="currentColor">
          <path d="M13 3c-4.97 0-9 4.03-9 9H1l3.89 3.89.07.14L9 12H6c0-3.87 3.13-7 7-7s7 3.13 7 7-3.13 7-7 7c-1.93 0-3.68-.79-4.94-2.06l-1.42 1.42C8.27 19.99 10.51 21 13 21c4.97 0 9-4.03 9-9s-4.03-9-9-9zm-1 5v5l4.28 2.54.72-1.21-3.5-2.08V8H12z"/>
        </svg>
        Historial
      </button>
      <button @click="toggleParticipantsModal" class="btn btn-secondary">
        <svg class="icon" viewBox="0 0 24 24" fill="currentColor">
          <path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/>
        </svg>
        Participantes
      </button>
    </div>
    <transition name="modal">
      <div v-if="showInfo" class="modal-overlay" @click="toggleInfo">
        <div class="modal-content" @click.stop>
          <button @click="toggleInfo" class="modal-close">×</button>
          <h3 class="modal-title">Información del Torneo</h3>
          <div class="tournament-data" v-if="tournament">
            <div class="data-row">
              <span class="data-label">ID:</span>
              <span class="data-value">{{ tournament.id }}</span>
            </div>
            <div class="data-row">
              <span class="data-label">Tipo de Fútbol:</span>
              <span class="data-value">{{ tournament.tipo }}</span>
            </div>
            <div class="data-row">
              <span class="data-label">Fecha de Inicio:</span>
              <span class="data-value">{{ tournament.fecha_inicio }}</span>
            </div>
            <div class="data-row">
              <span class="data-label">Ubicación:</span>
              <span class="data-value">{{ tournament.ubicacion }}</span>
            </div>
            <div class="data-row">
              <span class="data-label">Ver en Maps:</span>
              <a :href="getMapsLink(tournament.ubicacion)" target="_blank" class="data-link" v-if="tournament.ubicacion">📍 Abrir ubicación</a>
              <span class="data-link" v-else>Ubicación no disponible</span>
            </div>
            <div class="data-row">
              <span class="data-label">Categoría:</span>
              <span class="data-value">{{ tournament.categorias }}</span>
            </div>
            <div class="data-row">
              <span class="data-label">Costo de Inscripción:</span>
              <span class="data-value">{{ formatCurrency(tournament.costo_inscripcion) }}</span>
            </div>
            <div class="data-row full-width">
              <span class="data-label">Premiación:</span>
              <span class="data-value">{{ tournament.premiacion }}</span>
            </div>
            <div class="data-row full-width">
              <span class="data-label">Reglas:</span>
              <span class="data-value">{{ tournament.reglas }}</span>
            </div>
          </div>
        </div>
      </div>
    </transition>
    <transition name="modal">
      <div v-if="showParticipantsModal" class="modal-overlay" @click="toggleParticipantsModal">
        <div class="modal-content" @click.stop>
          <button @click="toggleParticipantsModal" class="modal-close">×</button>
          <h3 class="modal-title">Participantes del Torneo</h3>
          <div class="participants-list" v-if="participants.length > 0">
            <div v-for="participant in participants" :key="participant.id"
                 class="participant-card"
                 @click="goToTeamInspection(participant.id)">
              <img :src="getImagenUrl(participant.logo)" :alt="participant.nombre" class="participant-logo" v-if="participant.logo">
              <img src="https://via.placeholder.com/60x60/C0C0C0/000000?text=EQ" alt="Logo Equipo Placeholder" class="participant-logo" v-else>
              <div class="participant-info">
                <span class="participant-name">{{ participant.nombre }}</span>
                <span :class="['participant-status', `status-${participant.estado.toLowerCase()}`]">{{ participant.estado }}</span>
              </div>
            </div>
          </div>
          <div v-else class="no-participants">
            <p>No se encontraron participantes.</p>
          </div>
        </div>
      </div>
    </transition>
  </div>
</template>
<script>
<<<<<<< HEAD:Frond-end/Barrio/src/components/ganadortorneo.vue
import axios from 'axios';
=======
import Headerapp from '../layout/Headerapp.vue';

>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/equipos/ganadortorneo.vue
export default {
  name: 'TournamentFinale',
  data() {
    return {
      showInfo: false,
      showParticipantsModal: false,
      tournament: {
        id: null,
        nombre: 'Cargando...',
        tipo: '',
        ubicacion: '',
        fecha_inicio: '',
        estado: '',
        logo: '',
        premiacion: '',
        categorias: '',
        costo_inscripcion: 0,
        reglas: '',
        creador: {
          documento: '',
          nombre: '',
          imagen: ''
        }
      },
      champion: {
        id: null,
        nombre: 'Cargando...',
        logo: ''
      },
      defeatedTeams: [],
      participants: []
    }
  },
  async mounted() {
    const idTorneo = this.$route.params.id_torneo;
    if (idTorneo) {
      console.log('ID de torneo obtenido de la URL:', idTorneo);
      try {
        const response = await axios.get(`http://localhost:8000/torneos/${idTorneo}/resultados_final`);
        const data = response.data;
        this.tournament = {
          id: data.torneo.id,
          nombre: data.torneo.nombre,
          tipo: data.torneo.tipo,
          ubicacion: data.torneo.ubicacion,
          fecha_inicio: data.torneo.fecha_inicio,
          estado: data.torneo.estado,
          logo: data.torneo.logo,
          premiacion: data.torneo.premiacion,
          categorias: data.torneo.categorias,
          costo_inscripcion: data.torneo.costo_inscripcion,
          reglas: data.torneo.reglas,
          creador: {
            documento: data.torneo.creador.documento,
            nombre: data.torneo.creador.nombre,
            imagen: data.torneo.creador.imagen
          }
        };
        this.champion = {
          id: data.ganador.id,
          nombre: data.ganador.nombre,
          logo: data.ganador.logo
        };
        this.defeatedTeams = data.perdedores.map(team => ({
          id: team.id,
          nombre: team.nombre,
          logo: team.logo
        }));
      } catch (error) {
        console.error('Error al obtener los datos del torneo:', error);
        this.tournament.nombre = 'Error al cargar el torneo';
        this.champion.nombre = 'No disponible';
        this.defeatedTeams = [];
      }
    } else {
      console.warn('No se pudo obtener el ID del torneo de la URL.');
      this.tournament.nombre = 'ID de Torneo no encontrado';
    }
  },
  methods: {
    getImagenUrl(path) {
      return path ? `http://127.0.0.1:8000/${path}` : "";
    },
    goBack() {
      this.$router.go(-1);
    },
    toggleInfo() {
      this.showInfo = !this.showInfo;
      if (this.showInfo) {
        this.fetchParticipants();
      }
    },
    toggleParticipantsModal() {
      this.showParticipantsModal = !this.showParticipantsModal;
      if (this.showParticipantsModal) {
        this.fetchParticipants();
      }
    },
    async fetchParticipants() {
      try {
        const idTorneo = this.$route.params.id_torneo;
        const response = await axios.get(`http://localhost:8000/torneos/${idTorneo}/participantes`);
        this.participants = response.data.filter(team =>
          ['ganador', 'aceptado', 'eliminado'].includes(team.estado.toLowerCase())
        );
      } catch (error) {
        console.error('Error al obtener los participantes del torneo:', error);
        this.participants = [];
      }
    },
    goToTeamInspection(teamId) {
      if (teamId) {
        this.showParticipantsModal = false; // Se cierra el modal antes de navegar
        this.$router.push(`/inspeccion_equipo/${teamId}`);
      } else {
        console.warn('No se pudo obtener el ID del equipo para la inspección.');
      }
    },
    goToWinnerTeamInspection() {
      if (this.champion.id) {
        this.$router.push(`/inspeccion_equipo/${this.champion.id}`);
      } else {
        console.warn('No se pudo obtener el ID del equipo ganador para la inspección.');
      }
    },
    goToCreatorProfile() {
      if (this.tournament.creador && this.tournament.creador.documento) {
        this.$router.push(`/perfiles/${this.tournament.creador.documento}`);
      } else {
        console.warn('No se pudo obtener el documento del creador para navegar al perfil.');
      }
    },
    goToHistory() {
      if (this.tournament.id) {
        this.$router.push(`/historial/${this.tournament.id}`);
      } else {
        console.warn('No se pudo obtener el ID del torneo para navegar al historial.');
      }
    },
    getFallenTeamPosition(index) {
      const positions = [
        { top: '15%', left: '8%', rotation: '-15deg' },
        { top: '25%', right: '12%', rotation: '20deg' },
        { top: '35%', left: '5%', rotation: '-25deg' },
        { top: '45%', right: '8%', rotation: '10deg' },
        { top: '55%', left: '10%', rotation: '-30deg' },
        { top: '65%', right: '15%', rotation: '25deg' },
        { top: '75%', left: '7%', rotation: '-10deg' },
        { top: '20%', right: '25%', rotation: '15deg' },
        { top: '70%', right: '5%', rotation: '-20deg' },
        { top: '40%', left: '25%', rotation: '35deg' }
      ];
      const pos = positions[index % positions.length];
      return {
        position: 'absolute',
        top: pos.top,
        left: pos.left,
        right: pos.right,
        transform: `rotate(${pos.rotation})`,
        zIndex: 1
      };
    },
    getMapsLink(ubicacion) {
      if (ubicacion) {
        return `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(ubicacion)}`;
      }
      return '#';
    },
    formatCurrency(value) {
      if (value === null || value === undefined) return '';
      return `$${new Intl.NumberFormat('es-CO', { minimumFractionDigits: 0 }).format(value)}`;
    }
  }
}
</script>

<style scoped>
.tournament-finale {
  height: 100vh;
  width: 100vw;
  background: linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 30%, #2a2a2a 70%, #1a1a1a 100%);
  position: relative;
  overflow-x: hidden;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  color: white;
  font-family: 'Georgia', serif;
}

.cinematic-bg {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 0;
}

.smoke-overlay {
  position: absolute;
  inset: 0;
  background: 
    radial-gradient(circle at 20% 80%, rgba(64, 64, 64, 0.4) 0%, transparent 50%),
    radial-gradient(circle at 80% 20%, rgba(64, 64, 64, 0.4) 0%, transparent 50%),
    radial-gradient(circle at 40% 40%, rgba(32, 32, 32, 0.5) 0%, transparent 60%);
  animation: smokeFlow 15s ease-in-out infinite alternate;
}

@keyframes smokeFlow {
  0% { opacity: 0.6; transform: scale(1) translateX(0); }
  50% { opacity: 0.4; transform: scale(1.05) translateX(-10px); }
  100% { opacity: 0.7; transform: scale(0.95) translateX(10px); }
}

.battle-scars {
  position: absolute;
  inset: 0;
  background: 
    linear-gradient(45deg, transparent 48%, rgba(139, 115, 85, 0.15) 49%, rgba(139, 115, 85, 0.15) 51%, transparent 52%),
    linear-gradient(-45deg, transparent 48%, rgba(139, 115, 85, 0.15) 49%, rgba(139, 115, 85, 0.15) 51%, transparent 52%);
  animation: battleScarsGlow 8s ease-in-out infinite alternate;
}

@keyframes battleScarsGlow {
  0% { opacity: 0.3; }
  100% { opacity: 0.6; }
}

/* HEADER */
.tournament-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 2rem 3rem;
  background: linear-gradient(180deg, rgba(0, 0, 0, 0.9) 0%, rgba(0, 0, 0, 0.6) 100%);
  backdrop-filter: blur(10px);
  border-bottom: 3px solid rgba(255, 215, 0, 0.4);
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
  z-index: 10;
  position: relative;
}

.tournament-info {
  display: flex;
  align-items: center;
  gap: 1.5rem;
}

.tournament-logo {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  border: 4px solid #FFD700;
  box-shadow: 0 0 30px rgba(255, 215, 0, 0.6);
  transition: all 0.3s ease;
}

.tournament-logo:hover {
  transform: scale(1.1) rotate(5deg);
  box-shadow: 0 0 50px rgba(255, 215, 0, 0.9);
}

.tournament-name {
  font-size: 2.5rem;
  font-weight: bold;
  background: linear-gradient(45deg, #FFD700, #FFA500);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  margin: 0;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.5);
}

.tournament-subtitle {
  color: #C0C0C0;
  margin: 0;
  font-style: italic;
  font-size: 1.1rem;
  letter-spacing: 1px;
}

.creator-info {
  display: flex;
  align-items: center;
  gap: 0.8rem;
  background: rgba(255, 255, 255, 0.08);
  padding: 0.8rem 1.5rem;
  border-radius: 30px;
  border: 2px solid rgba(255, 255, 255, 0.15);
  backdrop-filter: blur(5px);
  transition: all 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
  cursor: pointer;
}

.creator-info:hover {
  background: rgba(255, 255, 255, 0.2);
  border-color: rgba(255, 255, 255, 0.6);
  box-shadow: 0 0 20px rgba(255, 255, 255, 0.3), 0 0 30px rgba(255, 255, 255, 0.1);
  transform: scale(1.01);
}

.creator-logo {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  border: 2px solid rgba(255, 255, 255, 0.3);
  transition: border-color 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
}

.creator-info:hover .creator-logo {
  border-color: rgba(255, 255, 255, 0.8);
}

.creator-name {
  color: #E0E0E0;
  font-weight: 600;
  font-size: 1.1rem;
  transition: color 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
}

.creator-info:hover .creator-name {
  color: #F8F8F8;
  text-shadow: 0 0 5px rgba(255, 255, 255, 0.7);
}

/* DEFEATED TEAMS */
.defeated-battlefield {
  position: absolute;
  inset: 0;
  z-index: 2;
}

.fallen-team {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  opacity: 0.3;
  filter: grayscale(100%) brightness(0.2) sepia(0.3) hue-rotate(200deg);
  transition: all 0.5s ease;
  animation: fallenTeamSorrow 6s ease-in-out infinite alternate;
}

@keyframes fallenTeamSorrow {
  0% { 
    opacity: 0.2; 
    transform: translateY(0px);
    filter: grayscale(100%) brightness(0.15) sepia(0.4) hue-rotate(200deg);
  }
  50% { 
    opacity: 0.35; 
    transform: translateY(-3px);
    filter: grayscale(95%) brightness(0.25) sepia(0.3) hue-rotate(210deg);
  }
  100% { 
    opacity: 0.25; 
    transform: translateY(2px);
    filter: grayscale(100%) brightness(0.18) sepia(0.35) hue-rotate(190deg);
  }
}

.fallen-team:hover {
  opacity: 0.5;
  filter: grayscale(80%) brightness(0.4) sepia(0.2);
  transform: scale(1.05) translateY(-5px);
  animation-play-state: paused;
}

.fallen-team:hover::before {
  content: '';
  position: absolute;
  inset: -15px;
  background: radial-gradient(circle, rgba(100, 149, 237, 0.1) 0%, transparent 70%);
  border-radius: 50%;
  z-index: -1;
  animation: sadGlow 2s ease-in-out infinite alternate;
}

@keyframes sadGlow {
  0% { opacity: 0.1; transform: scale(0.8); }
  100% { opacity: 0.3; transform: scale(1.2); }
}

.fallen-logo {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  border: 3px solid rgba(105, 105, 105, 0.4);
  position: relative;
  transition: all 0.4s ease;
}

.fallen-team:hover .fallen-logo {
  border-color: rgba(100, 149, 237, 0.6);
  box-shadow: 0 0 15px rgba(100, 149, 237, 0.3);
}

.fallen-name {
  font-size: 0.9rem;
  color: #4a4a4a;
  text-align: center;
  font-weight: 500;
  text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.9);
  transition: all 0.4s ease;
}

.fallen-team:hover .fallen-name {
  color: #8a8a8a;
  text-shadow: 0 0 8px rgba(100, 149, 237, 0.4);
}

.defeat-shroud {
  position: absolute;
  inset: -5px;
  background: radial-gradient(circle, rgba(0, 0, 0, 0.8) 0%, rgba(25, 25, 112, 0.4) 50%, transparent 100%);
  border-radius: 50%;
  border: 1px solid rgba(139, 69, 19, 0.2);
  animation: shroudPulse 4s ease-in-out infinite;
}

@keyframes shroudPulse {
  0%, 100% { 
    background: radial-gradient(circle, rgba(0, 0, 0, 0.8) 0%, rgba(25, 25, 112, 0.3) 50%, transparent 100%);
    transform: scale(1);
  }
  50% { 
    background: radial-gradient(circle, rgba(0, 0, 0, 0.9) 0%, rgba(25, 25, 112, 0.5) 50%, transparent 100%);
    transform: scale(1.02);
  }
}

/* CHAMPION SECTION */
.champion-throne {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  position: relative;
  z-index: 10;
  padding: 2rem;
  min-height: 70vh;
}

.victory-crown {
  margin-bottom: 2rem;
  position: relative;
  transition: transform 0.4s ease;
}

.victory-crown:hover {
  transform: scale(1.1) translateY(-10px);
  animation: crownFloat 3s ease-in-out infinite;
}

@keyframes crownFloat {
  0%, 100% { transform: scale(1.1) translateY(-10px) rotate(0deg); }
  33% { transform: scale(1.15) translateY(-15px) rotate(2deg); }
  66% { transform: scale(1.12) translateY(-12px) rotate(-2deg); }
}

.crown-imperial {
  width: 120px;
  height: 80px;
  filter: drop-shadow(0 4px 15px rgba(255, 215, 0, 0.8));
  transition: filter 0.4s ease;
}

.victory-crown:hover .crown-imperial {
  filter: drop-shadow(0 8px 25px rgba(255, 215, 0, 1))
            drop-shadow(0 0 30px rgba(255, 165, 0, 0.8))
            drop-shadow(0 0 40px rgba(255, 215, 0, 0.6));
}

.champion-shield {
  position: relative;
  margin-bottom: 2rem;
  transition: transform 0.5s cubic-bezier(0.25, 0.8, 0.25, 1);
}

.champion-shield:hover {
  transform: scale(1.08) translateY(-8px);
  animation: championPulse 2s ease-in-out infinite;
}

@keyframes championPulse {
  0%, 100% { 
    transform: scale(1.08) translateY(-8px);
    filter: brightness(1);
  }
  50% { 
    transform: scale(1.12) translateY(-12px);
    filter: brightness(1.2);
  }
}

.shield-glow {
  position: absolute;
  inset: -40px;
  background: radial-gradient(circle, rgba(255, 215, 0, 0.3) 0%, rgba(255, 165, 0, 0.2) 40%, transparent 70%);
  border-radius: 50%;
  transition: all 0.5s ease;
}

.champion-shield:hover .shield-glow {
  inset: -60px;
  background: radial-gradient(circle, rgba(255, 215, 0, 0.6) 0%, rgba(255, 165, 0, 0.4) 30%, rgba(255, 215, 0, 0.2) 60%, transparent 80%);
  animation: glowIntensify 1.5s ease-in-out infinite alternate;
}

@keyframes glowIntensify {
  0% { 
    background: radial-gradient(circle, rgba(255, 215, 0, 0.6) 0%, rgba(255, 165, 0, 0.4) 30%, rgba(255, 215, 0, 0.2) 60%, transparent 80%);
    transform: scale(1);
  }
  100% { 
    background: radial-gradient(circle, rgba(255, 215, 0, 0.8) 0%, rgba(255, 165, 0, 0.6) 25%, rgba(255, 215, 0, 0.3) 50%, transparent 75%);
    transform: scale(1.1);
  }
}

.champion-emblem {
  width: 200px;
  height: 200px;
  border-radius: 50%;
  border: 6px solid #FFD700;
  box-shadow: 
    0 0 40px rgba(255, 215, 0, 0.8),
    0 0 80px rgba(255, 215, 0, 0.4),
    inset 0 0 30px rgba(255, 215, 0, 0.2);
  position: relative;
  z-index: 2;
  transition: all 0.5s cubic-bezier(0.25, 0.8, 0.25, 1);
}

.champion-shield:hover .champion-emblem {
  border: 8px solid #FFD700;
  box-shadow: 
    0 0 60px rgba(255, 215, 0, 1),
    0 0 120px rgba(255, 215, 0, 0.6),
    0 0 160px rgba(255, 165, 0, 0.4),
    inset 0 0 50px rgba(255, 215, 0, 0.3);
  transform: rotate(5deg);
}

.victory-aura {
  position: absolute;
  inset: -30px;
  background: conic-gradient(from 0deg, rgba(255, 215, 0, 0.4), rgba(255, 165, 0, 0.2), rgba(184, 134, 11, 0.3), rgba(255, 215, 0, 0.4));
  border-radius: 50%;
  animation: slowRotate 20s linear infinite;
  transition: all 0.5s ease;
}

.champion-shield:hover .victory-aura {
  inset: -50px;
  background: conic-gradient(from 0deg, rgba(255, 215, 0, 0.7), rgba(255, 165, 0, 0.5), rgba(184, 134, 11, 0.6), rgba(255, 215, 0, 0.7));
  animation: fastRotate 8s linear infinite, auraExpand 2s ease-in-out infinite alternate;
}

@keyframes slowRotate {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

@keyframes fastRotate {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

@keyframes auraExpand {
  0% { transform: scale(1) rotate(0deg); }
  100% { transform: scale(1.2) rotate(180deg); }
}

.champion-proclamation {
  text-align: center;
  max-width: 600px;
  transition: transform 0.3s ease;
}

.champion-proclamation:hover {
  transform: translateY(-5px);
}

.champion-title {
  font-size: 3.5rem;
  font-weight: bold;
  background: linear-gradient(45deg, #FFD700, #FFA500, #FFD700);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  margin: 0 0 1rem;
  text-shadow: 3px 3px 6px rgba(0, 0, 0, 0.7);
  letter-spacing: 2px;
  transition: all 0.6s cubic-bezier(0.25, 0.8, 0.25, 1);
  cursor: pointer;
  position: relative;
}

.champion-title::before {
  content: '';
  position: absolute;
  inset: -10px;
  background: linear-gradient(45deg, transparent, rgba(255, 215, 0, 0.1), transparent);
  border-radius: 15px;
  opacity: 0;
  transition: opacity 0.4s ease;
  z-index: -1;
}

.champion-title:hover::before {
  opacity: 1;
  animation: titleGlow 1.5s ease-in-out infinite alternate;
}

@keyframes titleGlow {
  0% { 
    background: linear-gradient(45deg, transparent, rgba(255, 215, 0, 0.1), transparent);
    transform: scale(1);
  }
  100% { 
    background: linear-gradient(45deg, rgba(255, 215, 0, 0.1), rgba(255, 215, 0, 0.3), rgba(255, 215, 0, 0.1));
    transform: scale(1.05);
  }
}

.champion-title:hover {
  text-shadow: 0 0 25px rgba(255, 223, 0, 1),
               0 0 40px rgba(255, 190, 0, 0.8),
               0 0 60px rgba(255, 160, 0, 0.6),
               5px 5px 10px rgba(0, 0, 0, 0.9);
  transform: translateZ(5px) scale(1.03);
  letter-spacing: 4px;
  animation: championGlow 2s ease-in-out infinite alternate;
}

@keyframes championGlow {
  0% { 
    filter: brightness(1);
    text-shadow: 0 0 25px rgba(255, 223, 0, 1),
                  0 0 40px rgba(255, 190, 0, 0.8),
                  0 0 60px rgba(255, 160, 0, 0.6),
                  5px 5px 10px rgba(0, 0, 0, 0.9);
  }
  100% { 
    filter: brightness(1.2);
    text-shadow: 0 0 35px rgba(255, 223, 0, 1),
                  0 0 60px rgba(255, 190, 0, 1),
                  0 0 90px rgba(255, 160, 0, 0.8),
                  5px 5px 15px rgba(0, 0, 0, 0.9);
  }
}

.divider-line {
  width: 200px;
  height: 3px;
  background: linear-gradient(90deg, transparent, #FFD700, transparent);
  margin: 1rem auto;
  transition: all 0.4s ease;
}

.champion-proclamation:hover .divider-line {
  width: 300px;
  height: 4px;
  background: linear-gradient(90deg, rgba(255, 215, 0, 0.3), #FFD700, rgba(255, 215, 0, 0.3));
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.6);
}

.victory-declaration {
  font-size: 1.8rem;
  color: #E0E0E0;
  font-weight: 700;
  letter-spacing: 3px;
  text-transform: uppercase;
  margin: 1rem 0;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.7);
  transition: all 0.4s ease;
}

.champion-proclamation:hover .victory-declaration {
  color: #FFD700;
  letter-spacing: 4px;
  text-shadow: 0 0 15px rgba(255, 215, 0, 0.8),
                2px 2px 6px rgba(0, 0, 0, 0.7);
  transform: scale(1.05);
}

.battle-summary {
  font-size: 1.2rem;
  color: #B0B0B0;
  line-height: 1.6;
  font-style: italic;
  margin: 1.5rem 0 0;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.7);
  margin-bottom: 3rem;
  transition: all 0.4s ease;
}

.champion-proclamation:hover .battle-summary {
  color: #D0D0D0;
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.3),
                1px 1px 3px rgba(0, 0, 0, 0.7);
}

/* BUTTONS */
.action-buttons {
  position: relative;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  gap: 1.5rem;
  z-index: 100;
  padding: 2rem 0;
  flex-wrap: wrap;
  justify-content: center;
}

.btn {
  display: flex;
  align-items: center;
  gap: 0.8rem;
  padding: 1rem 2rem;
  border: none;
  border-radius: 30px;
  font-weight: 600;
  font-size: 1.1rem;
  cursor: pointer;
  transition: all 0.3s ease;
  backdrop-filter: blur(10px);
  text-transform: uppercase;
  letter-spacing: 1px;
}

.btn-exit {
  background: rgba(139, 0, 0, 0.8);
  color: white;
  border: 2px solid rgba(139, 0, 0, 0.6);
}

.btn-exit:hover {
  background: rgba(178, 34, 34, 0.9);
  transform: translateY(-3px);
  box-shadow: 0 8px 25px rgba(139, 0, 0, 0.4);
}

.btn-info {
  background: rgba(184, 134, 11, 0.8);
  color: white;
  border: 2px solid rgba(184, 134, 11, 0.6);
}

.btn-info:hover {
  background: rgba(255, 215, 0, 0.9);
  color: #1a1a1a;
  transform: translateY(-3px);
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.4);
}

.btn-secondary {
  background: rgba(47, 79, 79, 0.8);
  color: white;
  border: 2px solid rgba(47, 79, 79, 0.6);
}

.btn-secondary:hover {
  background: rgba(70, 130, 180, 0.9);
  transform: translateY(-3px);
  box-shadow: 0 8px 25px rgba(47, 79, 79, 0.4);
}

.icon {
  width: 24px;
  height: 24px;
}

/* MODALS */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.85);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  backdrop-filter: blur(8px);
  overflow-y: auto;
  padding: 2rem;
}

.modal-content {
  background: linear-gradient(135deg, #2d2d2d, #1a1a1a);
  border: 3px solid rgba(255, 215, 0, 0.4);
  border-radius: 20px;
  padding: 2.5rem;
  max-width: 700px;
  width: 90%;
  max-height: 85vh;
  overflow-y: auto;
  position: relative;
  box-shadow: 0 25px 80px rgba(0, 0, 0, 0.6);
}

.modal-close {
  position: absolute;
  top: 1.5rem;
  right: 1.5rem;
  background: none;
  border: none;
  font-size: 2.5rem;
  line-height: 1;
  color: #FFD700;
  cursor: pointer;
  transition: transform 0.2s ease;
}

.modal-close:hover {
  transform: scale(1.2) rotate(90deg);
}

.modal-title {
  font-size: 2.2rem;
  color: #FFD700;
  text-align: center;
  margin-bottom: 2rem;
  font-weight: bold;
}

.modal-buttons {
  display: flex;
  justify-content: center;
  gap: 1.5rem;
  margin-bottom: 2rem;
  flex-wrap: wrap;
}

.tournament-data {
  display: grid;
  gap: 1.2rem;
}

.data-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
  padding: 1rem;
  background: rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.12);
}

.data-row.full-width {
  grid-template-columns: 1fr;
}

.data-label {
  font-weight: bold;
  color: #E0E0E0;
  font-size: 1.1rem;
}

.data-value {
  color: #C0C0C0;
  font-size: 1.1rem;
}

.data-link {
  color: #FFD700;
  text-decoration: none;
  transition: color 0.3s ease;
  font-size: 1.1rem;
}

.data-link:hover {
  color: #FFA500;
}

.participants-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.participant-card {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  padding: 1rem;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 10px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  transition: all 0.3s ease;
  cursor: pointer;
}

.participant-card:hover {
  background: rgba(255, 215, 0, 0.1);
  border-color: rgba(255, 215, 0, 0.3);
  transform: translateX(5px);
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.2);
}

.participant-logo {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  border: 3px solid transparent;
  transition: border-color 0.3s ease;
}

.participant-card:hover .participant-logo {
  border-color: #FFD700;
}

.participant-info {
  display: flex;
  flex-direction: column;
  flex: 1;
}

.participant-name {
  font-size: 1.2rem;
  font-weight: bold;
  color: #F0F0F0;
  transition: color 0.3s ease;
}

.participant-card:hover .participant-name {
  color: #FFD700;
}

.participant-status {
  font-size: 0.9rem;
  font-style: italic;
  font-weight: 500;
  padding: 0.3rem 0.8rem;
  border-radius: 15px;
  text-transform: uppercase;
  letter-spacing: 1px;
  margin-top: 0.5rem;
  width: fit-content;
}

.status-ganador {
  background-color: #ffd700;
  color: #1a1a1a;
}

.status-aceptado {
  background-color: #4CAF50;
  color: white;
}

.status-eliminado {
  background-color: #B00020;
  color: white;
}

.no-participants {
  text-align: center;
  color: #8a8a8a;
  font-style: italic;
  margin-top: 2rem;
}

.modal-enter-active, .modal-leave-active {
  transition: all 0.4s ease;
}

.modal-enter-from, .modal-leave-to {
  opacity: 0;
  transform: scale(0.8);
}

/* ===== RESPONSIVE DESIGN ===== */

/* Tablets */
@media (max-width: 1024px) {
  .tournament-header {
    padding: 1.5rem 2rem;
  }
  
  .tournament-name {
    font-size: 2rem;
  }
  
  .tournament-logo, .fallen-logo {
    width: 60px;
    height: 60px;
  }
  
  .champion-emblem {
    width: 150px;
    height: 150px;
  }
  
  .champion-title {
    font-size: 2.8rem;
  }
  
  .victory-declaration {
    font-size: 1.4rem;
  }
  
  .battle-summary {
    font-size: 1rem;
  }
  
  .btn {
    padding: 0.8rem 1.5rem;
    font-size: 1rem;
  }
}

/* Mobile Large (768px and down) */
@media (max-width: 768px) {
  .tournament-header {
    flex-direction: column;
    gap: 1.5rem;
    padding: 1.5rem;
    text-align: center;
  }
  
  .tournament-info {
    flex-direction: column;
    gap: 1rem;
  }
  
  .tournament-logo {
    width: 60px;
    height: 60px;
    border: 3px solid #FFD700;
  }
  
  .tournament-name {
    font-size: 1.8rem;
    line-height: 1.2;
  }
  
  .tournament-subtitle {
    font-size: 1rem;
  }
  
  .creator-info {
    padding: 0.6rem 1.2rem;
    gap: 0.6rem;
  }
  
  .creator-logo {
    width: 40px;
    height: 40px;
  }
  
  .creator-name {
    font-size: 1rem;
  }
  
  /* Champion section mobile */
  .champion-throne {
    padding: 1rem;
    min-height: 60vh;
  }
  
  .victory-crown {
    margin-bottom: 1.5rem;
  }
  
  .crown-imperial {
    width: 80px;
    height: 60px;
  }
  
  .champion-emblem {
    width: 120px;
    height: 120px;
    border: 4px solid #FFD700;
  }
  
  .shield-glow {
    inset: -25px;
  }
  
  .champion-shield:hover .shield-glow {
    inset: -35px;
  }
  
  .victory-aura {
    inset: -20px;
  }
  
  .champion-shield:hover .victory-aura {
    inset: -30px;
  }
  
  .champion-proclamation {
    max-width: 90%;
  }
  
  .champion-title {
    font-size: 2.2rem;
    letter-spacing: 1px;
    margin-bottom: 0.8rem;
  }
  
  .champion-title:hover {
    letter-spacing: 2px;
  }
  
  .divider-line {
    width: 150px;
    height: 2px;
  }
  
  .champion-proclamation:hover .divider-line {
    width: 200px;
    height: 3px;
  }
  
  .victory-declaration {
    font-size: 1.2rem;
    letter-spacing: 2px;
  }
  
  .champion-proclamation:hover .victory-declaration {
    letter-spacing: 3px;
  }
  
  .battle-summary {
    font-size: 0.95rem;
    margin-bottom: 2rem;
    line-height: 1.5;
  }
  
  /* Defeated teams mobile */
  .fallen-logo {
    width: 50px;
    height: 50px;
    border: 2px solid rgba(105, 105, 105, 0.4);
  }
  
  .fallen-name {
    font-size: 0.75rem;
  }
  
  /* Buttons mobile */
  .action-buttons {
    padding: 1.5rem 1rem;
    gap: 1rem;
  }
  
  .btn {
    padding: 0.7rem 1.2rem;
    font-size: 0.9rem;
    gap: 0.5rem;
  }
  
  .icon {
    width: 20px;
    height: 20px;
  }
  
  /* Modal mobile */
  .modal-overlay {
    padding: 1rem;
  }
  
  .modal-content {
    padding: 2rem 1.5rem;
    max-width: 95%;
    max-height: 90vh;
  }
  
  .modal-close {
    top: 1rem;
    right: 1rem;
    font-size: 2rem;
  }
  
  .modal-title {
    font-size: 1.8rem;
    margin-bottom: 1.5rem;
  }
  
  .modal-buttons {
    flex-direction: column;
    gap: 1rem;
  }
  
  .data-row {
    grid-template-columns: 1fr;
    gap: 0.5rem;
    padding: 0.8rem;
  }
  
  .data-label {
    font-size: 1rem;
    margin-bottom: 0.3rem;
  }
  
  .data-value, .data-link {
    font-size: 0.9rem;
  }
  
  .participant-card {
    gap: 1rem;
    padding: 0.8rem;
  }
  
  .participant-logo {
    width: 45px;
    height: 45px;
    border: 2px solid transparent;
  }
  
  .participant-name {
    font-size: 1rem;
  }
  
  .participant-status {
    font-size: 0.8rem;
    padding: 0.2rem 0.6rem;
  }
}

/* Mobile Small (480px and down) */
@media (max-width: 480px) {
  .tournament-header {
    padding: 1rem;
  }
  
  .tournament-name {
    font-size: 1.5rem;
  }
  
  .tournament-subtitle {
    font-size: 0.9rem;
  }
  
  .tournament-logo {
    width: 50px;
    height: 50px;
  }
  
  .creator-logo {
    width: 35px;
    height: 35px;
  }
  
  .creator-name {
    font-size: 0.9rem;
  }
  
  /* Champion section small mobile */
  .champion-throne {
    min-height: 50vh;
  }
  
  .crown-imperial {
    width: 60px;
    height: 45px;
  }
  
  .champion-emblem {
    width: 100px;
    height: 100px;
    border: 3px solid #FFD700;
  }
  
  .champion-title {
    font-size: 1.8rem;
    line-height: 1.1;
  }
  
  .victory-declaration {
    font-size: 1rem;
    letter-spacing: 1px;
  }
  
  .battle-summary {
    font-size: 0.85rem;
  }
  
  /* Defeated teams small mobile */
  .fallen-logo {
    width: 40px;
    height: 40px;
  }
  
  .fallen-name {
    font-size: 0.7rem;
  }
  
  /* Buttons small mobile */
  .action-buttons {
    flex-direction: column;
    align-items: center;
    gap: 0.8rem;
    padding: 1rem;
  }
  
  .btn {
    padding: 0.6rem 1rem;
    font-size: 0.8rem;
    min-width: 200px;
    justify-content: center;
  }
  
  .icon {
    width: 18px;
    height: 18px;
  }
  
  /* Modal small mobile */
  .modal-content {
    padding: 1.5rem 1rem;
  }
  
  .modal-title {
    font-size: 1.5rem;
  }
  
  .data-row {
    padding: 0.6rem;
  }
  
  .data-label {
    font-size: 0.9rem;
  }
  
  .data-value, .data-link {
    font-size: 0.85rem;
  }
  
  .participant-card {
    padding: 0.6rem;
    gap: 0.8rem;
  }
  
  .participant-logo {
    width: 40px;
    height: 40px;
  }
  
  .participant-name {
    font-size: 0.9rem;
  }
  
  .participant-status {
    font-size: 0.7rem;
    padding: 0.2rem 0.5rem;
  }
}

/* Mobile Extra Small (360px and down) */
@media (max-width: 360px) {
  .tournament-name {
    font-size: 1.3rem;
  }
  
  .tournament-logo {
    width: 45px;
    height: 45px;
  }
  
  .champion-emblem {
    width: 80px;
    height: 80px;
  }
  
  .champion-title {
    font-size: 1.5rem;
  }
  
  .victory-declaration {
    font-size: 0.9rem;
  }
  
  .battle-summary {
    font-size: 0.8rem;
  }
  
  .btn {
    min-width: 180px;
    font-size: 0.75rem;
    padding: 0.5rem 0.8rem;
  }
  
  .fallen-logo {
    width: 35px;
    height: 35px;
  }
  
  .participant-logo {
    width: 35px;
    height: 35px;
  }
}

/* Landscape orientation adjustments */
@media (max-height: 600px) and (orientation: landscape) {
  .champion-throne {
    min-height: 50vh;
    padding: 1rem;
  }
  
  .victory-crown {
    margin-bottom: 1rem;
  }
  
  .champion-shield {
    margin-bottom: 1rem;
  }
  
  .champion-emblem {
    width: 80px;
    height: 80px;
  }
  
  .champion-title {
    font-size: 1.8rem;
  }
  
  .victory-declaration {
    font-size: 1rem;
  }
  
  .battle-summary {
    font-size: 0.85rem;
    margin-bottom: 1rem;
  }
  
  .action-buttons {
    padding: 1rem 0;
  }
}

/* High DPI displays */
@media (-webkit-min-device-pixel-ratio: 2), (min-resolution: 192dpi) {
  .champion-emblem, .tournament-logo, .creator-logo, .participant-logo, .fallen-logo {
    image-rendering: -webkit-optimize-contrast;
    image-rendering: crisp-edges;
  }
}
</style>