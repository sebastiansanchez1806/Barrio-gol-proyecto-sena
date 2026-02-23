<template>
  <div class="eliminated-view">
    <div class="search-container">
      <div class="search-icon">🔍</div>
      <input
        type="text"
        v-model="searchQuery"
        placeholder="Buscar por nombre o ID del equipo..."
        class="search-input"
      />
    </div>
    

    <div class="section-header">
      <h2 class="title-animation">
        Equipos Eliminados <span class="header-icon">💀</span>
      </h2>
      <div class="eliminated-count count-animation">
        <span class="count-number">{{ filteredEliminatedTeams.length }}</span> equipos
      </div>
    </div>
    
    <div v-if="filteredEliminatedTeams.length === 0" class="empty-state">
      <div class="empty-icon">👻</div>
      <p>No se encontraron equipos</p>
    </div>
    <div v-else class="teams-grid">
      <div
        v-for="team in filteredEliminatedTeams"
        :key="team.id"
        class="team-card eliminated"
        @click="$emit('open-team-modal', team, 'eliminated')"
      >
        <div class="card-content">
          <img
            :src="getLogoEquipoUrl(team.logo)"
            alt="Team Logo"
            class="team-logo-img"
          />
          <div class="team-name">{{ team.name }}</div>
          <div class="eliminated-badge">Eliminado</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { defineProps, defineEmits, ref, computed } from 'vue';

const props = defineProps({
  eliminatedTeams: {
    type: Array,
    required: true,
  },
});
const emit = defineEmits(['open-team-modal']);

const searchQuery = ref('');

const filteredEliminatedTeams = computed(() => {
  if (!searchQuery.value) {
    return props.eliminatedTeams;
  }
  const query = searchQuery.value.toLowerCase();
  return props.eliminatedTeams.filter(team => {
    const nameMatch = team.name.toLowerCase().includes(query);
    const idMatch = String(team.id).includes(query);
    return nameMatch || idMatch;
  });
});

const getLogoEquipoUrl = (logo) => {
  if (!logo) return '';
  if (logo.startsWith('http')) return logo;
  return `http://localhost:8000/${logo}`;
};
</script>

<style scoped>
/* Estilos generales y animaciones */
.eliminated-view {
  padding: 2rem;
  background-color: #121212;
  color: #e0e0e0;
  /* La línea 'min-height: 100vh;' ha sido eliminada */
  font-family: 'Montserrat', sans-serif;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2.5rem;
  padding-bottom: 1rem;
  border-bottom: 2px solid #282828;
}

.section-header h2 {
  font-weight: 700;
  font-size: 2.5rem;
  color: #ff3b3b;
  text-shadow: 0 0 10px rgba(255, 59, 59, 0.4);
  letter-spacing: 1px;
  transition: all 0.3s ease;
}

.section-header h2:hover {
  transform: scale(1.02);
  color: #ff6060;
}

.header-icon {
  margin-left: 10px;
  font-size: 2.2rem;
}

.eliminated-count {
  background-color: #282828;
  padding: 0.5rem 1.2rem;
  border-radius: 20px;
  font-size: 1.1rem;
  font-weight: 600;
  color: #ff3b3b;
  border: 1px solid #ff3b3b;
  box-shadow: 0 0 5px rgba(255, 59, 59, 0.5);
  transition: all 0.3s ease;
}

.eliminated-count:hover {
  background-color: #ff3b3b;
  color: #121212;
  box-shadow: 0 0 15px rgba(255, 59, 59, 0.8);
  transform: scale(1.05);
}

.count-number {
  font-weight: bold;
}

.empty-state {
  text-align: center;
  padding: 5rem 2rem;
  color: #6a6a6a;
}

.empty-icon {
  font-size: 5rem;
  margin-bottom: 2rem;
}

.teams-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 1.5rem;
}

.team-card {
  background: rgba(40, 40, 40, 0.5);
  border-radius: 12px;
  padding: 1.5rem;
  text-align: center;
  cursor: pointer;
  transition: all 0.4s ease;
  position: relative;
  border: 2px solid transparent;
  backdrop-filter: blur(5px);
}

.team-card.eliminated {
  opacity: 0.6;
  background: rgba(40, 40, 40, 0.3);
  box-shadow: inset 0 0 15px rgba(255, 59, 59, 0.2);
}

.team-card:hover {
  opacity: 1;
  transform: scale(1.03);
  border-color: #ff3b3b;
  box-shadow: 0 0 20px rgba(255, 59, 59, 0.5);
}

.card-content {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.team-logo-img {
  width: 60px;
  height: 60px;
  object-fit: cover;
  border-radius: 50%;
  border: 3px solid #ff3b3b;
  margin-bottom: 1rem;
  transition: transform 0.3s ease;
}

.team-card:hover .team-logo-img {
  transform: rotate(360deg);
  border-color: #ff6060;
}

.team-name {
  font-weight: 700;
  color: #f0f0f0;
  font-size: 1.2rem;
  margin-bottom: 0.5rem;
  text-shadow: 1px 1px 2px #000;
}

.eliminated-badge {
  position: absolute;
  top: 10px;
  right: 10px;
  background: #ff3b3b;
  color: white;
  padding: 0.3rem 0.8rem;
  border-radius: 20px;
  font-size: 0.75rem;
  font-weight: bold;
  letter-spacing: 0.5px;
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.3);
}

/* --- Estilos para el Buscador --- */
.search-container {
  position: relative;
  margin-bottom: 2rem;
  width: 100%;
  max-width: 600px;
  margin-left: auto;
  margin-right: auto;
}

.search-input {
  width: 100%;
  padding: 0.8rem 0.8rem 0.8rem 3rem;
  background-color: #282828;
  border: 1px solid #444;
  border-radius: 25px;
  color: #e0e0e0;
  font-size: 1rem;
  outline: none;
  transition: all 0.3s ease;
}

.search-input::placeholder {
  color: #6a6a6a;
}

.search-input:focus {
  border-color: #ff3b3b;
  box-shadow: 0 0 8px rgba(255, 59, 59, 0.5);
}

.search-icon {
  position: absolute;
  left: 1rem;
  top: 50%;
  transform: translateY(-50%);
  color: #6a6a6a;
  font-size: 1.2rem;
  pointer-events: none;
}

/* --- Media Queries (Mantenidos para responsividad) --- */
@media (max-width: 768px) {
  .eliminated-view {
    padding: 1rem;
  }

  .section-header {
    flex-direction: column;
    align-items: flex-start;
    margin-bottom: 1.5rem;
    padding-bottom: 0.8rem;
  }

  .section-header h2 {
    font-size: 1.8rem;
    margin-bottom: 0.5rem;
  }

  .header-icon {
    font-size: 1.6rem;
  }

  .eliminated-count {
    font-size: 0.9rem;
    padding: 0.4rem 1rem;
  }

  .empty-icon {
    font-size: 3rem;
    margin-bottom: 1rem;
  }

  .teams-grid {
    grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
    gap: 1rem;
  }

  .team-card {
    padding: 1rem;
  }

  .team-logo-img {
    width: 40px;
    height: 40px;
    margin-bottom: 0.8rem;
    border-width: 2px;
  }

  .team-name {
    font-size: 1rem;
  }

  .eliminated-badge {
    top: 5px;
    right: 5px;
    padding: 0.2rem 0.6rem;
    font-size: 0.65rem;
  }

  .search-container {
    margin-bottom: 1.5rem;
  }

  .search-input {
    padding: 0.6rem 0.6rem 0.6rem 2.5rem;
    font-size: 0.9rem;
  }

  .search-icon {
    left: 0.8rem;
    font-size: 1rem;
  }
}

@media (max-width: 480px) {
  .eliminated-view {
    padding: 0.8rem;
  }

  .section-header h2 {
    font-size: 1.5rem;
  }

  .header-icon {
    font-size: 1.3rem;
  }

  .eliminated-count {
    font-size: 0.8rem;
    padding: 0.3rem 0.8rem;
  }

  .teams-grid {
    grid-template-columns: 1fr;
    gap: 0.8rem;
  }

  .team-card {
    padding: 0.8rem;
  }

  .team-logo-img {
    width: 35px;
    height: 35px;
    margin-bottom: 0.6rem;
  }

  .team-name {
    font-size: 0.9rem;
  }

  .eliminated-badge {
    font-size: 0.6rem;
    padding: 0.2rem 0.5rem;
  }
}
</style>