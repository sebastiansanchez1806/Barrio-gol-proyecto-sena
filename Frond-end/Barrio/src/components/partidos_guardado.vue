<template>
  <div class="lightning-container">
    <div class="lightning-bg">
      <div class="lightning-bolt lightning-1"></div>
      <div class="lightning-bolt lightning-2"></div>
      <div class="lightning-bolt lightning-3"></div>
      <div class="lightning-bolt lightning-4"></div>
    </div>
    
    <div class="particles">
      <div class="particle" v-for="n in 15" :key="n"></div>
    </div>
    
    <router-link class="back-btn-container fixed-back-btn" to="equipos">
      <button @click="goBack" class="btn-back">
        <span class="btn-text">VOLVER</span>
        <div class="btn-lightning"></div>
      </button>
    </router-link>
    
    <div class="main-content">
      <h1 class="neon-title">
        <span class="neon-text">PARTIDOS EN PROCESO</span>
        <div class="title-glow"></div>
      </h1>

      <div class="tournaments-container">
        
        <div class="search-section">
          <div class="search-container">
            <div class="search-wrapper">
              <input 
                v-model="searchQuery" 
                type="text" 
                :placeholder="searchPlaceholder" 
                class="search-input"
              />
              <div class="search-glow"></div>
            </div>
            <select v-model="searchByField" class="search-select">
              <option value="all">Buscar por: Todo (Nombre, ID, Torneo, Ubicación, Creador)</option>
              <option value="nameIdTournament">Nombre, ID de Partido o ID de Torneo</option>
              <option value="location">Ubicación</option>
              <option value="creator">Creador</option>
            </select>
          </div>
        </div>

        <div class="section joined-section">
          <div class="section-header">
            <h2 class="section-title">
              <span class="title-spark"></span>
              PARTIDOS DEL EQUIPO
              <span class="title-spark"></span>
            </h2>
          </div>

          <div class="card-container">
            <p v-if="joinedItems.length === 0 && !isLoading && searchQuery === ''" class="no-results-message">
              <span class="no-results-icon">⚡</span>
              No hay partidos activos para tu equipo.
            </p>
             <p v-if="filteredJoinedItems.length === 0 && joinedItems.length > 0 && searchQuery !== ''" class="no-results-message">
              <span class="no-results-icon">⚡</span>
              No hay partidos que coincidan con la búsqueda.
            </p>

            <transition-group name="card-fade" tag="div" class="card-grid">
              <div 
                v-for="item in filteredJoinedItems" 
                :key="item.id" 
                class="match-card"
              >
                <div class="card-glow"></div>
                <div class="card-border"></div>
                
                <div class="card-header">
                  <div class="header-lightning"></div>
                </div>

                <div class="card-content">
                  <div v-if="item.logo" class="card-logo-container">
                    <div class="logo-glow"></div>
                    <img :src="item.logo" alt="Logo" class="card-logo" />
                  </div>
                  <div v-else class="card-no-logo">
                    <div class="no-logo-icon">⚽</div>
                  </div>

                  <h3 class="card-title">
                    <span class="match-id-tag">#{{ item.id }}</span>
                    <span v-html="highlightText(item.name)"></span>
                  </h3>
                  
                  <div class="match-details">
                    <div class="detail-item">
                      <span class="detail-icon">🕒</span>
                      <span class="detail-text">
                        {{ formatDateTime(item.rawDia, item.rawHora).formattedDate }} 
                        <span class="text-gray-500 font-normal">|</span> 
                        {{ formatDateTime(item.rawDia, item.rawHora).formattedTime }}
                      </span>
                    </div>

                    <div class="detail-item">
                      <span class="detail-icon">📍</span>
                      <span class="detail-text">Ubicación: 
                        <span class="font-bold" v-html="highlightLocation(item.lugar)"></span>
                      </span>
                    </div>

                    <div class="detail-item">
                      <span class="detail-icon">💰</span>
                      <span class="detail-text">Apuesta: 
                        <span class="font-bold text-green-400">$ {{ formatNumber(item.apuesta) }}</span>
                      </span>
                    </div>
                    
                    <div class="detail-item creator-detail" v-if="item.creador && item.creador.nombre">
                      <span class="detail-icon">👤</span>
                      <span class="detail-text creator-info">
                        Creador:
                        <img 
                          :src="item.creador.logoUrl" 
                          :alt="item.creador.nombre" 
                          class="creator-logo"
                        />
                        <span class="font-bold creator-name" v-html="highlightCreator(item.creador.nombre)"></span>
                      </span>
                    </div>
                  </div>
                </div>

                <div class="card-actions">
                  <button @click="viewItem(item)" class="btn-view">
                    <span class="btn-text">VER PARTIDO</span>
                    <div class="btn-glow"></div>
                  </button>
                </div>
              </div>
            </transition-group>
            
            <div v-if="isLoading" class="loading-indicator">
                <div class="loader-spinner">🌀</div> 
                <p class="loading-text">Cargando más partidos...</p>
            </div>
            
            <p v-if="!hasMore && !isLoading && joinedItems.length > 0 && searchQuery.trim() === ''" class="end-of-list-message">
                <span class="end-icon">✨</span> Has llegado al final de la lista.
            </p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import { useUsuarios } from '@/stores/usuario';

export default {
  data() {
    return {
      searchQuery: '',
      searchType: '', 
      searchByField: 'all', 
      joinedItems: [],
      currentPage: 0,     
      pageSize: 10,       
      isLoading: false,   
      hasMore: true,      
    };
  },
  computed: {
    searchPlaceholder() {
        switch (this.searchByField) {
            case 'location':
                return 'Buscar por ubicación...';
            case 'creator':
                return 'Buscar por nombre de creador...';
            default:
                return 'Buscar por nombre, ID de partido, ID de torneo, ubicación o creador...';
        }
    },
    filteredJoinedItems() {
      const query = this.searchQuery.toLowerCase().trim();
      if (!query) {
        return this.joinedItems;
      }
      
      return this.joinedItems.filter(item => {
        const nameIdTournamentMatches = 
            item.name.toLowerCase().includes(query) ||
            String(item.id).toLowerCase().includes(query) ||
            (item.tournamentId ? String(item.tournamentId).toLowerCase().includes(query) : false);

        const locationMatches = item.lugar && item.lugar.toLowerCase().includes(query);
        const creatorMatches = item.creador && item.creador.nombre && item.creador.nombre.toLowerCase().includes(query);
        
        switch (this.searchByField) {
            case 'location':
                return locationMatches;
            case 'creator':
                return creatorMatches;
            case 'nameIdTournament':
                return nameIdTournamentMatches;
            case 'all':
            default:
                return nameIdTournamentMatches || locationMatches || creatorMatches;
        }
      });
    },
  },
  watch: {
    searchQuery(newQuery) {
        if (newQuery.trim() !== '') {
            this.hasMore = false; 
        } else {
            this.resetPaginationAndFetch();
        }
    },
    searchByField() {
        if (this.searchQuery.trim() === '') {
            this.resetPaginationAndFetch();
        }
    }
  },
  methods: {
    formatNumber(value) {
        if (value === null || value === undefined) return 'N/A';
        return parseFloat(value).toLocaleString('es-ES');
    },

    formatDateTime(dateStr, timeStr) {
        if (!dateStr || !timeStr) {
            return { formattedDate: 'Fecha: N/A', formattedTime: 'Hora: N/A' };
        }
        try {
            const dateTimeString = `${dateStr}T${timeStr}`;
            const date = new Date(dateTimeString);
            if (isNaN(date.getTime())) {
                return { formattedDate: `Fecha: ${dateStr}`, formattedTime: `Hora: ${timeStr}` };
            }
            const formattedDate = date.toLocaleDateString('es-ES', {
                day: '2-digit', month: '2-digit', year: 'numeric'
            });
            const formattedTime = date.toLocaleTimeString('es-ES', {
                hour: '2-digit', minute: '2-digit', hour12: false 
            });
            return { formattedDate: `Fecha: ${formattedDate}`, formattedTime: `Hora: ${formattedTime}` };
        } catch (e) {
            console.error('Error formatting date/time:', e);
            return { formattedDate: `Fecha: ${dateStr}`, formattedTime: `Hora: ${timeStr}` };
        }
    },

    async fetchPartidos(page = 1) {
      if (this.isLoading || !this.hasMore) return; 
      if (this.searchQuery.trim() !== '') return; 

      this.isLoading = true; 
      const movistore = useUsuarios();
      const team_Id = movistore.usuario.equipo_tiene;

      if (!team_Id) {
        console.warn('No hay ID de equipo en la store');
        this.isLoading = false;
        return;
      }

      const skip = (page - 1) * this.pageSize;
      const limit = this.pageSize;

      try {
        const response = await axios.get(`http://localhost:8000/partidos/activos/${team_Id}`, {
            params: {
                skip: skip,
                limit: limit
            }
        });

        const newItems = response.data.map(p => {
            let creadorInfo = null;
            if (p.creador && p.creador.nombre) {
                creadorInfo = {
                    nombre: p.creador.nombre,
                    logoUrl: p.creador.imagen ? `http://127.0.0.1:8000/${p.creador.imagen}` : null,
                };
            }

            return {
                id: p.id_Partido, 
                name: p.name,
                tournamentId: p.id_Torneo || 'N/A', 
                lugar: p.lugar,
                apuesta: p.apuesta,
                rawHora: p.hora, 
                rawDia: p.dia, 
                logo: p.logomatch ? `http://127.0.0.1:8000/${p.logomatch}` : null,
                creador: creadorInfo, 
                type: 'partido',
            }
        });

        this.joinedItems = [...this.joinedItems, ...newItems];

        if (newItems.length < limit) {
            this.hasMore = false; 
        }
        this.currentPage = page; 

      } catch (error) {
        if (error.response && error.response.status === 404 && skip === 0) {
             this.joinedItems = [];
             this.hasMore = false;
        } else {
             console.error('Error al obtener partidos:', error);
        }
      } finally {
        this.isLoading = false; 
      }
    },
    
    handleScroll() {
        const bottomOfWindow = document.documentElement.scrollTop + window.innerHeight >= document.documentElement.offsetHeight - 200; 
        
        if (bottomOfWindow && !this.isLoading && this.hasMore && this.searchQuery.trim() === '') {
            this.fetchPartidos(this.currentPage + 1);
        }
    },
    
    resetPaginationAndFetch() {
        this.joinedItems = [];
        this.currentPage = 0;
        this.hasMore = true;
        this.fetchPartidos(1);
    },

    viewItem(item) {
      this.$router.push({ name: 'resultados_partidos', params: { id: item.id } });
    },
    goBack() {
      console.log('Volviendo a la pantalla anterior');
    },
    
    highlightText(text) {
        return this.highlight(text);
    },
    highlightLocation(text) {
        if (this.searchByField === 'location' || this.searchByField === 'all') {
            return this.highlight(text);
        }
        return text;
    },
    highlightCreator(text) {
        if (this.searchByField === 'creator' || this.searchByField === 'all') {
            return this.highlight(text);
        }
        return text;
    },
    highlight(text) {
      if (!this.searchQuery || !text) return text;
      const query = this.searchQuery.trim();
      if (!query) return text;

      const escapedQuery = query.replace(/[-\/\\^$*+?.()|[\]{}]/g, '\\$&');
      const regex = new RegExp(`(${escapedQuery})`, 'gi');
      return text.replace(regex, '<mark class="highlight-neon">$1</mark>');
    },
  },
  mounted() {
    this.fetchPartidos(1); 
    document.body.style.background = "linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%)";
    
    window.addEventListener('scroll', this.handleScroll);
  },
  unmounted() {
    document.body.style.background = "";
    
    window.removeEventListener('scroll', this.handleScroll);
  }
};
</script>


<style scoped>
.lightning-container {
    min-height: 100vh;
    background-color: #0a0a0a;
    background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
    position: relative;
    overflow: hidden; 
    padding: 30px; 
}

.creator-detail {
    border-left: 3px solid #ffcc00;
    padding-left: 0.5rem; 
}

.creator-info {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    font-weight: 500;
}

.creator-logo {
    width: 24px;
    height: 24px;
    object-fit: cover;
    border-radius: 50%;
    border: 1px solid #ffcc00;
    box-shadow: 0 0 5px rgba(255, 204, 0, 0.5);
}

.creator-name {
    font-size: 0.95rem;
    color: #ffcc00;
}

.lightning-bg {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    z-index: 0; 
    opacity: 0.3;
    pointer-events: none;
}

.lightning-bolt {
    position: absolute;
    width: 1.5px; 
    height: 100%;
    background: linear-gradient(to bottom, transparent, #00d4ff, transparent);
    animation: lightning-flash 3s infinite;
    will-change: transform, opacity;
}

.lightning-1 { left: 10%; animation-delay: 0s; }
.lightning-2 { left: 30%; animation-delay: 1s; }
.lightning-3 { left: 60%; animation-delay: 2s; }
.lightning-4 { left: 85%; animation-delay: 0.5s; }

@keyframes lightning-flash {
    0%, 90% { 
        opacity: 0; 
        transform: scaleY(0.1) translateY(50%); 
    }
    5%, 10% { 
        opacity: 1; 
        transform: scaleY(1) translateY(0); 
    }
    15%, 85% { 
        opacity: 0.3; 
        transform: scaleY(0.8) translateY(10%); 
    }
}

.particles {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    z-index: 1;
    pointer-events: none;
}

.particle {
    position: absolute;
    width: 3px;
    height: 3px;
    background: #00d4ff;
    border-radius: 50%;
    animation: float 6s infinite ease-in-out;
    will-change: transform, opacity;
    box-shadow: 0 0 5px #00d4ff;
}

@keyframes float {
    0%, 100% { 
        transform: translateY(0) translateX(0); 
        opacity: 0; 
    }
    50% { 
        transform: translateY(-50px) translateX(20px); 
        opacity: 1; 
    }
}

.main-content {
    position: relative;
    z-index: 2;
    max-width: 1400px; 
    margin: 0 auto;
}

.neon-title {
    text-align: center;
    margin-bottom: 3.5rem; 
    position: relative;
}

.neon-text {
    font-size: 3.8rem; 
    font-weight: 900;
    color: #ffffff;
    text-shadow: 
        0 0 7px #00d4ff,
        0 0 15px #00d4ff,
        0 0 25px #00d4ff,
        0 0 35px #00a8cc,
        0 0 50px #00a8cc,
        0 0 60px #00a8cc;
    animation: neon-flicker 2s infinite alternate;
    letter-spacing: 0.15em;
    position: relative;
    z-index: 2;
    user-select: none;
}

.title-glow {
    position: absolute;
    top: 0;
    left: 50%;
    transform: translateX(-50%);
    width: 100%;
    height: 100%;
    background: radial-gradient(ellipse at center, rgba(0, 212, 255, 0.3) 0%, transparent 70%);
    z-index: 1;
    pointer-events: none;
}

@keyframes neon-flicker {
    0%, 19%, 21%, 23%, 25%, 54%, 56%, 100% {
        text-shadow: 
            0 0 7px #00d4ff,
            0 0 15px #00d4ff,
            0 0 25px #00d4ff,
            0 0 35px #00a8cc,
            0 0 50px #00a8cc,
            0 0 60px #00a8cc;
    }
    20%, 24%, 55% {
        text-shadow: 
            0 0 2px #00d4ff,
            0 0 5px #00d4ff,
            0 0 10px #00d4ff,
            0 0 15px #00a8cc;
    }
}

.search-section {
    display: flex;
    justify-content: flex-start;
    align-items: center;
    margin-bottom: 2.5rem;
    gap: 2rem;
}

.search-container {
    display: flex;
    gap: 15px;
    flex-wrap: wrap;
    align-items: center;
    flex: 1;
    max-width: 800px;
}

.search-wrapper {
    flex-grow: 1;
    min-width: 200px;
    position: relative;
}

.search-input {
    width: 100%;
    padding: 15px 25px;
    background: rgba(0, 0, 0, 0.8);
    border: 2px solid #00d4ff;
    border-radius: 30px; 
    color: #ffffff;
    font-size: 1.1rem;
    outline: none;
    transition: all 0.3s ease;
    box-shadow: 
        0 0 10px rgba(0, 212, 255, 0.4),
        inset 0 0 15px rgba(0, 212, 255, 0.15);
    min-height: 52px;
}

.search-input:focus {
    border-color: #ffffff;
    box-shadow: 
        0 0 25px rgba(0, 212, 255, 0.7),
        inset 0 0 25px rgba(0, 212, 255, 0.3);
    transform: scale(1.01); 
}

.search-input::placeholder {
    color: rgba(255, 255, 255, 0.7);
}

.search-select {
    padding: 10px 15px;
    border: 2px solid #00d4ff;
    background-color: #0d0d26;
    color: #00d4ff;
    border-radius: 30px;
    font-size: 1em;
    cursor: pointer;
    box-shadow: 0 0 10px rgba(0, 212, 255, 0.5);
    transition: all 0.3s ease;
    -webkit-appearance: none; 
    -moz-appearance: none; 
    appearance: none; 
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%2300d4ff'%3E%3Cpath d='M7 10l5 5 5-5z'/%3E%3C/svg%3E");
    background-repeat: no-repeat;
    background-position: right 15px center;
    background-size: 18px;
    min-height: 52px; 
    flex-shrink: 0;
    min-width: 250px; 
}

.back-btn-container {
    flex-shrink: 0;
}

.fixed-back-btn {
    position: fixed;
    top: 20px;
    right: 20px;
    z-index: 1000;
    text-decoration: none;
}

.btn-back {
    padding: 14px 35px; 
    background: linear-gradient(45deg, #1a1a2e, #16213e);
    border: 2px solid #00d4ff;
    border-radius: 30px;
    color: #00d4ff;
    font-size: 1.05rem;
    font-weight: 700;
    cursor: pointer;
    position: relative;
    overflow: hidden;
    transition: all 0.3s ease;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    box-shadow: 0 0 10px rgba(0, 212, 255, 0.3);
    min-height: 52px;
}

.btn-back:hover {
    transform: translateY(-3px);
    background: linear-gradient(45deg, #00a8cc, #00d4ff);
    color: #ffffff;
    box-shadow: 
        0 0 25px rgba(0, 212, 255, 0.7),
        0 10px 30px rgba(0, 0, 0, 0.4);
}

.btn-lightning {
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.5), transparent);
    transition: left 0.5s ease;
}

.btn-back:hover .btn-lightning {
    left: 100%;
}

.joined-section {
    background: rgba(0, 0, 0, 0.5); 
    border-radius: 25px; 
    padding: 2.5rem;
    border: 2px solid rgba(0, 212, 255, 0.5);
    backdrop-filter: blur(15px); 
    box-shadow: inset 0 0 20px rgba(0, 212, 255, 0.1);
    position: relative; 
    z-index: 2;
}

.section-header {
    text-align: center;
    margin-bottom: 2.5rem;
}

.section-title {
    font-size: 2.2rem;
    color: #ffffff;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    position: relative;
    display: inline-flex;
    align-items: center;
    gap: 1.5rem;
    text-shadow: 0 0 10px rgba(0, 212, 255, 0.5);
}

.title-spark {
    width: 30px; 
    height: 3px; 
    background: linear-gradient(90deg, transparent, #00d4ff, transparent);
    animation: spark-move 2s infinite alternate;
}

@keyframes spark-move {
    0%, 100% { transform: scaleX(0.5); opacity: 0.5; }
    50% { transform: scaleX(1); opacity: 1; }
}

.card-container {
    display: block;
    width: 100%;
}

.card-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(350px, 1fr)); 
    gap: 3.5rem 3rem; 
    margin-top: 3rem;
    width: 100%;
}

.match-card {
    background: linear-gradient(145deg, rgba(26, 26, 46, 0.9), rgba(22, 33, 62, 0.9));
    border-radius: 25px;
    padding: 2rem;
    position: relative;
    overflow: hidden;
    transition: all 0.4s cubic-bezier(0.25, 0.8, 0.25, 1); 
    border: 2px solid rgba(0, 212, 255, 0.4);
    backdrop-filter: blur(10px);
}

.match-card:hover {
    transform: translateY(-10px) scale(1.02);
    box-shadow: 
        0 15px 30px rgba(0, 0, 0, 0.5),
        0 0 35px rgba(0, 212, 255, 0.8);
}

.card-glow, .card-border {
    display: none; 
}

.card-logo-container {
    text-align: center;
    margin-bottom: 1rem;
    position: relative;
}

.card-logo {
    width: 60px;
    height: 60px;
    object-fit: cover;
    border-radius: 50%;
    border: 2px solid #00d4ff;
    position: relative;
    z-index: 2;
}

.card-no-logo {
    text-align: center;
    margin-bottom: 1rem;
}

.no-logo-icon {
    font-size: 3rem;
    color: #00d4ff;
    filter: drop-shadow(0 0 10px rgba(0, 212, 255, 0.5));
}

.card-title {
    color: #ffffff;
    font-size: 1.5rem;
    font-weight: 700;
    text-align: center;
    margin-bottom: 1.5rem;
    text-shadow: 0 0 15px rgba(0, 212, 255, 0.5);
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.2rem;
}

.match-id-tag {
    font-size: 1rem;
    color: #00d4ff;
    font-weight: 600;
    padding: 3px 10px;
    border: 1px solid #00d4ff;
    border-radius: 20px;
    background: rgba(0, 212, 255, 0.1);
}

.match-details {
    display: grid;
    gap: 1rem;
    margin-bottom: 1.5rem;
}

.detail-item {
    display: flex;
    align-items: flex-start;
    gap: 0.8rem;
    color: #e0f7fa;
    font-size: 0.95rem;
    padding: 0.7rem;
    background: rgba(0, 0, 0, 0.4);
    border-radius: 15px;
    border-left: 4px solid #00d4ff;
    transition: background 0.3s ease;
}

.detail-item:hover {
    background: rgba(0, 212, 255, 0.1);
}

.detail-icon {
    font-size: 1.2rem;
    color: #00d4ff;
    filter: drop-shadow(0 0 5px rgba(0, 212, 255, 0.5));
    flex-shrink: 0;
}

.detail-text .font-bold {
    color: #00d4ff !important; 
    font-weight: 700;
    text-shadow: 0 0 5px rgba(0, 212, 255, 0.4);
}

.text-gray-500 {
    color: rgba(255, 255, 255, 0.7) !important;
}

.text-green-400 {
    color: #48bb78 !important; 
    text-shadow: 0 0 5px rgba(72, 187, 120, 0.5);
}

.card-actions {
    text-align: center;
}

.btn-view {
    width: 100%;
    padding: 14px 30px;
    background: linear-gradient(45deg, #00d4ff, #0099cc);
    border: none;
    border-radius: 30px;
    color: #ffffff;
    font-size: 1.05rem;
    font-weight: 700;
    cursor: pointer;
    position: relative;
    overflow: hidden;
    transition: all 0.3s ease;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    box-shadow: 0 6px 20px rgba(0, 212, 255, 0.4);
}

.btn-view:hover {
    transform: scale(1.02);
    box-shadow: 0 10px 30px rgba(0, 212, 255, 0.7);
}

.btn-view:hover .btn-lightning {
    left: 100%;
}

.no-results-message {
    color: #00d4ff;
    font-size: 1.2rem;
    padding: 20px;
    text-align: center;
    font-weight: 600;
    text-shadow: 0 0 10px rgba(0, 212, 255, 0.5);
    grid-column: 1 / -1;
    width: 100%;
}

.no-results-icon {
    margin-right: 10px;
}

.highlight-neon {
    background-color: rgba(255, 255, 0, 0.5);
    color: #1a1a2e;
    padding: 2px 4px;
    border-radius: 3px;
    box-shadow: 0 0 5px rgba(255, 255, 0, 0.8);
    font-weight: bold;
}

.card-fade-enter-active,
.card-fade-leave-active {
    transition: all 0.5s ease;
}

.card-fade-leave-active {
    position: absolute;
    width: 100%;
}

.card-fade-enter-from {
    opacity: 0;
    transform: translateY(30px) scale(0.9);
}

.card-fade-leave-to {
    opacity: 0;
    transform: translateY(-30px) scale(0.9);
}

.loading-indicator {
    text-align: center;
    padding: 40px 20px;
    font-size: 1.2em;
    color: #00d4ff;
    grid-column: 1 / -1;
    width: 100%;
}

.loader-spinner {
    font-size: 2.5em;
    animation: spin 1s linear infinite;
    display: inline-block;
    margin-bottom: 15px;
}

@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

.loading-text {
    font-size: 1.1rem;
    text-shadow: 0 0 10px rgba(0, 212, 255, 0.5);
    margin-top: 10px;
}

.end-of-list-message {
    text-align: center;
    padding: 40px 20px;
    color: #00d4ff;
    font-size: 1.2rem;
    font-weight: 600;
    text-shadow: 0 0 10px rgba(0, 212, 255, 0.5);
    grid-column: 1 / -1;
    width: 100%;
    background: rgba(0, 212, 255, 0.05);
    border-radius: 15px;
    border: 2px dashed rgba(0, 212, 255, 0.3);
    margin-top: 20px;
}

.end-icon {
    font-size: 1.5rem;
    margin-right: 10px;
    display: inline-block;
    animation: sparkle 2s infinite;
}

@keyframes sparkle {
    0%, 100% { 
        opacity: 1;
        transform: scale(1);
    }
    50% { 
        opacity: 0.6;
        transform: scale(1.2);
    }
}

@media (max-width: 1024px) {
    .card-grid {
        grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    }
}

@media (max-width: 768px) {
    .lightning-container {
        padding: 20px; 
    }
    
    .fixed-back-btn {
        top: 10px;
        right: 10px;
    }
    
    .neon-text {
        font-size: 2.8rem; 
        letter-spacing: 0.1em;
    }
    
    .search-section {
        flex-direction: column; 
        gap: 1.5rem;
        margin-bottom: 2rem;
    }

    .search-container {
        flex-direction: column; 
        width: 100%;
        max-width: 100%;
    }

    .search-wrapper, .search-select {
        width: 100%;
        min-width: 100%;
    }

    .search-input {
        padding: 12px 20px; 
        font-size: 1rem;
        min-height: 44px;
    }
    
    .search-select {
        min-height: 44px;
    }
    
    .btn-back {
        padding: 12px 20px;
        min-height: 44px;
        font-size: 0.9rem;
    }
    
    .joined-section {
        padding: 1.5rem;
    }
    
    .section-title {
        font-size: 1.8rem;
        gap: 0.8rem;
    }

    .card-grid {
        grid-template-columns: 1fr;
        gap: 2.5rem 0; 
        margin-top: 2rem;
    }
    
    .match-card {
        padding: 1.5rem;
    }
    
    .card-title {
        font-size: 1.3rem;
    }
    
    .detail-item {
        font-size: 0.9rem;
    }
}

@media (max-width: 480px) {
    .lightning-container {
        padding: 10px;
    }

    .fixed-back-btn {
        top: 10px;
        right: 10px;
    }

    .neon-text {
        font-size: 2rem;
    }
    
    .search-input, .search-select {
        font-size: 0.9rem;
        padding: 10px 15px;
        min-height: 40px;
    }
    
    .btn-back {
        padding: 10px 15px;
        font-size: 0.85rem;
        min-height: 40px;
    }

    .section-title {
        font-size: 1.4rem;
        text-align: center;
        display: block; 
    }

    .title-spark {
        display: none; 
    }
    
    .match-card {
        border-radius: 15px;
        padding: 1rem;
    }

    .card-title {
        font-size: 1.2rem;
    }
    
    .match-details {
        gap: 0.6rem;
    }

    .creator-name {
        font-size: 0.9rem;
    }
    
    .end-of-list-message {
        font-size: 1rem;
        padding: 30px 15px;
    }
}
</style>