<template>
  <div class="historial-container">
    <div class="background-pattern"></div>

    <div class="fixed-back-button">
      <button @click="$router.go(-1)" style="background:black;color:gold;border:2px solid gold;padding:8px 16px;border-radius:6px;cursor:pointer;">
        Volver
      </button>
    </div>

    <div class="header">
      <div class="title-ornament-top"></div>
      <h1 class="title">HISTORIAL DE ENFRENTAMIENTOS</h1>
      <div class="subtitle">Clásicos que marcaron historia</div>
      <div class="title-ornament-bottom"></div>

      <div class="search-container">
        <input
          type="text"
          v-model="searchTerm"
          placeholder="Buscar por equipo, ID, resultado o fecha..."
          class="search-input"
        />
        <select v-model="filterType" class="filter-select">
          <option value="all">Todo</option>
          <option value="nombre_equipo">Nombre de Equipo</option>
          <option value="id">ID de Enfrentamiento</option>
          <option value="resultado">Resultado (goles)</option>
          <option value="fecha">Fecha</option>
          <option value="estado">Estado</option>
        </select>
      </div>
    </div>

    <div class="enfrentamientos-list">
      <div
        v-for="enfrentamiento in filteredEnfrentamientos"
        :key="enfrentamiento.id_enfrentamiento"
        class="enfrentamiento-card"
      >
        <div class="card-decoration-top"></div>

        <div class="fecha-container">
          <div class="fecha-ornament"></div>
          <div class="fecha">
            {{ formatearFecha(enfrentamiento.fecha) }}
          </div>
          <div class="fecha-ornament"></div>
        </div>

        <div class="enfrentamiento-content">
          <div
            class="equipo"
            :class="{ 'ganador': enfrentamiento.equipo_a.resultado > enfrentamiento.equipo_b.resultado }"
            @click="verEquipo(enfrentamiento.equipo_a.id)"
          >
            <div class="equipo-button">
              <div class="logo-container">
                <div class="logo-glow" :class="{ 'winner-glow': enfrentamiento.equipo_a.resultado > enfrentamiento.equipo_b.resultado }"></div>
                <img :src="getLogoEquipoUrl(enfrentamiento.equipo_a.logo)" :alt="enfrentamiento.equipo_a.nombre" class="logo">
                <div class="logo-overlay">
                  <span class="ver-equipo-text">VER EQUIPO</span>
                </div>
              </div>
              <div class="equipo-info">
                <h3 class="nombre-equipo">{{ enfrentamiento.equipo_a.nombre }}</h3>
                <div class="resultado" :class="{ 'ganador-score': enfrentamiento.equipo_a.resultado > enfrentamiento.equipo_b.resultado }">
                  {{ enfrentamiento.equipo_a.resultado }}
                </div>
                <div class="crown" v-if="enfrentamiento.equipo_a.resultado > enfrentamiento.equipo_b.resultado">👑</div>
              </div>
            </div>
          </div>

          <div class="vs-container">
            <div class="vs-decoration-top"></div>
            <div class="vs-text">VS</div>
            <div class="vs-decoration-bottom"></div>
            <div class="battle-swords">⚔️</div>
          </div>

          <div
            class="equipo"
            :class="{ 'ganador': enfrentamiento.equipo_b.resultado > enfrentamiento.equipo_a.resultado }"
            @click="verEquipo(enfrentamiento.equipo_b.id)"
          >
            <div class="equipo-button">
              <div class="equipo-info">
                <h3 class="nombre-equipo">{{ enfrentamiento.equipo_b.nombre }}</h3>
                <div class="resultado" :class="{ 'ganador-score': enfrentamiento.equipo_b.resultado > enfrentamiento.equipo_a.resultado }">
                  {{ enfrentamiento.equipo_b.resultado }}
                </div>
                <div class="crown" v-if="enfrentamiento.equipo_b.resultado > enfrentamiento.equipo_a.resultado">👑</div>
              </div>
              <div class="logo-container">
                <div class="logo-glow" :class="{ 'winner-glow': enfrentamiento.equipo_b.resultado > enfrentamiento.equipo_a.resultado }"></div>
                <img :src="getLogoEquipoUrl(enfrentamiento.equipo_b.logo)" :alt="enfrentamiento.equipo_b.nombre" class="logo">
                <div class="logo-overlay">
                  <span class="ver-equipo-text">VER EQUIPO</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="resultado-section">
          <div class="resultado-badge">
            <div class="badge-ornament"></div>
            <span v-if="enfrentamiento.equipo_a.resultado > enfrentamiento.equipo_b.resultado">
              🏆 Victoria
              <span @click.stop="verEquipo(enfrentamiento.equipo_a.id)" class="clickable-team-name">
                {{ enfrentamiento.equipo_a.nombre }}
              </span>
            </span>
            <span v-else-if="enfrentamiento.equipo_b.resultado > enfrentamiento.equipo_a.resultado">
              🏆 Victoria
              <span @click.stop="verEquipo(enfrentamiento.equipo_b.id)" class="clickable-team-name">
                {{ enfrentamiento.equipo_b.nombre }}
              </span>
            </span>
            <span v-else>⚖️ Empate Épico</span>
            <div class="badge-ornament"></div>
          </div>
        </div>

        <div class="card-decoration-bottom"></div>
      </div>
      <div v-if="isLoading" class="loading-message">Cargando más enfrentamientos...</div>
      <div v-if="!hasMore && !isLoading && enfrentamientos.length > 0" class="no-results-message">
        No hay más enfrentamientos para mostrar.
      </div>
      <div v-if="filteredEnfrentamientos.length === 0 && !isLoading" class="no-results-message">
        No se encontraron enfrentamientos con los filtros aplicados.
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed, onUnmounted, watch } from 'vue';
import { useRoute, useRouter } from 'vue-router';

const route = useRoute();
const router = useRouter();

const enfrentamientos = ref([]);
const searchTerm = ref('');
const filterType = ref('all');
const page = ref(0);
const limit = ref(20);
const isLoading = ref(false);
const hasMore = ref(true);

const fetchEnfrentamientos = async () => {
  if (isLoading.value || !hasMore.value) return;

  isLoading.value = true;
  try {
    const idTorneoUrl = route.params.id;

    if (!idTorneoUrl) {
      console.error('ID del torneo no encontrado en la URL. Asegúrate de que la ruta sea /historial/:id');
      isLoading.value = false;
      return;
    }

    const response = await fetch(`http://localhost:8000/torneos/${idTorneoUrl}/enfrentamientos_finalizados?skip=${page.value * limit.value}&limit=${limit.value}`);

    if (!response.ok) {
      throw new Error(`Error HTTP: ${response.status}`);
    }

    const data = await response.json();
    
    if (data.enfrentamientos.length < limit.value) {
      hasMore.value = false;
    }

    const newEnfrentamientos = data.enfrentamientos.map(enf => ({
      id_enfrentamiento: enf.id_enfrentamiento,
      fecha: enf.fecha,
      hora: enf.hora,
      estado: enf.estado,
      equipo_a: {
        id: enf.equipo_a.id,
        nombre: enf.equipo_a.nombre,
        logo: enf.equipo_a.logo,
        resultado: enf.equipo_a.resultado
      },
      equipo_b: {
        id: enf.equipo_b.id,
        nombre: enf.equipo_b.nombre,
        logo: enf.equipo_b.logo,
        resultado: enf.equipo_b.resultado
      },
      golesLocal: enf.equipo_a.resultado,
      golesVisitante: enf.equipo_b.resultado
    }));

    enfrentamientos.value.push(...newEnfrentamientos);
    page.value++;

  } catch (error) {
    console.error("Hubo un error al obtener los enfrentamientos:", error);
    hasMore.value = false;
  } finally {
    isLoading.value = false;
  }
};

const handleScroll = () => {
  const scrollableElement = document.documentElement;
  const bottomOfWindow = scrollableElement.scrollTop + scrollableElement.clientHeight >= scrollableElement.scrollHeight - 100;

  if (bottomOfWindow && !isLoading.value && hasMore.value && !searchTerm.value) {
    fetchEnfrentamientos();
  }
};

const formatearFecha = (fecha) => {
  const date = new Date(fecha);
  return date.toLocaleDateString('es-ES', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  });
};

const getLogoEquipoUrl = (logoPath) => {
  if (!logoPath) return '';
  if (logoPath.startsWith('http://') || logoPath.startsWith('https://')) {
    return logoPath;
  }
  return `http://localhost:8000/${logoPath}`;
};

const verEquipo = (equipoId) => {
  router.push(`/inspeccion_equipo/${equipoId}`);
};

const filteredEnfrentamientos = computed(() => {
  if (!searchTerm.value) {
    return enfrentamientos.value;
  }

  const normalizedSearchTerm = searchTerm.value.toLowerCase().trim();

  return enfrentamientos.value.filter(enfrentamiento => {
    switch (filterType.value) {
      case 'nombre_equipo':
        return enfrentamiento.equipo_a.nombre.toLowerCase().includes(normalizedSearchTerm) ||
          enfrentamiento.equipo_b.nombre.toLowerCase().includes(normalizedSearchTerm);
      case 'id':
        return String(enfrentamiento.id_enfrentamiento).includes(normalizedSearchTerm);
      case 'resultado':
        return String(enfrentamiento.equipo_a.resultado).includes(normalizedSearchTerm) ||
          String(enfrentamiento.equipo_b.resultado).includes(normalizedSearchTerm);
      case 'fecha':
        return enfrentamiento.fecha.includes(normalizedSearchTerm);
      case 'estado':
        return enfrentamiento.estado.toLowerCase().includes(normalizedSearchTerm);
      case 'all':
      default:
        return (
          enfrentamiento.equipo_a.nombre.toLowerCase().includes(normalizedSearchTerm) ||
          enfrentamiento.equipo_b.nombre.toLowerCase().includes(normalizedSearchTerm) ||
          String(enfrentamiento.id_enfrentamiento).includes(normalizedSearchTerm) ||
          String(enfrentamiento.equipo_a.resultado).includes(normalizedSearchTerm) ||
          String(enfrentamiento.equipo_b.resultado).includes(normalizedSearchTerm) ||
          enfrentamiento.fecha.includes(normalizedSearchTerm) ||
          enfrentamiento.estado.toLowerCase().includes(normalizedSearchTerm)
        );
    }
  });
});

watch(searchTerm, () => {
    page.value = 0;
    hasMore.value = true;
    enfrentamientos.value = [];
    fetchEnfrentamientos();
});

onMounted(() => {
  fetchEnfrentamientos();
  window.addEventListener('scroll', handleScroll);
});

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll);
});
</script>
<style scoped>
/* Estilos generales (mantener) */
.search-container {
  margin-top: 25px;
  margin-bottom: 30px;
  display: flex;
  justify-content: center;
  gap: 15px;
  flex-wrap: wrap;
}

.search-input {
  padding: 12px 20px;
  border: 2px solid gold;
  border-radius: 8px;
  background-color: #0f0f1c;
  color: #e0e0e0;
  font-size: 1.1em;
  width: 100%;
  max-width: 400px;
  box-shadow: 0 0 10px rgba(255, 215, 0, 0.3);
  transition: border-color 0.3s ease, box-shadow 0.3s ease;
}

.search-input::placeholder {
  color: #aaa;
}

.search-input:focus {
  border-color: #fff;
  box-shadow: 0 0 15px rgba(255, 215, 0, 0.6);
  outline: none;
}

.filter-select {
  padding: 12px 15px;
  border: 2px solid gold;
  border-radius: 8px;
  background-color: #0f0f1c;
  color: gold;
  font-size: 1.1em;
  cursor: pointer;
  box-shadow: 0 0 10px rgba(255, 215, 0, 0.3);
  transition: border-color 0.3s ease, box-shadow 0.3s ease;
}

.filter-select:focus {
  border-color: #fff;
  box-shadow: 0 0 15px rgba(255, 215, 0, 0.6);
  outline: none;
}

.clickable-team-name {
  text-decoration: underline;
  cursor: pointer;
  transition: color 0.2s ease;
}

.clickable-team-name:hover {
  color: white;
}

.no-results-message {
  grid-column: 1 / -1;
  text-align: center;
  font-size: 1.5em;
  color: #ccc;
  margin-top: 50px;
  padding: 20px;
  background-color: rgba(0, 0, 0, 0.4);
  border-radius: 10px;
  border: 1px solid #555;
}

.historial-container {
  min-height: 100vh;
  background:
    radial-gradient(circle at 20% 80%, rgba(212, 175, 55, 0.1) 0%, transparent 50%),
    radial-gradient(circle at 80% 20%, rgba(212, 175, 55, 0.1) 0%, transparent 50%),
    linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 50%, #2d2d2d 100%);
  padding: 3rem 2rem;
  /* Ajuste de padding para el botón fijo */
  padding-top: 6rem;
  font-family: 'Cinzel', 'Playfair Display', serif;
  position: relative;
  /* ✨ Solución al problema de scroll lateral */
  overflow-x: hidden;
}

/* Estilo para el botón fijo */
.fixed-back-button {
  position: fixed;
  top: 20px;
  left: 20px;
  z-index: 1000; /* Asegura que esté por encima de todo */
}

.background-pattern {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-image:
    repeating-linear-gradient(
      45deg,
      transparent,
      transparent 100px,
      rgba(212, 175, 55, 0.02) 100px,
      rgba(212, 175, 55, 0.02) 101px
    );
  pointer-events: none;
}

.header {
  text-align: center;
  margin-bottom: 4rem;
  position: relative;
}

.title-ornament-top {
  width: 300px;
  height: 20px;
  margin: 0 auto 1rem;
  background:
    radial-gradient(ellipse at center, #d4af37 0%, transparent 70%),
    linear-gradient(90deg, transparent, #d4af37 20%, #d4af37 80%, transparent);
  clip-path: polygon(10% 0%, 90% 0%, 100% 100%, 0% 100%);
}

.title {
  font-size: 4rem;
  font-weight: 900;
  color: #d4af37;
  text-shadow:
    0 0 20px rgba(212, 175, 55, 0.5),
    2px 2px 4px rgba(0, 0, 0, 0.8),
    0 0 40px rgba(212, 175, 55, 0.3);
  letter-spacing: 4px;
  margin: 1rem 0;
  animation: titleGlow 3s ease-in-out infinite alternate;
}

@keyframes titleGlow {
  from { text-shadow: 0 0 20px rgba(212, 175, 55, 0.5), 2px 2px 4px rgba(0, 0, 0, 0.8); }
  to { text-shadow: 0 0 30px rgba(212, 175, 55, 0.8), 2px 2px 4px rgba(0, 0, 0, 0.8); }
}

.subtitle {
  color: #888;
  font-style: italic;
  font-size: 1.2rem;
  margin-bottom: 1rem;
}

.title-ornament-bottom {
  width: 400px;
  height: 3px;
  background: linear-gradient(90deg, transparent, #d4af37, transparent);
  margin: 1rem auto;
  position: relative;
}

.title-ornament-bottom::before,
.title-ornament-bottom::after {
  content: '◆';
  position: absolute;
  top: -8px;
  color: #d4af37;
  font-size: 1rem;
}

.title-ornament-bottom::before { left: 20px; }
.title-ornament-bottom::after { right: 20px; }

.enfrentamientos-list {
  max-width: 1400px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 3rem;
}

.enfrentamiento-card {
  background:
    linear-gradient(145deg, rgba(42, 42, 42, 0.95), rgba(31, 31, 31, 0.95)),
    linear-gradient(45deg, transparent 30%, rgba(212, 175, 55, 0.05) 50%, transparent 70%);
  border: 2px solid transparent;
  background-clip: padding-box;
  border-radius: 25px;
  padding: 3rem;
  box-shadow:
    0 20px 60px rgba(0, 0, 0, 0.6),
    inset 0 1px 0 rgba(255, 255, 255, 0.1),
    0 0 0 2px rgba(212, 175, 55, 0.2);
  transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  position: relative;
  overflow: hidden;
}

.enfrentamiento-card::before {
  content: '';
  position: absolute;
  top: -2px;
  left: -2px;
  right: -2px;
  bottom: -2px;
  background: linear-gradient(45deg, #d4af37, transparent, #d4af37);
  border-radius: 25px;
  z-index: -1;
  opacity: 0;
  transition: opacity 0.3s ease;
}

.enfrentamiento-card:hover::before {
  opacity: 1;
}

.enfrentamiento-card:hover {
  transform: translateY(-10px) scale(1.02);
  box-shadow:
    0 30px 80px rgba(0, 0, 0, 0.8),
    inset 0 1px 0 rgba(255, 255, 255, 0.2),
    0 0 50px rgba(212, 175, 55, 0.3);
}

.card-decoration-top,
.card-decoration-bottom {
  height: 4px;
  background: linear-gradient(90deg, transparent, #d4af37 20%, #d4af37 80%, transparent);
  margin: 0 -3rem;
}

.card-decoration-top {
  margin-bottom: 2rem;
  border-radius: 0 0 50% 50%;
}

.card-decoration-bottom {
  margin-top: 2rem;
  border-radius: 50% 50% 0 0;
}

.fecha-container {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1rem;
  margin-bottom: 2rem;
}

.fecha-ornament {
  width: 50px;
  height: 2px;
  background: linear-gradient(90deg, transparent, #d4af37, transparent);
}

.fecha {
  color: #d4af37;
  font-size: 1.1rem;
  font-weight: bold;
  padding: 1rem 2rem;
  background:
    linear-gradient(145deg, #333, #222),
    radial-gradient(circle at center, rgba(212, 175, 55, 0.1), transparent);
  border: 1px solid rgba(212, 175, 55, 0.3);
  border-radius: 30px;
  text-shadow: 0 0 10px rgba(212, 175, 55, 0.5);
  box-shadow: inset 0 2px 5px rgba(0, 0, 0, 0.3);
}

.enfrentamiento-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 2rem;
}

.equipo {
  flex: 1;
  cursor: pointer;
}

.equipo-button {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  padding: 1rem;
  border-radius: 20px;
  transition: all 0.3s ease;
  position: relative;
}

.equipo-button:hover {
  background: rgba(212, 175, 55, 0.1);
  transform: scale(1.05);
}

.logo-container {
  width: 100px;
  height: 100px;
  position: relative;
  border: 4px solid #555;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  background:
    radial-gradient(circle at 30% 30%, #444, #222),
    linear-gradient(145deg, #333, #111);
  box-shadow:
    inset 0 4px 8px rgba(0, 0, 0, 0.4),
    0 8px 16px rgba(0, 0, 0, 0.3);
  overflow: hidden;
  transition: all 0.3s ease;
}

.logo-glow {
  position: absolute;
  inset: -10px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(212, 175, 55, 0.3), transparent 70%);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.logo-glow.winner-glow {
  opacity: 1;
  animation: winnerPulse 2s ease-in-out infinite;
}

@keyframes winnerPulse {
  0%, 100% { transform: scale(1); opacity: 0.3; }
  50% { transform: scale(1.1); opacity: 0.6; }
}

.logo {
  width: 75px;
  height: 75px;
  object-fit: cover;
  border-radius: 50%;
  transition: all 0.3s ease;
}

.logo-overlay {
  position: absolute;
  inset: 0;
  background: rgba(0, 0, 0, 0.8);
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  opacity: 0;
  transition: all 0.3s ease;
}

.equipo:hover .logo-overlay {
  opacity: 1;
}

.ver-equipo-text {
  color: #d4af37;
  font-size: 0.8rem;
  font-weight: bold;
  text-align: center;
  letter-spacing: 1px;
}

.equipo-info {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  position: relative;
}

.nombre-equipo {
  color: #ffffff;
  font-size: 1.4rem;
  font-weight: bold;
  margin: 0;
  text-align: center;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.8);
  transition: all 0.3s ease;
}

.equipo:hover .nombre-equipo {
  color: #d4af37;
  text-shadow: 0 0 10px rgba(212, 175, 55, 0.5);
}

.resultado {
  font-size: 3rem;
  font-weight: 900;
  color: #cccccc;
  text-shadow: 3px 3px 6px rgba(0, 0, 0, 0.8);
  min-width: 80px;
  text-align: center;
  transition: all 0.3s ease;
}

.resultado.ganador-score {
  color: #d4af37;
  text-shadow: 0 0 20px rgba(212, 175, 55, 0.7);
  animation: scoreGlow 2s ease-in-out infinite alternate;
}

@keyframes scoreGlow {
  from { text-shadow: 0 0 20px rgba(212, 175, 55, 0.7); }
  to { text-shadow: 0 0 30px rgba(212, 175, 55, 1); }
}

.crown {
  font-size: 2rem;
  position: absolute;
  top: -1rem;
  right: -1rem;
  animation: crownFloat 2s ease-in-out infinite;
}

@keyframes crownFloat {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-5px); }
}

.vs-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin: 0 3rem;
  position: relative;
}

.vs-decoration-top,
.vs-decoration-bottom {
  width: 80px;
  height: 3px;
  background: linear-gradient(90deg, transparent, #d4af37, transparent);
}

.vs-text {
  color: #d4af37;
  font-size: 2rem;
  font-weight: 900;
  padding: 1rem;
  background:
    radial-gradient(circle, rgba(212, 175, 55, 0.2), transparent 70%),
    linear-gradient(145deg, #333, #222);
  border: 2px solid rgba(212, 175, 55, 0.3);
  border-radius: 50%;
  text-shadow: 0 0 15px rgba(212, 175, 55, 0.8);
  box-shadow:
    0 0 20px rgba(212, 175, 55, 0.3),
    inset 0 2px 5px rgba(0, 0, 0, 0.3);
  animation: vsRotate 4s linear infinite;
}

@keyframes vsRotate {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

.battle-swords {
  font-size: 1.5rem;
  margin-top: 0.5rem;
  animation: swordClash 1s ease-in-out infinite alternate;
}

@keyframes swordClash {
  from { transform: scale(1); }
  to { transform: scale(1.1); }
}

.resultado-section {
  display: flex;
  justify-content: center;
}

.resultado-badge {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem 2rem;
  background:
    linear-gradient(145deg, #333, #222),
    radial-gradient(ellipse at center, rgba(212, 175, 55, 0.1), transparent);
  border: 2px solid rgba(212, 175, 55, 0.4);
  border-radius: 50px;
  color: #ffffff;
  font-weight: bold;
  font-size: 1.1rem;
  text-transform: uppercase;
  letter-spacing: 2px;
  box-shadow:
    0 10px 25px rgba(0, 0, 0, 0.4),
    inset 0 1px 3px rgba(255, 255, 255, 0.1);
  position: relative;
  overflow: hidden;
}

.badge-ornament {
  width: 20px;
  height: 20px;
  background: radial-gradient(circle, #d4af37, transparent);
  border-radius: 50%;
}

/* 🚀 Estilos para móviles y tabletas */
@media (max-width: 768px) {
  /* Alineación del encabezado */
  .header {
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    margin-bottom: 2rem;
  }

  /* El botón fijo ya no necesita ser reordenado */
  /* Ajuste para los títulos y subtítulos */
  .title-ornament-top {
    width: 150px;
    height: 10px;
  }

  /* ✨ Título principal más pequeño */
  .title {
    font-size: 1.8rem;
    letter-spacing: 1px;
    margin: 0;
  }

  .subtitle {
    font-size: 0.9rem;
    margin-top: 5px;
    margin-bottom: 10px;
  }

  .title-ornament-bottom {
    width: 200px;
  }

  /* Distribución de la barra de búsqueda y filtros */
  .search-container {
    flex-direction: column;
    gap: 10px;
    margin-top: 15px;
    margin-bottom: 20px;
  }

  .search-input, .filter-select {
    font-size: 1em;
    width: 100%;
    max-width: none;
  }

  /* Tarjetas de enfrentamiento */
  .enfrentamientos-list {
    gap: 2rem;
  }

  .enfrentamiento-card {
    padding: 1.5rem;
    margin: 0 0.5rem;
  }

  .card-decoration-top, .card-decoration-bottom {
    margin: 0 -1.5rem;
  }

  /* Diseño de los equipos en la tarjeta */
  .enfrentamiento-content {
    flex-direction: column;
    gap: 2rem;
    margin-bottom: 1.5rem;
  }

  .equipo {
    width: 100%;
  }

  .equipo-button {
    flex-direction: column;
    gap: 0.5rem;
    padding: 0.5rem;
  }

  .equipo-button:hover {
    transform: none;
    background: transparent;
  }

  .logo-container {
    width: 70px;
    height: 70px;
    border-width: 2px;
  }

  .logo {
    width: 50px;
    height: 50px;
  }

  .ver-equipo-text {
    font-size: 0.7rem;
  }

  .equipo-info {
    flex-direction: row;
    align-items: center;
    justify-content: center;
    gap: 1rem;
  }

  .nombre-equipo {
    font-size: 1rem;
  }

  .resultado {
    font-size: 1.8rem;
    min-width: 40px;
  }

  .crown {
    font-size: 1.2rem;
    top: -0.5rem;
    right: -0.5rem;
  }

  /* Estilo del "VS" */
  .vs-container {
    flex-direction: row;
    align-items: center;
    margin: 0;
    gap: 1rem;
  }

  .vs-decoration-top,
  .vs-decoration-bottom {
    width: 30px;
  }

  .vs-text {
    font-size: 1.2rem;
    padding: 0.6rem;
    animation: none;
  }

  .battle-swords {
    display: none;
  }

  /* Etiqueta de resultado final */
  .resultado-badge {
    padding: 0.7rem 1.2rem;
    font-size: 0.8rem;
  }

  .fecha-container {
    gap: 0.5rem;
    margin-bottom: 1.5rem;
  }

  .fecha {
    font-size: 0.9rem;
    padding: 0.6rem 1rem;
  }
}
</style>