<template>
  <div class="waiting-room">
    <!-- Header con botón volver -->
    <header class="header">
      <button class="back-button" @click="goBack">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M19 12H5M12 19l-7-7 7-7"/>
        </svg>
        Volver
      </button>
    </header>

    <!-- Logo y estado del torneo -->
    <section class="tournament-header">
      <div class="tournament-logo">
        <div class="logo-placeholder">⚽</div>
      </div>
      <h1 class="tournament-name">{{ tournament.name }}</h1>
      <div class="status-badge">
        <div class="pulse-dot"></div>
        <span class="status-text">Preparando</span>
      </div>
      <p class="waiting-text">Esperando que el creador inicie el partido</p>
    </section>

    <!-- Información del organizador -->
    <section class="organizer-section">
      <h2 class="section-title">Organizador</h2>
      <div class="organizer-card">
        <img :src="organizer.photo" :alt="organizer.name" class="organizer-photo">
        <div class="organizer-info">
          <h3 class="organizer-name">{{ organizer.name }}</h3>
          <p class="organizer-document">Doc: {{ organizer.document }}</p>
        </div>
        <button class="profile-button" @click="viewProfile(organizer.id)">Ver Perfil</button>
      </div>
    </section>

    <!-- Equipos confirmados -->
    <section class="teams-section">
      <h2 class="section-title">Equipos Confirmados</h2>
      <div class="teams-container">
        <div 
          v-for="(team, index) in displayedConfirmedTeams" 
          :key="team.id"
          :class="['team-card', { 'user-team': team.isUserTeam }]"
          @click="viewTeam(team.id)"
        >
          <img :src="team.logo" :alt="team.name" class="team-logo">
          <div class="team-info">
            <h4 class="team-name">{{ team.name }}</h4>
            <span v-if="team.isUserTeam" class="user-team-label">Tu Equipo</span>
          </div>
        </div>
        
        <button 
          v-if="confirmedTeams.length > 5" 
          class="toggle-button"
          @click="toggleConfirmedTeams"
        >
          {{ showAllConfirmed ? 'Ver Menos' : 'Ver Más' }}
        </button>
      </div>
    </section>

    <!-- Equipos rechazados -->
    <section class="teams-section">
      <div class="collapsible-header" @click="toggleRejectedTeams">
        <h2 class="section-title">Equipos Rechazados</h2>
        <svg 
          :class="['chevron', { 'rotated': showRejectedTeams }]" 
          width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
        >
          <path d="M6 9l6 6 6-6"/>
        </svg>
      </div>
      
      <div v-if="showRejectedTeams" class="teams-container rejected-teams">
        <div 
          v-for="team in rejectedTeams" 
          :key="team.id"
          class="team-card rejected"
          @click="viewTeam(team.id)"
        >
          <img :src="team.logo" :alt="team.name" class="team-logo">
          <div class="team-info">
            <h4 class="team-name">{{ team.name }}</h4>
            <span class="rejected-label">Rechazado</span>
          </div>
        </div>
      </div>
    </section>

    <!-- Detalles del torneo -->
    <section class="tournament-details">
      <h2 class="section-title">Detalles</h2>
      
      <div class="details-section">
        <h3 class="subsection-title">Generales</h3>
        <div class="detail-grid">
          <div class="detail-item">
            <span class="detail-label">ID del Torneo:</span>
            <span class="detail-value">{{ tournament.id }}</span>
          </div>
          <div class="detail-item">
            <span class="detail-label">Tipo de Torneo:</span>
            <span class="detail-value">{{ tournament.type }}</span>
          </div>
          <div class="detail-item">
            <span class="detail-label">Modalidad:</span>
            <span class="detail-value">{{ tournament.modality }}</span>
          </div>
          <div class="detail-item">
            <span class="detail-label">Fecha de Inicio:</span>
            <span class="detail-value">{{ tournament.startDate }}</span>
          </div>
          <div class="detail-item">
            <span class="detail-label">Categorías:</span>
            <span class="detail-value">{{ tournament.categories }}</span>
          </div>
          <div class="detail-item">
            <span class="detail-label">Participantes:</span>
            <span class="detail-value">{{ tournament.participants }}</span>
          </div>
        </div>
      </div>

      <div class="details-section">
        <h3 class="subsection-title">Ubicación</h3>
        <div class="detail-grid">
          <div class="detail-item">
            <span class="detail-label">Dirección:</span>
            <span class="detail-value">{{ tournament.location.address }}</span>
          </div>
          <div class="detail-item">
            <span class="detail-label">Cómo llegar:</span>
            <span class="detail-value">{{ tournament.location.directions }}</span>
          </div>
        </div>
        <button class="maps-button" @click="openGoogleMaps">Ver en Google Maps</button>
      </div>

      <div class="details-section">
        <h3 class="subsection-title">Reglas y Premios</h3>
        <div class="detail-grid">
          <div class="detail-item">
            <span class="detail-label">Costo de Inscripción:</span>
            <span class="detail-value">${{ tournament.registrationCost.toLocaleString() }}</span>
          </div>
          <div class="detail-item">
            <span class="detail-label">Premiación:</span>
            <span class="detail-value">${{ tournament.prize.toLocaleString() }}</span>
          </div>
        </div>
        <div class="rules-section">
          <span class="detail-label">Reglas:</span>
          <p class="rules-text">{{ tournament.rules }}</p>
        </div>
      </div>
    </section>

    <!-- Botón cancelar participación (fijo) -->
    <button class="cancel-button" @click="cancelParticipation">
      Cancelar Participación
    </button>
  </div>
</template>

<script>
import { ref, computed } from 'vue'

export default {
  name: 'WaitingRoom',
  setup() {
    const showAllConfirmed = ref(false)
    const showRejectedTeams = ref(false)

    // Datos del torneo
    const tournament = ref({
      name: 'Copa Dorada 2025',
      id: 13,
      type: 'Personalizado',
      modality: 'Fútbol 7',
      startDate: '2025-06-18',
      categories: 'Niños',
      participants: 0,
      location: {
        address: '4.725439, -74.284012',
        directions: 'saopisamsan'
      },
      registrationCost: 50000,
      prize: 50000,
      rules: 'vsgdbhjk'
    })

    // Datos del organizador
    const organizer = ref({
      id: 1,
      name: 'Carlos Rodríguez',
      document: '12345678',
      photo: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=150&h=150&fit=crop&crop=face'
    })

    // Equipos confirmados
    const confirmedTeams = ref([
      { id: 1, name: 'Leones FC', logo: 'https://images.unsplash.com/photo-1579952363873-27d3bfad9c0d?w=80&h=80&fit=crop', isUserTeam: true },
      { id: 2, name: 'Águilas United', logo: 'https://images.unsplash.com/photo-1579952363873-27d3bfad9c0d?w=80&h=80&fit=crop', isUserTeam: false },
      { id: 3, name: 'Tigres Dorados', logo: 'https://images.unsplash.com/photo-1579952363873-27d3bfad9c0d?w=80&h=80&fit=crop', isUserTeam: false },
      { id: 4, name: 'Cóndores FC', logo: 'https://images.unsplash.com/photo-1579952363873-27d3bfad9c0d?w=80&h=80&fit=crop', isUserTeam: false },
      { id: 5, name: 'Pumas Elite', logo: 'https://images.unsplash.com/photo-1579952363873-27d3bfad9c0d?w=80&h=80&fit=crop', isUserTeam: false },
      { id: 6, name: 'Halcones FC', logo: 'https://images.unsplash.com/photo-1579952363873-27d3bfad9c0d?w=80&h=80&fit=crop', isUserTeam: false },
      { id: 7, name: 'Lobos United', logo: 'https://images.unsplash.com/photo-1579952363873-27d3bfad9c0d?w=80&h=80&fit=crop', isUserTeam: false }
    ])

    // Equipos rechazados
    const rejectedTeams = ref([
      { id: 8, name: 'Serpientes FC', logo: 'https://images.unsplash.com/photo-1579952363873-27d3bfad9c0d?w=80&h=80&fit=crop' },
      { id: 9, name: 'Escorpiones United', logo: 'https://images.unsplash.com/photo-1579952363873-27d3bfad9c0d?w=80&h=80&fit=crop' }
    ])

    // Computed para mostrar equipos confirmados
    const displayedConfirmedTeams = computed(() => {
      if (showAllConfirmed.value || confirmedTeams.value.length <= 5) {
        return confirmedTeams.value
      }
      return confirmedTeams.value.slice(0, 5)
    })

    // Métodos
    const goBack = () => {
      console.log('Volver atrás')
    }

    const viewProfile = (id) => {
      console.log('Ver perfil:', id)
    }

    const viewTeam = (id) => {
      console.log('Ver equipo:', id)
    }

    const toggleConfirmedTeams = () => {
      showAllConfirmed.value = !showAllConfirmed.value
    }

    const toggleRejectedTeams = () => {
      showRejectedTeams.value = !showRejectedTeams.value
    }

    const openGoogleMaps = () => {
      const coords = tournament.value.location.address
      window.open(`https://www.google.com/maps?q=${coords}`, '_blank')
    }

    const cancelParticipation = () => {
      console.log('Cancelar participación')
    }

    return {
      tournament,
      organizer,
      confirmedTeams,
      rejectedTeams,
      displayedConfirmedTeams,
      showAllConfirmed,
      showRejectedTeams,
      goBack,
      viewProfile,
      viewTeam,
      toggleConfirmedTeams,
      toggleRejectedTeams,
      openGoogleMaps,
      cancelParticipation
    }
  }
}
</script>

<style scoped>
* {
  box-sizing: border-box;
}

.waiting-room {
  min-height: 100vh;
  background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%);
  color: #ffffff;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  padding-bottom: 100px;
}

/* Header */
.header {
  padding: 20px;
  border-bottom: 1px solid #444;
}

.back-button {
  display: flex;
  align-items: center;
  gap: 8px;
  background: transparent;
  border: 2px solid #FFD700;
  color: #FFD700;
  padding: 10px 20px;
  border-radius: 25px;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.3s ease;
}

.back-button:hover {
  background: #FFD700;
  color: #000;
  transform: translateY(-2px);
}

/* Tournament Header */
.tournament-header {
  text-align: center;
  padding: 40px 20px;
  background: linear-gradient(45deg, rgba(255, 215, 0, 0.1), rgba(255, 255, 255, 0.05));
  margin: 20px;
  border-radius: 20px;
  backdrop-filter: blur(10px);
}

.tournament-logo {
  margin-bottom: 20px;
}

.logo-placeholder {
  width: 80px;
  height: 80px;
  background: linear-gradient(45deg, #FFD700, #FFA500);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 40px;
  margin: 0 auto;
  box-shadow: 0 10px 30px rgba(255, 215, 0, 0.3);
}

.tournament-name {
  font-size: 2.5rem;
  font-weight: bold;
  margin: 20px 0 10px 0;
  background: linear-gradient(45deg, #FFD700, #FFF);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.status-badge {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  margin: 20px 0;
}

.pulse-dot {
  width: 12px;
  height: 12px;
  background: #FFD700;
  border-radius: 50%;
  animation: pulse 2s infinite;
}

@keyframes pulse {
  0% { transform: scale(1); opacity: 1; }
  50% { transform: scale(1.2); opacity: 0.7; }
  100% { transform: scale(1); opacity: 1; }
}

.status-text {
  font-size: 1.5rem;
  font-weight: bold;
  color: #FFD700;
}

.waiting-text {
  color: #ccc;
  font-size: 1rem;
  margin-top: 10px;
}

/* Sections */
.section-title {
  font-size: 1.8rem;
  font-weight: bold;
  color: #FFD700;
  margin-bottom: 20px;
  padding: 0 20px;
}

/* Organizer */
.organizer-section {
  margin: 30px 0;
}

.organizer-card {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border-radius: 15px;
  padding: 20px;
  margin: 0 20px;
  display: flex;
  align-items: center;
  gap: 15px;
  border: 1px solid rgba(255, 215, 0, 0.3);
}

.organizer-photo {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #FFD700;
}

.organizer-info {
  flex: 1;
}

.organizer-name {
  font-size: 1.3rem;
  font-weight: bold;
  margin-bottom: 5px;
}

.organizer-document {
  color: #ccc;
  font-size: 0.9rem;
}

.profile-button {
  background: linear-gradient(45deg, #FFD700, #FFA500);
  color: #000;
  border: none;
  padding: 10px 20px;
  border-radius: 25px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
}

.profile-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(255, 215, 0, 0.4);
}

/* Teams */
.teams-section {
  margin: 30px 0;
}

.teams-container {
  padding: 0 20px;
}

.team-card {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border-radius: 15px;
  padding: 15px;
  margin-bottom: 15px;
  display: flex;
  align-items: center;
  gap: 15px;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.team-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.3);
}

.team-card.user-team {
  background: linear-gradient(45deg, rgba(255, 215, 0, 0.2), rgba(255, 215, 0, 0.1));
  border: 2px solid #FFD700;
}

.team-card.rejected {
  background: rgba(255, 0, 0, 0.1);
  border: 1px solid rgba(255, 0, 0, 0.3);
}

.team-logo {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  object-fit: cover;
}

.team-info {
  flex: 1;
}

.team-name {
  font-size: 1.1rem;
  font-weight: bold;
  margin-bottom: 5px;
}

.user-team-label {
  background: #FFD700;
  color: #000;
  padding: 2px 8px;
  border-radius: 10px;
  font-size: 0.8rem;
  font-weight: bold;
}

.rejected-label {
  color: #ff6b6b;
  font-size: 0.8rem;
}

.toggle-button {
  background: transparent;
  border: 2px solid #FFD700;
  color: #FFD700;
  padding: 10px 20px;
  border-radius: 25px;
  cursor: pointer;
  width: 100%;
  margin-top: 10px;
  font-weight: bold;
  transition: all 0.3s ease;
}

.toggle-button:hover {
  background: #FFD700;
  color: #000;
}

/* Collapsible */
.collapsible-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  cursor: pointer;
  padding: 0 20px;
}

.chevron {
  transition: transform 0.3s ease;
  color: #FFD700;
}

.chevron.rotated {
  transform: rotate(180deg);
}

/* Tournament Details */
.tournament-details {
  margin: 30px 0;
  padding: 0 20px;
}

.details-section {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border-radius: 15px;
  padding: 20px;
  margin-bottom: 20px;
  border: 1px solid rgba(255, 215, 0, 0.3);
}

.subsection-title {
  font-size: 1.3rem;
  font-weight: bold;
  color: #FFD700;
  margin-bottom: 15px;
}

.detail-grid {
  display: grid;
  gap: 12px;
}

.detail-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.detail-label {
  font-weight: bold;
  color: #ccc;
}

.detail-value {
  color: #fff;
  text-align: right;
}

.maps-button {
  background: linear-gradient(45deg, #4285F4, #34A853);
  color: white;
  border: none;
  padding: 12px 24px;
  border-radius: 25px;
  font-weight: bold;
  cursor: pointer;
  margin-top: 15px;
  transition: all 0.3s ease;
}

.maps-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(66, 133, 244, 0.4);
}

.rules-section {
  margin-top: 15px;
}

.rules-text {
  background: rgba(0, 0, 0, 0.3);
  padding: 15px;
  border-radius: 10px;
  margin-top: 10px;
  color: #ccc;
  line-height: 1.5;
}

/* Cancel Button */
.cancel-button {
  position: fixed;
  bottom: 20px;
  left: 20px;
  right: 20px;
  background: linear-gradient(45deg, #ff4757, #ff3742);
  color: white;
  border: none;
  padding: 15px;
  border-radius: 25px;
  font-size: 1.1rem;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 5px 20px rgba(255, 71, 87, 0.4);
}

.cancel-button:hover {
  transform: translateY(-3px);
  box-shadow: 0 10px 30px rgba(255, 71, 87, 0.6);
}

/* Responsive */
@media (max-width: 768px) {
  .tournament-name {
    font-size: 2rem;
  }
  
  .organizer-card {
    flex-direction: column;
    text-align: center;
  }
  
  .detail-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 5px;
  }
  
  .detail-value {
    text-align: left;
  }
}
</style>