<template>
  <div class="scheduled-view">
    <header class="section-header">
      <h2 class="title">Partidos Agendados</h2>
      <div class="matches-count">{{ filteredMatches.length }} partidos</div>
    </header>

    <div class="search-container">
      <input
        v-model="searchQuery"
        type="text"
        placeholder="Buscar por equipo, fecha o ID..."
        class="search-input"
      />
    </div>

    <div v-if="filteredMatches.length === 0" class="empty-state">
      <div class="empty-icon">📅</div>
      <p class="empty-message">No se encontraron partidos</p>
    </div>

    <div v-else class="matches-list">
      <div v-for="match in filteredMatches" :key="match.id" class="match-card">
        <div class="card-content">
          <div class="match-teams-wrapper">
            <div class="match-team team1">
              <img :src="getLogoEquipoUrl(match.team1?.logo)" alt="Team 1 Logo" class="team-logo-img" />
              <span class="team-name">{{ match.team1?.name }}</span>
            </div>
            
            <div class="vs-section">VS</div>
            
            <div class="match-team team2">
              <img :src="getLogoEquipoUrl(match.team2?.logo)" alt="Team 2 Logo" class="team-logo-img" />
              <span class="team-name">{{ match.team2?.name }}</span>
            </div>
          </div>
          <div class="match-details">
            <div class="datetime-info">
              <span class="date">{{ formatDate(match.date) }}</span>
              <span class="time">{{ formatTime(match.time) }}</span>
            </div>
          </div>
        </div>

        <div class="match-actions">
          <button @click="$emit('cancel-match', match.id)" class="action-btn cancel-btn">
            Cancelar
          </button>
          <button @click="$emit('play-match', match.id)" class="action-btn play-btn">
            Jugar
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { defineProps, defineEmits, ref, computed } from 'vue';

const props = defineProps({
  scheduledMatches: {
    type: Array,
    required: true
  }
});

defineEmits(['play-match', 'cancel-match']);

const searchQuery = ref('');

const filteredMatches = computed(() => {
  if (!searchQuery.value) {
    return props.scheduledMatches;
  }
  const query = searchQuery.value.toLowerCase();
  return props.scheduledMatches.filter(match => {
    const team1Name = match.team1?.name.toLowerCase() || '';
    const team2Name = match.team2?.name.toLowerCase() || '';
    const matchDate = match.date || '';
    const matchTime = match.time || '';
    const matchId = match.id?.toString() || '';

    return team1Name.includes(query) ||
           team2Name.includes(query) ||
           matchDate.includes(query) ||
           matchTime.includes(query) ||
           matchId.includes(query);
  });
});

const getLogoEquipoUrl = (logoEquipo) => {
  if (!logoEquipo || logoEquipo.startsWith('http')) {
    return logoEquipo || '';
  }
  return `http://localhost:8000/${logoEquipo}`;
};

const formatDate = (dateString) => {
  if (!dateString) return '';
  const [year, month, day] = dateString.split('-');
  return `${day}/${month}/${year}`;
};

const formatTime = (time) => {
  if (!time) return '';
  const [hours, minutes] = time.split(':');
  let hour = parseInt(hours);
  const ampm = hour >= 12 ? 'PM' : 'AM';
  hour = hour % 12;
  hour = hour ? hour : 12;
  return `${hour}:${minutes} ${ampm}`;
};
</script>

<style scoped>
body {
  background-color: #1A1A1A;
  font-family: 'Arial', sans-serif;
  color: #FFFFFF;
  margin: 0; /* Asegura que no haya márgenes por defecto del body */
  overflow-x: hidden; /* Evita el scroll horizontal */
}

.scheduled-view {
  padding: 2.5rem;
  background-color: #1A1A1A;
  border-radius: 1rem;
  box-sizing: border-box; /* Asegura que el padding no cause desbordamiento */
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
  padding-bottom: 1rem;
  border-bottom: 2px solid #333333;
}

.title {
  color: #FFD700;
  margin: 0;
  font-weight: 700;
  font-size: clamp(1rem, 5vw, 2rem);
}

.matches-count {
  background: #2A2A2A;
  padding: 0.5rem 1.2rem;
  border-radius: 20px;
  font-size: clamp(0.8rem, 2vw, 0.9rem);
  color: #FFD700;
  font-weight: bold;
  border: 1px solid #FFD700;
  box-shadow: 0 0 8px rgba(255, 215, 0, 0.4);
}

.empty-state {
  text-align: center;
  padding: 4rem 2rem;
  color: #555555;
  font-size: clamp(0.9rem, 3vw, 1.1rem);
}

.empty-icon {
  font-size: clamp(3rem, 10vw, 5rem);
  margin-bottom: 1.5rem;
  color: #FFD700;
}

.empty-message {
  font-weight: 500;
}

.search-container {
  margin-bottom: 2rem;
  position: relative;
}

.search-input {
  width: 100%;
  padding: 1rem 1.5rem;
  font-size: clamp(0.9rem, 2vw, 1rem);
  border: 2px solid #333333;
  border-radius: 1rem;
  background-color: #222222;
  color: #FFFFFF;
  transition: all 0.3s ease;
  box-sizing: border-box;
}

.search-input:focus {
  outline: none;
  border-color: #FFD700;
  box-shadow: 0 0 10px rgba(255, 215, 0, 0.6);
}

.search-input::placeholder {
  color: #888888;
}

.matches-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1.5rem;
}

.match-card {
  background: linear-gradient(145deg, #2A2A2A 0%, #1A1A1A 100%);
  border: 1px solid #333333;
  border-radius: 1.5rem;
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  box-shadow: 0 8px 16px rgba(0, 0, 0, 0.4);
  transition: transform 0.3s ease, box-shadow 0.3s ease, border 0.3s ease;
}

.match-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 12px 24px rgba(0, 0, 0, 0.6);
  border: 1px solid #FFD700;
}

.card-content {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
  margin-bottom: 1.5rem;
}

/* Contenedor principal de los equipos para el nuevo layout */
.match-teams-wrapper {
  display: flex;
  align-items: center;
  justify-content: space-around;
  text-align: center;
  position: relative; /* Para el posicionamiento del VS en desktop */
  width: 100%;
}

.match-team {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  flex-grow: 1;
}

.team-logo-img {
  width: clamp(50px, 12vw, 70px);
  height: clamp(50px, 12vw, 70px);
  object-fit: cover;
  border-radius: 50%;
  border: 3px solid #FFD700;
  box-shadow: 0 0 10px rgba(255, 215, 0, 0.4);
  transition: transform 0.3s ease;
}

.match-card:hover .team-logo-img {
  transform: scale(1.05);
}

.team-name {
  font-weight: bold;
  color: #FFFFFF;
  font-size: clamp(0.9rem, 3vw, 1.2rem);
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.3);
}

.vs-section {
  font-weight: 900;
  color: #FFD700;
  padding: 0.5rem 1rem;
  font-size: clamp(1.2rem, 4vw, 1.5rem);
  background: #2A2A2A;
  border-radius: 50%;
  border: 2px solid #FFD700;
  position: absolute; /* Vuelve a ser absoluto para desktop */
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  box-shadow: 0 0 10px rgba(255, 215, 0, 0.3);
  z-index: 1; /* Asegura que el VS esté por encima */
}

.match-details {
  background: #222222;
  border-radius: 1rem;
  padding: 1rem;
  text-align: center;
  border: 1px dashed #555555;
}

.datetime-info {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 1rem;
  font-size: clamp(0.9rem, 2.5vw, 1rem); /* Ajuste de tamaño */
  color: #555555;
}

.date, .time {
  font-weight: 600;
  color: #FFFFFF;
}

.match-actions {
  display: flex;
  gap: 1rem;
  width: 100%;
}

.action-btn {
  flex-grow: 1;
  padding: 0.75rem;
  border: none;
  border-radius: 0.75rem;
  cursor: pointer;
  font-weight: 600;
  font-size: clamp(0.8rem, 2.5vw, 1rem);
  transition: all 0.2s ease;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
}

.action-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 12px rgba(0, 0, 0, 0.3);
}

.cancel-btn {
  background: #ff4444; 
  color: white;
  transform: scale(1);
}

.cancel-btn:hover {
  background: #cc3333;
  transform: scale(1.03);
  box-shadow: 0 0 15px rgba(255, 68, 68, 0.5);
}

.play-btn {
  background: linear-gradient(145deg, #FFD700 0%, #B8860B 100%);
  color: #1A1A1A;
  transform: scale(1);
}

.play-btn:hover {
  background: linear-gradient(145deg, #FFEA00 0%, #CCAA00 100%);
  transform: scale(1.03);
  box-shadow: 0 0 15px rgba(255, 215, 0, 0.6);
}

/* --- Media Queries Optimizado --- */

@media (max-width: 768px) {
  .scheduled-view {
    padding: 1.5rem;
  }

  .matches-list {
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 1rem;
  }

  .match-card {
    padding: 1.2rem;
  }
}

@media (max-width: 600px) {
  body {
    overflow-x: hidden;
  }
  .scheduled-view {
    padding: 1rem;
  }

  .section-header {
    flex-direction: column;
    align-items: flex-start;
    margin-bottom: 1.5rem;
  }

  .matches-count {
    margin-top: 1rem;
    padding: 0.4rem 1rem;
    font-size: 0.8rem;
  }
  
  .match-teams-wrapper {
    display: flex;
    flex-direction: row;
    align-items: center;
    justify-content: center;
    flex-wrap: wrap;
    gap: 0.5rem;
  }
  
  .match-team {
    flex-direction: column;
    align-items: center;
    flex: 0 0 auto;
    max-width: 45%;
    gap: 0.25rem;
  }

  .team-logo-img {
    width: clamp(40px, 10vw, 60px);
    height: clamp(40px, 10vw, 60px);
    border-width: 2px;
  }

  .team-name {
    font-size: clamp(0.8rem, 2.5vw, 1rem);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    max-width: 100%;
  }

  .vs-section {
    position: static;
    transform: none;
    font-size: clamp(1rem, 3vw, 1.2rem);
    padding: 0.3rem 0.6rem;
    order: 2;
    flex-shrink: 0;
    margin: 0 0.5rem;
  }

  .team1 {
    order: 1;
  }
  .team2 {
    order: 3;
  }
  
  /* Se corrigió esta sección para que los botones estén uno al lado del otro */
  .match-actions {
    display: flex;
    flex-direction: row; /* Cambio de column a row para que se pongan uno al lado del otro */
    gap: 0.75rem;
    justify-content: center; /* Centra los botones */
  }

  .action-btn {
    font-size: clamp(0.8rem, 2.5vw, 1rem);
    flex-grow: 1; /* Permite que los botones crezcan para ocupar el espacio */
    padding: 0.6rem;
  }

  /* Ajustar padding general y espaciado para evitar el scroll */
  .scheduled-view {
    padding: 1rem;
  }
  .match-card {
    padding: 0.8rem;
    gap: 1rem;
  }
  .card-content {
    gap: 1rem;
    margin-bottom: 1rem;
  }
}

/* Para pantallas muy pequeñas, ajustamos aún más */
@media (max-width: 380px) {
  .scheduled-view {
    padding: 0.5rem;
  }
  .match-card {
    padding: 0.7rem;
  }
  .team-logo-img {
    width: clamp(35px, 9vw, 50px);
    height: clamp(35px, 9vw, 50px);
  }
  .team-name {
    font-size: clamp(0.75rem, 2.2vw, 0.9rem);
  }
  .vs-section {
    font-size: clamp(0.9rem, 2.8vw, 1.1rem);
  }
  .action-btn {
    font-size: clamp(0.7rem, 2vw, 0.9rem);
    padding: 0.6rem;
  }
}
</style>