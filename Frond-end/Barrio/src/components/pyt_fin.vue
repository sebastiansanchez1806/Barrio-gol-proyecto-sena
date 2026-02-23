<template>
  <div class="historial-container">
    <!-- Efectos de partículas de batalla -->
    <div class="battle-particles">
      <div class="particle" v-for="n in 20" :key="n"></div>
    </div>
    
    <!-- Botón de volver -->
    <button class="back-button" @click="volver">
      <span class="back-icon">⚔️</span>
      VOLVER AL CAMPO DE BATALLA
    </button>

    <!-- Título épico -->
    <div class="epic-title">
      <h1 class="main-title">⚡ CRÓNICAS DE GUERRA ⚡</h1>
      <p class="subtitle">Recuerdos de batallas épicas libradas</p>
    </div>

    <!-- Encabezado con pestañas tipo libro -->
    <div class="book-tabs">
      <button 
        :class="['tab', { active: activeTab === 'partidos' }]"
        @click="activeTab = 'partidos'"
      >
        🏆 DUELOS ÉPICOS
      </button>
      <button 
        :class="['tab', { active: activeTab === 'torneos' }]"
        @click="activeTab = 'torneos'"
      >
        👑 CONQUISTAS LEGENDARIAS
      </button>
    </div>

    <!-- Buscador -->
    <div class="search-container">
      <input 
        v-model="searchTerm" 
        type="text" 
        :placeholder="activeTab === 'partidos' ? 'Buscar partido...' : 'Buscar torneo...'"
        class="search-input"
      >
    </div>

    <!-- Contenido de Partidos -->
    <div v-if="activeTab === 'partidos'" class="content-section">
      <div class="section-title">⚔️ DUELOS DEL DESTINO COMPLETADOS ⚔️</div>
      
      <div class="items-grid">
        <div 
          v-for="partido in filteredPartidos" 
          :key="partido.id"
          class="item-card battle-card"
        >
          <div class="victory-flames" v-if="partido.ganado"></div>
          <div class="defeat-shadows" v-else></div>
          
          <div class="item-header">
            <img :src="partido.logo" :alt="partido.nombre" class="item-logo battle-logo">
            <div class="item-info">
              <h3 class="item-name">{{ partido.nombre }}</h3>
              <div :class="['result-badge epic-badge', partido.ganado ? 'victory' : 'defeat']">
                {{ partido.ganado ? '👑 VICTORIA ÉPICA' : '💀 DERROTA HEROICA' }}
              </div>
            </div>
          </div>
          
          <div class="battle-date">🗓️ Batalla librada: {{ formatDate(partido.fecha) }}</div>
          
          <div class="creator-info war-general">
            <img :src="partido.creador.logo" :alt="partido.creador.nombre" class="creator-logo general-emblem">
            <span class="creator-name">General: {{ partido.creador.nombre }}</span>
          </div>
          
          <button class="result-button epic-result-btn" @click="verResultado(partido.id, 'partido')">
            ⚡ REVIVIR LA BATALLA ⚡
          </button>
        </div>
      </div>
    </div>

    <!-- Contenido de Torneos -->
    <div v-if="activeTab === 'torneos'" class="content-section">
      <div class="section-title">🏆 CONQUISTAS LEGENDARIAS COMPLETADAS 🏆</div>
      
      <div class="items-grid">
        <div 
          v-for="torneo in filteredTorneos" 
          :key="torneo.id"
          class="item-card conquest-card"
        >
          <div class="golden-aura" v-if="torneo.ganado"></div>
          <div class="dark-aura" v-else></div>
          
          <div class="item-header">
            <img :src="torneo.logo" :alt="torneo.nombre" class="item-logo conquest-logo">
            <div class="item-info">
              <h3 class="item-name">{{ torneo.nombre }}</h3>
              <div :class="['result-badge legendary-badge', torneo.ganado ? 'champion' : 'fallen']">
                {{ torneo.ganado ? '🌟 CAMPEÓN SUPREMO' : '⚰️ GUERRERO CAÍDO' }}
              </div>
            </div>
          </div>
          
          <div class="conquest-date">📅 Conquista: {{ formatDate(torneo.fecha) }}</div>
          
          <div class="creator-info empire-ruler">
            <img :src="torneo.creador.logo" :alt="torneo.creador.nombre" class="creator-logo ruler-seal">
            <span class="creator-name">Emperador: {{ torneo.creador.nombre }}</span>
          </div>
          
          <button class="result-button legendary-result-btn" @click="verResultado(torneo.id, 'torneo')">
            🔥 CONTEMPLAR LA GLORIA 🔥
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'HistorialComponent',
  data() {
    return {
      activeTab: 'partidos',
      searchTerm: '',
      partidos: [
        {
          id: 1,
          nombre: 'Partido Champions',
          logo: 'https://via.placeholder.com/60x60/ff0000/ffffff?text=P1',
          ganado: true,
          fecha: '2024-05-15',
          creador: {
            nombre: 'Juan Pérez',
            logo: 'https://via.placeholder.com/30x30/00ff00/ffffff?text=JP'
          }
        },
        {
          id: 2,
          nombre: 'Liga Premier',
          logo: 'https://via.placeholder.com/60x60/0000ff/ffffff?text=P2',
          ganado: false,
          fecha: '2024-05-10',
          creador: {
            nombre: 'María García',
            logo: 'https://via.placeholder.com/30x30/ffff00/000000?text=MG'
          }
        },
        {
          id: 3,
          nombre: 'Copa Nacional',
          logo: 'https://via.placeholder.com/60x60/ff00ff/ffffff?text=P3',
          ganado: true,
          fecha: '2024-05-05',
          creador: {
            nombre: 'Carlos López',
            logo: 'https://via.placeholder.com/30x30/00ffff/000000?text=CL'
          }
        }
      ],
      torneos: [
        {
          id: 1,
          nombre: 'Torneo Mundial',
          logo: 'https://via.placeholder.com/60x60/ff6600/ffffff?text=T1',
          ganado: true,
          fecha: '2024-05-20',
          creador: {
            nombre: 'FIFA Organization',
            logo: 'https://via.placeholder.com/30x30/ff0000/ffffff?text=FO'
          }
        },
        {
          id: 2,
          nombre: 'Copa América',
          logo: 'https://via.placeholder.com/60x60/00aa00/ffffff?text=T2',
          ganado: false,
          fecha: '2024-05-12',
          creador: {
            nombre: 'CONMEBOL',
            logo: 'https://via.placeholder.com/30x30/0066ff/ffffff?text=CB'
          }
        },
        {
          id: 3,
          nombre: 'Liga Champions',
          logo: 'https://via.placeholder.com/60x60/aa0066/ffffff?text=T3',
          ganado: true,
          fecha: '2024-05-08',
          creador: {
            nombre: 'UEFA',
            logo: 'https://via.placeholder.com/30x30/ff6600/ffffff?text=UF'
          }
        }
      ]
    }
  },
  computed: {
    filteredPartidos() {
      return this.partidos.filter(partido => 
        partido.nombre.toLowerCase().includes(this.searchTerm.toLowerCase()) ||
        partido.creador.nombre.toLowerCase().includes(this.searchTerm.toLowerCase())
      )
    },
    filteredTorneos() {
      return this.torneos.filter(torneo => 
        torneo.nombre.toLowerCase().includes(this.searchTerm.toLowerCase()) ||
        torneo.creador.nombre.toLowerCase().includes(this.searchTerm.toLowerCase())
      )
    }
  },
  mounted() {
    this.fetchPartidos();
    document.body.style.background = "linear-gradient(135deg, #0a0a0a 0%, #1a0505 50%, #0a0a0a 100%)";
  },
  unmounted() {
    // 👇 Restaurar el fondo al salir del componente
    document.body.style.background = "";
  },
  methods: {
    fetchPartidos() {
      // Aquí puedes agregar la lógica para obtener los datos
      console.log('Obteniendo partidos y torneos...');
    },
    volver() {
      // Emitir evento o usar router para volver
      this.$emit('volver');
      // Si usas Vue Router: this.$router.go(-1) o this.$router.push('/ruta-anterior')
    },
    formatDate(dateString) {
      const date = new Date(dateString)
      return date.toLocaleDateString('es-ES', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    },
    verResultado(id, tipo) {
      console.log(`Ver resultado de ${tipo} con ID: ${id}`)
      // Aquí puedes agregar la lógica para ver el resultado
      this.$emit('ver-resultado', { id, tipo })
    }
  },
  watch: {
    activeTab() {
      this.searchTerm = ''
    }
  }
}
</script>

<style scoped>
/* Efectos de partículas de batalla */
.battle-particles {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  overflow: hidden;
}

.particle {
  position: absolute;
  width: 4px;
  height: 4px;
  background: radial-gradient(circle, #ff6b6b, #ff0000);
  border-radius: 50%;
  animation: float 6s infinite ease-in-out;
  box-shadow: 0 0 10px #ff0000;
}

.particle:nth-child(odd) {
  animation-delay: -2s;
  background: radial-gradient(circle, #ffd700, #ffaa00);
  box-shadow: 0 0 10px #ffd700;
}

.particle:nth-child(3n) {
  animation-delay: -4s;
  animation-duration: 8s;
}

@keyframes float {
  0%, 100% { transform: translateY(100vh) rotate(0deg); opacity: 0; }
  10% { opacity: 1; }
  90% { opacity: 1; }
  100% { transform: translateY(-100px) rotate(360deg); opacity: 0; }
}

/* Botón de volver épico */
.back-button {
  position: fixed;
  top: 20px;
  left: 20px;
  background: linear-gradient(145deg, #8B0000, #FF0000, #8B0000);
  border: 3px solid #FFD700;
  border-radius: 15px;
  color: #FFFFFF;
  font-weight: bold;
  font-size: 14px;
  padding: 12px 20px;
  cursor: pointer;
  transition: all 0.4s ease;
  box-shadow: 0 0 30px rgba(255, 215, 0, 0.6), inset 0 0 20px rgba(255, 0, 0, 0.3);
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.8);
  z-index: 1000;
  display: flex;
  align-items: center;
  gap: 10px;
}

.back-button:hover {
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 5px 40px rgba(255, 215, 0, 0.8), inset 0 0 30px rgba(255, 0, 0, 0.5);
  border-color: #FFF;
  background: linear-gradient(145deg, #FF0000, #FF6B6B, #FF0000);
}

.back-icon {
  font-size: 16px;
  animation: pulse 2s infinite;
}

@keyframes pulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.2); }
}

/* Título épico */
.epic-title {
  text-align: center;
  margin: 80px 0 40px 0;
  position: relative;
}

.main-title {
  font-size: 48px;
  font-weight: bold;
  background: linear-gradient(45deg, #FFD700, #FF6B6B, #FFD700);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  text-shadow: 0 0 30px rgba(255, 215, 0, 0.8);
  margin: 0;
  letter-spacing: 3px;
  animation: glow 3s ease-in-out infinite alternate;
}

.subtitle {
  font-size: 18px;
  color: rgba(255, 255, 255, 0.8);
  margin: 10px 0 0 0;
  font-style: italic;
  text-shadow: 0 0 10px rgba(255, 0, 0, 0.5);
}

@keyframes glow {
  from { text-shadow: 0 0 20px rgba(255, 215, 0, 0.8); }
  to { text-shadow: 0 0 40px rgba(255, 215, 0, 1), 0 0 60px rgba(255, 107, 107, 0.8); }
}

.historial-container {
  min-height: 100vh;
  color: #ffffff;
  font-family: 'Arial', sans-serif;
  padding: 20px;
  position: relative;
  overflow: hidden;
}


/* Pestañas tipo libro */
.book-tabs {
  display: flex;
  justify-content: center;
  margin-bottom: 30px;
  gap: 0;
}

.tab {
  background: linear-gradient(145deg, #1a1a1a, #0f0f0f);
  border: 2px solid #ff0000;
  color: #ffffff;
  padding: 15px 40px;
  font-size: 18px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  text-shadow: 0 0 10px rgba(255, 0, 0, 0.5);
  box-shadow: 0 0 20px rgba(255, 0, 0, 0.3);
  position: relative;
}

.tab:first-child {
  border-top-left-radius: 15px;
  border-bottom-left-radius: 15px;
  border-right: 1px solid #ff0000;
}

.tab:last-child {
  border-top-right-radius: 15px;
  border-bottom-right-radius: 15px;
  border-left: 1px solid #ff0000;
}

.tab:hover {
  background: linear-gradient(145deg, #2a1010, #1a0505);
  box-shadow: 0 0 30px rgba(255, 0, 0, 0.5);
  text-shadow: 0 0 15px rgba(255, 0, 0, 0.8);
}

.tab.active {
  background: linear-gradient(145deg, #ff0000, #cc0000);
  color: #ffffff;
  box-shadow: 0 0 40px rgba(255, 0, 0, 0.8);
  text-shadow: 0 0 20px rgba(255, 255, 255, 0.8);
  transform: translateY(-2px);
}

/* Buscador */
.search-container {
  display: flex;
  justify-content: center;
  margin-bottom: 30px;
}

.search-input {
  width: 100%;
  max-width: 600px;
  padding: 15px 25px;
  background: rgba(26, 26, 26, 0.8);
  border: 2px solid #ff0000;
  border-radius: 25px;
  color: #ffffff;
  font-size: 16px;
  box-shadow: 0 0 20px rgba(255, 0, 0, 0.3);
  transition: all 0.3s ease;
}

.search-input:focus {
  outline: none;
  box-shadow: 0 0 30px rgba(255, 0, 0, 0.6);
  text-shadow: 0 0 5px rgba(255, 0, 0, 0.5);
}

.search-input::placeholder {
  color: rgba(255, 255, 255, 0.6);
}

/* Sección de contenido */
.content-section {
  position: relative;
  z-index: 1;
}

.section-title {
  text-align: center;
  font-size: 24px;
  font-weight: bold;
  margin-bottom: 30px;
  color: #ff0000;
  text-shadow: 0 0 20px rgba(255, 0, 0, 0.8);
  letter-spacing: 2px;
}

/* Grid de elementos */
.items-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 25px;
  max-width: 1400px;
  margin: 0 auto;
}

/* Tarjeta de elemento con efectos épicos */
.item-card {
  background: linear-gradient(145deg, rgba(26, 26, 26, 0.95), rgba(15, 15, 15, 0.95));
  border: 2px solid #ff0000;
  border-radius: 15px;
  padding: 20px;
  transition: all 0.4s ease;
  box-shadow: 0 0 20px rgba(255, 0, 0, 0.3);
  backdrop-filter: blur(10px);
  position: relative;
  overflow: hidden;
}

.battle-card::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: linear-gradient(45deg, transparent, rgba(255, 215, 0, 0.1), transparent);
  transform: rotate(45deg);
  transition: all 0.6s ease;
  opacity: 0;
}

.battle-card:hover::before {
  animation: sweep 1.5s ease-in-out;
}

@keyframes sweep {
  0% { transform: translateX(-100%) rotate(45deg); opacity: 0; }
  50% { opacity: 1; }
  100% { transform: translateX(100%) rotate(45deg); opacity: 0; }
}

.conquest-card {
  border-color: #FFD700;
  box-shadow: 0 0 25px rgba(255, 215, 0, 0.4);
}

.conquest-card:hover {
  box-shadow: 0 10px 50px rgba(255, 215, 0, 0.6);
  border-color: #FFF;
}

/* Efectos de victoria y derrota */
.victory-flames {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, #FFD700, #FF6B6B, #FFD700);
  animation: flicker 2s infinite;
}

.defeat-shadows {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, #444, #666, #444);
  animation: shadow-pulse 3s infinite;
}

.golden-aura {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, #FFD700, #FFF, #FFD700);
  animation: golden-glow 1.5s infinite;
}

.dark-aura {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, #8B0000, #400000, #8B0000);
  animation: dark-pulse 2.5s infinite;
}

@keyframes flicker {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}

@keyframes shadow-pulse {
  0%, 100% { opacity: 0.5; }
  50% { opacity: 0.8; }
}

@keyframes golden-glow {
  0%, 100% { opacity: 0.8; box-shadow: 0 0 20px #FFD700; }
  50% { opacity: 1; box-shadow: 0 0 40px #FFD700; }
}

@keyframes dark-pulse {
  0%, 100% { opacity: 0.6; }
  50% { opacity: 0.9; }
}

.item-card:hover {
  transform: translateY(-8px) scale(1.02);
  box-shadow: 0 15px 50px rgba(255, 0, 0, 0.6);
  border-color: #ff3333;
}

/* Logos épicos */
.battle-logo, .conquest-logo {
  border: 3px solid #ff0000;
  box-shadow: 0 0 20px rgba(255, 0, 0, 0.6);
  transition: all 0.3s ease;
}

.conquest-logo {
  border-color: #FFD700;
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.6);
}

.battle-logo:hover, .conquest-logo:hover {
  transform: scale(1.1) rotate(5deg);
  box-shadow: 0 0 30px rgba(255, 215, 0, 0.8);
}

/* Badges épicos */
.epic-badge {
  padding: 8px 15px;
  border-radius: 25px;
  font-size: 11px;
  font-weight: bold;
  text-align: center;
  position: relative;
  overflow: hidden;
}

.epic-badge.victory {
  background: linear-gradient(45deg, #FFD700, #FFF, #FFD700);
  color: #000;
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.8);
  animation: victory-shine 3s infinite;
}

.epic-badge.defeat {
  background: linear-gradient(45deg, #8B0000, #FF0000, #8B0000);
  color: #FFF;
  box-shadow: 0 0 15px rgba(139, 0, 0, 0.8);
}

.legendary-badge.champion {
  background: linear-gradient(45deg, #FFD700, #FFF, #FFD700, #FF6B6B);
  color: #000;
  box-shadow: 0 0 25px rgba(255, 215, 0, 1);
  animation: champion-glow 2s infinite;
}

.legendary-badge.fallen {
  background: linear-gradient(45deg, #400000, #8B0000, #400000);
  color: #AAA;
  box-shadow: 0 0 15px rgba(64, 0, 0, 0.8);
}

@keyframes victory-shine {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.05); }
}

@keyframes champion-glow {
  0%, 100% { box-shadow: 0 0 25px rgba(255, 215, 0, 1); }
  50% { box-shadow: 0 0 35px rgba(255, 215, 0, 1), 0 0 50px rgba(255, 107, 107, 0.8); }
}

/* Fechas épicas */
.battle-date, .conquest-date {
  font-size: 14px;
  color: rgba(255, 255, 255, 0.8);
  margin-bottom: 15px;
  text-align: center;
  font-weight: bold;
  text-shadow: 0 0 10px rgba(255, 0, 0, 0.5);
}

/* Información del creador épica */
.war-general, .empire-ruler {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 15px;
  padding: 10px;
  background: linear-gradient(145deg, rgba(255, 0, 0, 0.2), rgba(139, 0, 0, 0.2));
  border-radius: 10px;
  border: 2px solid rgba(255, 0, 0, 0.4);
  position: relative;
}

.empire-ruler {
  background: linear-gradient(145deg, rgba(255, 215, 0, 0.2), rgba(255, 140, 0, 0.2));
  border-color: rgba(255, 215, 0, 0.4);
}

.general-emblem, .ruler-seal {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  border: 2px solid #ff0000;
  box-shadow: 0 0 15px rgba(255, 0, 0, 0.6);
}

.ruler-seal {
  border-color: #FFD700;
  box-shadow: 0 0 15px rgba(255, 215, 0, 0.6);
}

/* Botones épicos */
.epic-result-btn {
  background: linear-gradient(145deg, #FF0000, #FF6B6B, #FF0000);
  border: 2px solid #FFD700;
  box-shadow: 0 0 20px rgba(255, 0, 0, 0.6);
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.8);
}

.legendary-result-btn {
  background: linear-gradient(145deg, #FFD700, #FFF, #FFD700);
  color: #000 !important;
  border: 2px solid #FF6B6B;
  box-shadow: 0 0 25px rgba(255, 215, 0, 0.8);
  text-shadow: 0 0 10px rgba(255, 0, 0, 0.8);
}

.epic-result-btn:hover, .legendary-result-btn:hover {
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 5px 35px rgba(255, 215, 0, 0.9);
}

.legendary-result-btn:hover {
  background: linear-gradient(145deg, #FFF, #FFD700, #FFF);
  box-shadow: 0 5px 40px rgba(255, 215, 0, 1);
}

/* Encabezado del elemento */
.item-header {
  display: flex;
  align-items: center;
  gap: 15px;
  margin-bottom: 15px;
}

.item-logo {
  width: 60px;
  height: 60px;
  border-radius: 10px;
  border: 2px solid #ff0000;
  box-shadow: 0 0 15px rgba(255, 0, 0, 0.4);
}

.item-info {
  flex: 1;
}

.item-name {
  margin: 0 0 8px 0;
  font-size: 18px;
  font-weight: bold;
  color: #ffffff;
  text-shadow: 0 0 10px rgba(255, 0, 0, 0.3);
}

/* Badge de resultado */
.result-badge {
  padding: 5px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: bold;
  text-align: center;
  text-shadow: 0 0 10px rgba(0, 0, 0, 0.8);
}

.result-badge.winner {
  background: linear-gradient(45deg, #00ff00, #00cc00);
  color: #ffffff;
  box-shadow: 0 0 15px rgba(0, 255, 0, 0.5);
}

.result-badge.loser {
  background: linear-gradient(45deg, #ff4444, #cc0000);
  color: #ffffff;
  box-shadow: 0 0 15px rgba(255, 68, 68, 0.5);
}

/* Fecha */
.item-date {
  font-size: 14px;
  color: rgba(255, 255, 255, 0.7);
  margin-bottom: 15px;
  text-align: center;
}

/* Información del creador */
.creator-info {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 15px;
  padding: 8px;
  background: rgba(255, 0, 0, 0.1);
  border-radius: 8px;
  border: 1px solid rgba(255, 0, 0, 0.3);
}

.creator-logo {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  border: 1px solid #ff0000;
}

.creator-name {
  font-size: 12px;
  color: rgba(255, 255, 255, 0.8);
}

/* Botón de resultado */
.result-button {
  width: 100%;
  padding: 12px;
  background: linear-gradient(145deg, #ff0000, #cc0000);
  border: none;
  border-radius: 8px;
  color: #ffffff;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 0 15px rgba(255, 0, 0, 0.4);
  text-shadow: 0 0 10px rgba(255, 255, 255, 0.3);
}

.result-button:hover {
  background: linear-gradient(145deg, #ff3333, #ff0000);
  box-shadow: 0 0 25px rgba(255, 0, 0, 0.6);
  transform: translateY(-2px);
}

.result-button:active {
  transform: translateY(0);
}

/* Responsive */
@media (max-width: 768px) {
  .items-grid {
    grid-template-columns: 1fr;
    gap: 20px;
  }
  
  .tab {
    padding: 12px 25px;
    font-size: 16px;
  }
  
  .section-title {
    font-size: 20px;
  }
}
</style>