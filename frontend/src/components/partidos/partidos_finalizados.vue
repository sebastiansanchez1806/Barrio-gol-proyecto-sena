<template>
  <div class="partidos-finalizados-container">
    <div class="creator-badge">
      <div class="creator-logo-placeholder">
        <i class="fas fa-trophy"></i>
      </div>
      <span class="creator-name">Arena Classic</span>
    </div>

    <div class="fixed-controls-classic">
      <button @click="goBack" class="back-button-classic">
        <div class="back-button-glow"></div>
        <i class="fas fa-chevron-left"></i>
        <span>Volver a Torneos</span>
        <div class="back-button-particles"></div>
      </button>

      <div class="controls-container-classic">
        <div class="search-wrapper">
          <i class="fas fa-search search-icon"></i>
          <input
            v-model="busqueda"
            type="text"
            placeholder="Buscar equipo o partido..."
            class="input-classic"
          />
        </div>

        <button
          @click="mostrarFiltroFecha = !mostrarFiltroFecha"
          class="filter-button-classic"
        >
          <i class="fas fa-calendar-alt"></i>
          <span>Filtrar por Fecha</span>
          <i
            class="fas fa-chevron-down"
            :class="{ 'rotated': mostrarFiltroFecha }"
          ></i>
        </button>

        <div v-if="mostrarFiltroFecha" class="date-filter-group-classic">
          <select v-model="busquedaDia" class="input-classic date-select-classic">
            <option value="">Día</option>
            <option v-for="n in 31" :key="'day-' + n" :value="n">
              {{ n < 10 ? '0' + n : n }}
            </option>
          </select>

          <select
            v-model="busquedaMes"
            class="input-classic date-select-classic"
          >
            <option value="">Mes</option>
            <option
              v-for="(mes, index) in meses"
              :key="'month-' + (index + 1)"
              :value="index + 1"
            >
              {{ mes }}
            </option>
          </select>

          <select
            v-model="busquedaAño"
            class="input-classic date-select-classic"
          >
            <option value="">Año</option>
            <option
              v-for="n in 5"
              :key="'year-' + (new Date().getFullYear() - (5 - n))"
              :value="new Date().getFullYear() - (5 - n)"
            >
              {{ new Date().getFullYear() - (5 - n) }}
            </option>
          </select>

          <button @click="limpiarFiltroFecha" class="clear-filter-button">
            <i class="fas fa-times-circle"></i>
            <span>Limpiar</span>
          </button>
        </div>
        <div v-if="isFiltering && tieneMas && !cargando" class="filter-warning">
          <span>Nota: El scroll infinito está desactivado mientras filtras.</span>
        </div>
      </div>
    </div>
<<<<<<< HEAD:Frond-end/Barrio/src/components/partidos_finalizados.vue

    <h1 class="title-classic">
      <span class="title-main">Historial de Partidos</span>
      <span class="title-sub">Finalizados</span>
    </h1>

    <div class="match-grid-classic">
      <div
        v-for="partido in partidosFiltrados"
        :key="partido.id_partido"
        @click="verResultado(partido.id_partido)"
        class="battle-screen-card"
      >
        <div class="card-glow"></div>

        <div class="screen-header">
          <div class="tournament-info">
            <div class="match-title-with-logo">
              <img
                v-if="partido.logomatch"
                :src="getImagenUrl(partido.logomatch)"
                alt="Logo del Partido"
                class="logomatch-logo"
              />
              <h3 class="screen-tournament-name">{{ partido.nombre_partido }}</h3>
            </div>
            <div class="status-indicator">
              <i class="fas fa-trophy"></i>
              <span>FINALIZADO</span>
            </div>
          </div>
        </div>

        <div class="screen-teams-display">
          <div class="screen-team-unit">
            <div
              class="team-frame"
              :class="{ 'winner-frame': !partido.empate, 'draw-frame': partido.empate }"
            >
              <img
                v-if="partido.ganador?.logo"
                :src="getImagenUrl(partido.ganador.logo)"
                :alt="partido.ganador.nombre"
                class="screen-team-logo"
              />
              <div v-else class="team-logo-placeholder">
                <i class="fas fa-users"></i>
              </div>
              <div class="winner-crown" v-if="!partido.empate">
                <i class="fas fa-crown"></i>
              </div>
            </div>
            <span
              class="screen-team-name"
              :class="{ 'winner-name': !partido.empate, 'draw-name': partido.empate }"
            >
              {{ partido.ganador?.nombre ?? 'Equipo Desconocido' }}
              <span
                v-if="partido.ganador?.id === usuarioStore.usuario.equipo_tiene"
                class="your-team-badge"
                >(Tu equipo)</span
              >
            </span>
          </div>

          <div class="vs-section">
            <span class="screen-vs-separator">VS</span>
            <div class="vs-line"></div>
          </div>

          <div class="screen-team-unit">
            <div
              class="team-frame"
              :class="{ 'loser-frame': !partido.empate, 'draw-frame': partido.empate }"
            >
              <img
                v-if="partido.perdedor?.logo"
                :src="getImagenUrl(partido.perdedor.logo)"
                :alt="partido.perdedor.nombre"
                class="screen-team-logo"
              />
              <div v-else class="team-logo-placeholder">
                <i class="fas fa-users"></i>
              </div>
            </div>
            <span
              class="screen-team-name"
              :class="{ 'loser-name': !partido.empate, 'draw-name': partido.empate }"
            >
              {{ partido.perdedor?.nombre ?? 'Equipo Desconocido' }}
              <span
                v-if="partido.perdedor?.id === usuarioStore.usuario.equipo_tiene"
                class="your-team-badge"
                >(Tu equipo)</span
              >
            </span>
          </div>
        </div>

        <div class="match-info">
          <p class="screen-battle-date">
            <i class="fas fa-calendar"></i>
            <span>{{ formatFecha(partido.dia) }}</span>
          </p>
          <div class="winner-announcement">
            <i class="fas fa-medal"></i>
            <span>Resultado:
              <strong v-if="partido.empate">Empate</strong>
              <strong v-else>Ganador - {{ partido.ganador?.nombre ?? 'Desconocido' }} </strong>
            </span>
          </div>

          <div class="creator-info">
            <div v-if="partido.creador?.logo" class="creator-avatar-wrapper">
              <img
                :src="getImagenUrl(partido.creador.logo)"
                alt="Creador"
                class="creator-avatar"
              />
            </div>
            <div v-else class="creator-avatar-placeholder">
              <i class="fas fa-user"></i>
            </div>
            <span>Organizado por: {{ partido.creador?.nombre ?? 'Desconocido' }}
              <span
                v-if="partido.creador?.documento === usuarioStore.usuario.documento"
                class="your-creator-badge"
                >(Tú)</span
              >
            </span>
          </div>
        </div>

        <div class="click-hint">
          <i class="fas fa-mouse-pointer"></i>
          <span>Click para ver detalles</span>
        </div>
      </div>

      <div
        v-if="partidosFiltrados.length === 0 && !cargando"
        class="no-matches-message-classic"
      >
        <div class="no-matches-icon">
          <i class="fas fa-search"></i>
        </div>
        <h3>No se encontraron partidos</h3>
        <p>
            {{ busqueda || busquedaDia || busquedaMes || busquedaAño
                ? 'Ajusta los filtros o limpia la búsqueda.' 
                : '¡La acción te espera en futuros torneos!' 
            }}
        </p>
      </div>
    </div>
    
    <div v-if="cargando" class="loading-spinner">
      <i class="fas fa-spinner fa-spin"></i> Cargando más partidos...
    </div>
    <div v-if="!tieneMas && partidos.length > 0 && partidosFiltrados.length > 0" class="end-of-list-message-classic">
      ✅ Has llegado al final del historial de partidos.
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import { useRouter } from 'vue-router';
import { useUsuarios } from '@/stores/usuario';
import { debounce } from 'lodash'; // ✅ IMPORTANTE: ¡ASEGÚRATE DE INSTALAR LODASH!

export default {
  name: 'PartidosFinalizados', 
  setup() {
    const router = useRouter();
    // Renombrar la variable local para acceder a las propiedades del store
    const usuarioStore = useUsuarios();

    // Exponer solo las variables/métodos necesarios del setup, si es que planeas usarlos en data/methods/computed
    return { router, usuarioStore }; 
  },
  data() {
    return {
      busqueda: "",
      busquedaDia: "",
      busquedaMes: "",
      busquedaAño: "",
      partidos: [],
      mostrarFiltroFecha: false,
      meses: ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"],

      // Estado de Paginación para Scroll Infinito
      skip: 0,
      limit: 10,
      tieneMas: true,
      cargando: false,
    };
  },
  computed: {
    isFiltering() {
        return this.busqueda || this.busquedaDia || this.busquedaMes || this.busquedaAño;
=======
  </template>
  
  <script>
  import axios from 'axios';
  import { useRouter } from 'vue-router';
  import Headerapp from '../layout/Headerapp.vue';
  import headermobile from '../layout/headermobile.vue';
  
  export default {
    components: {
      Headerapp,
      headermobile
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/partidos/partidos_finalizados.vue
    },
    partidosFiltrados() {
        const busquedaLower = this.busqueda.toLowerCase();

        if (!this.partidos || this.partidos.length === 0) {
            return [];
        }
        
        // El filtrado principal se aplica aquí sobre los datos ya cargados
        return this.partidos.filter(partido => {
            const nombreGanador = partido.ganador?.nombre?.toLowerCase() ?? '';
            const nombrePerdedor = partido.perdedor?.nombre?.toLowerCase() ?? '';
            const nombrePartido = partido.nombre_partido?.toLowerCase() ?? '';

            // Filtro por texto
            const coincideBusqueda =
                nombreGanador.includes(busquedaLower) ||
                nombrePerdedor.includes(busquedaLower) ||
                nombrePartido.includes(busquedaLower);

            // Filtro por fecha (aplicado sobre la fecha del partido)
            const partidoFecha = new Date(partido.dia);

            return (
                coincideBusqueda &&
                (this.busquedaDia ? partidoFecha.getDate() === parseInt(this.busquedaDia) : true) &&
                (this.busquedaMes ? partidoFecha.getMonth() + 1 === parseInt(this.busquedaMes) : true) &&
                (this.busquedaAño ? partidoFecha.getFullYear() === parseInt(this.busquedaAño) : true)
            );
        });
    }
  },
  watch: {
    // Si cualquiera de estos cambia, resetea la paginación y carga la primera página
    busquedaDia: 'resetAndLoad',
    busquedaMes: 'resetAndLoad',
    busquedaAño: 'resetAndLoad',
    // Watcher con debounce para la búsqueda de texto
    busqueda: {
        handler: debounce(function() {
            this.resetAndLoad();
        }, 300)
    }
  },
  methods: {
    resetAndLoad() {
      // Reinicia la paginación y limpia la lista de partidos
      this.partidos = [];
      this.skip = 0;
      this.tieneMas = true;
      
      // Vuelve a cargar la primera página de resultados
      this.obtenerPartidos({ reset: true });
    },

    async obtenerPartidos({ reset = false } = {}) {
      if (reset) {
        this.partidos = [];
        this.skip = 0;
        this.tieneMas = true;
      }
      
      // Aquí se evita el scroll infinito si hay filtros activos (como tienes en tu lógica)
      if (this.isFiltering && this.partidos.length > 0 && !reset) {
        this.cargando = false;
        return; 
      }

      if (!this.tieneMas || this.cargando) return;

      this.cargando = true;

      try {
        // En tu implementación, la API solo recibe skip y limit
        const url = `http://localhost:8000/partidos_finalizados?skip=${this.skip}&limit=${this.limit}`;
        const response = await axios.get(url);

        const { partidos: nuevosPartidos, tiene_mas } = response.data;

        // Actualizar estado de paginación
        this.tieneMas = tiene_mas;
        this.skip += nuevosPartidos.length;

        // Procesar datos (esta lógica está bien)
        const partidosProcesados = nuevosPartidos.map(partido => {
          let ganador = null;
          let perdedor = null;
          let empate = false;

          const local = partido.resultado_partido?.equipo_local;
          const visitante = partido.resultado_partido?.equipo_visitante;
          const golesLocal = partido.resultado_partido?.goles_local;
          const golesVisitantes = partido.resultado_partido?.goles_visitantes;

          if (golesLocal > golesVisitantes) {
            ganador = local;
            perdedor = visitante;
          } else if (golesVisitantes > golesLocal) {
            ganador = visitante;
            perdedor = local;
          } else if (golesLocal !== null && golesVisitantes !== null && golesLocal === golesVisitantes) {
            empate = true;
            ganador = local; 
            perdedor = visitante; 
          }

          return {
            ...partido,
            ganador,
            perdedor,
            empate
          };
        });

        this.partidos = this.partidos.concat(partidosProcesados);

      } catch (error) {
        if (error.response && error.response.status === 404 && this.skip === 0) {
            console.log("No hay partidos finalizados en la base de datos.");
            this.partidos = [];
            this.tieneMas = false;
        } else {
            console.error('Error al obtener los partidos:', error);
        }
      } finally {
        this.cargando = false;
      }
    },

    handleScroll() {
      // Condición para disparar la carga: 300px antes del final de la página
      const bottomOfWindow = document.documentElement.scrollTop + window.innerHeight >= document.documentElement.offsetHeight - 300;

      if (bottomOfWindow && this.tieneMas && !this.cargando && !this.isFiltering) {
        this.obtenerPartidos();
      }
    },

    verResultado(id) {
      this.$router.push({ name: 'ganador_partido', params: { id: id } });
    },
    getImagenUrl(path) {
      if (path && !path.startsWith('http')) {
        return `http://127.0.0.1:8000/${path}`;
      }
      return path;
    },
    formatFecha(fecha) {
      const date = new Date(fecha);
      const dia = String(date.getDate()).padStart(2, '0');
      const mes = this.meses[date.getMonth()];
      const año = date.getFullYear();
      return `${dia} de ${mes}, ${año}`;
    },
    goBack() {
      this.router.push('/torneos');
    },
    limpiarFiltroFecha() {
      this.busquedaDia = "";
      this.busquedaMes = "";
      this.busquedaAño = "";
      // La limpieza dispara el watcher que llama a resetAndLoad
    }
  },
  
  // Usamos 'mounted' y 'beforeUnmount' si usáramos la Options API normal,
  // o 'activated'/'deactivated' si usas Vue Router con keep-alive.
  mounted() {
    if (this.partidos.length === 0) { 
        this.obtenerPartidos({ reset: true });
    }
    window.addEventListener('scroll', this.handleScroll);
    document.body.style.background = '#000000';
  },
  beforeUnmount() {
    window.removeEventListener('scroll', this.handleScroll);
    document.body.style.background = '';
  },
  // Tu lógica original usa activated/deactivated, la dejo por si usas keep-alive:
  /*
  activated() {
    if (this.partidos.length === 0) { 
        this.obtenerPartidos({ reset: true });
    }
    window.addEventListener('scroll', this.handleScroll);
    document.body.style.background = '#000000';
  },
  deactivated() {
    window.removeEventListener('scroll', this.handleScroll);
    document.body.style.background = '';
  }
  */
};
</script>

<style scoped>
/* Estilos sugeridos para los indicadores de scroll infinito (puedes adaptarlos) */
.loading-spinner, .end-of-list-message-classic {
    text-align: center;
    padding: 20px;
    font-size: 1.1em;
    color: #00bcd4; /* Un color que destaque */
    margin-top: 20px;
    opacity: 0.8;
}
.loading-spinner i {
    margin-right: 10px;
}
</style>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700;800;900&family=Share+Tech+Mono:wght@400&family=Orbitron:wght@400;500;700;900&display=swap');
@import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css');

.partidos-finalizados-container {
  background: 
    radial-gradient(circle at 25% 25%, rgba(212, 175, 55, 0.03) 0%, transparent 50%),
    radial-gradient(circle at 75% 75%, rgba(212, 175, 55, 0.03) 0%, transparent 50%),
    linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%);
  min-height: 100vh;
  padding: 40px 20px;
  color: #f8f8f8;
  font-family: 'Montserrat', sans-serif;
  display: flex;
  flex-direction: column;
  align-items: center;
  position: relative;
  overflow-x: hidden;
  padding-top: 150px;
}

.partidos-finalizados-container::before {
  content: '';
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: 
    repeating-linear-gradient(0deg, transparent, transparent 100px, rgba(212, 175, 55, 0.01) 100px, rgba(212, 175, 55, 0.01) 101px),
    repeating-linear-gradient(90deg, transparent, transparent 100px, rgba(212, 175, 55, 0.01) 100px, rgba(212, 175, 55, 0.01) 101px);
  pointer-events: none;
  z-index: 0;
}

.fixed-controls-classic {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  background: rgba(10, 10, 10, 0.9);
  backdrop-filter: blur(10px);
  z-index: 1000;
  padding: 10px 20px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 15px;
}

.creator-badge {
  position: absolute;
  top: 20px;
  right: 20px;
  display: flex;
  align-items: center;
  gap: 10px;
  background: linear-gradient(135deg, #3a3a3a, #4a4a4a);
  padding: 8px 16px;
  border-radius: 25px;
  border: 1px solid #d4af37;
  box-shadow: 0 4px 15px rgba(212, 175, 55, 0.2);
  z-index: 10;
}

.creator-logo-placeholder {
  width: 30px;
  height: 30px;
  border-radius: 50%;
  border: 2px solid #d4af37;
  background: linear-gradient(135deg, #d4af37, #f4d03f);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #0a0a0a;
  font-size: 0.8rem;
}

.creator-name {
  font-family: 'Orbitron', sans-serif;
  font-size: 0.9rem;
  font-weight: 600;
  color: #d4af37;
  letter-spacing: 1px;
}

.back-button-classic {
  align-self: flex-start;
  background: linear-gradient(135deg, #3a3a3a, #4a4a4a);
  color: #f8f8f8;
  padding: 10px 20px;
  border: 2px solid #d4af37;
  border-radius: 50px;
  cursor: pointer;
  font-size: 0.9rem;
  font-family: 'Montserrat', sans-serif;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 10px;
  transition: all 0.4s ease;
  position: relative;
  overflow: hidden;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.back-button-glow {
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(212, 175, 55, 0.4), transparent);
  transition: left 0.6s ease;
}

.back-button-classic:hover .back-button-glow {
  left: 100%;
}

.back-button-classic:hover {
  transform: translateY(-3px) scale(1.02);
  box-shadow: 
    0 8px 25px rgba(212, 175, 55, 0.4),
    0 0 20px rgba(212, 175, 55, 0.3);
  border-color: #f4d03f;
}

.back-button-particles {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
}

.title-classic {
  font-family: 'Orbitron', sans-serif;
  text-align: center;
  margin-top: 20px;
  margin-bottom: 60px;
  position: relative;
  z-index: 1;
}

.title-main {
  display: block;
  font-size: 4rem;
  font-weight: 900;
  color: #d4af37;
  text-shadow: 
    0 0 20px #d4af37,
    0 0 40px #f4d03f,
    0 0 60px rgba(212, 175, 55, 0.5);
  text-transform: uppercase;
  letter-spacing: 8px;
  animation: titlePulse 3s infinite alternate ease-in-out;
}

.title-sub {
  display: block;
  font-size: 2rem;
  font-weight: 400;
  color: #f8f8f8;
  text-shadow: 0 0 10px rgba(255, 255, 255, 0.3);
  letter-spacing: 4px;
  margin-top: 10px;
  opacity: 0.9;
}

@keyframes titlePulse {
  from {
    text-shadow: 
      0 0 15px #d4af37,
      0 0 30px #f4d03f,
      0 0 45px rgba(212, 175, 55, 0.3);
  }
  to {
    text-shadow: 
      0 0 25px #d4af37,
      0 0 50px #f4d03f,
      0 0 75px rgba(212, 175, 55, 0.7);
  }
}

.controls-container-classic {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 25px;
  width: 100%;
  max-width: 1000px;
  position: relative;
  z-index: 1;
}

.search-wrapper {
  position: relative;
  flex: 1;
  max-width: 400px;
}

.search-icon {
  position: absolute;
  left: 20px;
  top: 50%;
  transform: translateY(-50%);
  color: #d4af37;
  font-size: 1.2rem;
  z-index: 2;
}

.input-classic {
  width: 100%;
  padding: 18px 20px 18px 50px;
  font-size: 1.1rem;
  border: 2px solid #3a3a3a;
  border-radius: 50px;
  background: linear-gradient(135deg, #1a1a1a, #3a3a3a);
  color: #f8f8f8;
  font-family: 'Montserrat', sans-serif;
  font-weight: 500;
  transition: all 0.3s ease;
  box-shadow: inset 0 2px 10px rgba(0, 0, 0, 0.3);
}

.input-classic::placeholder {
  color: #555;
}

.input-classic:focus {
  border-color: #d4af37;
  box-shadow: 
    inset 0 2px 10px rgba(0, 0, 0, 0.3),
    0 0 20px rgba(212, 175, 55, 0.4);
  outline: none;
  background: linear-gradient(135deg, #0a0a0a, #1a1a1a);
}

.filter-button-classic {
  background: linear-gradient(135deg, #3a3a3a, #4a4a4a);
  color: #f8f8f8;
  padding: 18px 30px;
  font-size: 1.1rem;
  font-weight: 600;
  text-transform: uppercase;
  border: 2px solid #d4af37;
  border-radius: 50px;
  cursor: pointer;
  transition: all 0.3s ease;
  font-family: 'Montserrat', sans-serif;
  display: flex;
  align-items: center;
  gap: 12px;
  letter-spacing: 1px;
}

.filter-button-classic .fa-chevron-down {
  transition: transform 0.3s ease;
}

.filter-button-classic .fa-chevron-down.rotated {
  transform: rotate(180deg);
}

.filter-button-classic:hover {
  background: linear-gradient(135deg, #b8860b, #d4af37);
  color: #0a0a0a;
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.4);
}

.date-filter-group-classic {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 15px;
  width: 100%;
  animation: slideDown 0.3s ease-out;
}

@keyframes slideDown {
  from {
    opacity: 0;
    transform: translateY(-20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.date-select-classic {
  flex: 1;
  min-width: 140px;
  padding: 15px 20px;
  background: linear-gradient(135deg, #1a1a1a, #3a3a3a);
  border: 2px solid #3a3a3a;
  border-radius: 50px;
  color: #f8f8f8;
  font-family: 'Montserrat', sans-serif;
  font-weight: 500;
  transition: all 0.3s ease;
}

.date-select-classic:focus {
  border-color: #d4af37;
  box-shadow: 0 0 20px rgba(212, 175, 55, 0.4);
  outline: none;
}

.date-select-classic option {
  background: #2a2a2a;
  color: #f8f8f8;
}

.clear-filter-button {
  background: linear-gradient(135deg, #5a5a5a, #4a4a4a);
  color: #f8f8f8;
  padding: 15px 20px;
  border: 2px solid #f8f8f8;
  border-radius: 50px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 600;
  font-family: 'Montserrat', sans-serif;
  display: flex;
  align-items: center;
  gap: 8px;
  transition: all 0.3s ease;
}

.clear-filter-button:hover {
  background: linear-gradient(135deg, #f8f8f8, #d4d4d4);
  color: #0a0a0a;
  border-color: #0a0a0a;
  transform: scale(1.05);
}

.match-grid-classic {
  display: flex;
  flex-direction: column;
  gap: 30px;
  width: 100%;
  max-width: 1200px;
  position: relative;
  z-index: 1;
}

.battle-screen-card {
  background: linear-gradient(135deg, #1a1a1a, #3a3a3a);
  color: #f8f8f8;
  padding: 30px;
  border-radius: 20px;
  box-shadow: 
    0 10px 30px rgba(0, 0, 0, 0.5),
    inset 0 1px 0 rgba(212, 175, 55, 0.1);
  border: 2px solid #3a3a3a;
  transition: all 0.4s ease;
  position: relative;
  overflow: hidden;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  gap: 25px;
  min-height: 320px;
}
.card-glow {
  display: none;
}

.battle-screen-card:hover {
  transform: translateY(-5px);
  border-color: #d4af37;
  box-shadow: 
    0 15px 30px rgba(0, 0, 0, 0.7),
    0 0 20px rgba(212, 175, 55, 0.3);
}


.screen-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 20px;
  border-bottom: 1px solid #3a3a3a;
}

.tournament-info {
  display: flex;
  flex-direction: column;
  gap: 10px;
  flex: 1;
}

/* Nuevo estilo para el contenedor del logo y nombre del partido */
.match-title-with-logo {
  display: flex;
  align-items: center;
  gap: 15px; /* Espacio entre el logo y el nombre */
}

.screen-tournament-name {
  font-family: 'Orbitron', sans-serif;
  font-size: 1.8rem;
  font-weight: 700;
  color: #f8f8f8;
  text-transform: uppercase;
  letter-spacing: 2px;
  text-shadow: 0 0 10px rgba(255, 255, 255, 0.3);
  margin: 0; /* Asegurarse de que no haya margen extra del h3 */
}

.status-indicator {
  display: flex;
  align-items: center;
  gap: 8px;
  background: linear-gradient(135deg, #d4af37, #f4d03f);
  color: #0a0a0a;
  padding: 8px 16px;
  border-radius: 25px;
  font-family: 'Montserrat', sans-serif;
  font-size: 0.9rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 1px;
  align-self: flex-start;
  box-shadow: 0 4px 15px rgba(212, 175, 55, 0.4);
}

.logomatch-logo {
  width: 50px; /* Tamaño del logo más pequeño */
  height: 50px; /* Tamaño del logo más pequeño */
  border-radius: 50%;
  border: 2px solid #d4af37;
  object-fit: cover;
  transition: transform 0.3s ease;
  flex-shrink: 0; /* Evita que el logo se encoja */
}

.screen-teams-display {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 40px;
  padding: 20px 0;
}

.screen-team-unit {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 15px;
  flex: 1;
}

.team-frame {
  position: relative;
  width: 100px;
  height: 100px;
  border-radius: 50%;
  overflow: hidden;
  display: flex;
  justify-content: center;
  align-items: center;
  transition: all 0.3s ease;
}

.winner-frame {
  border: 4px solid #d4af37;
  box-shadow: 
    0 0 20px rgba(212, 175, 55, 0.6),
    inset 0 0 10px rgba(212, 175, 55, 0.2);
}

.loser-frame {
  border: 3px solid #666;
  box-shadow: 0 0 10px rgba(255, 255, 255, 0.1);
  opacity: 0.9;
}

.draw-frame {
  border: 3px solid #5a5a5a;
  opacity: 0.9;
}

.winner-crown {
  position: absolute;
  top: -15px;
  right: -5px;
  background: #d4af37;
  color: #0a0a0a;
  width: 30px;
  height: 30px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.9rem;
  box-shadow: 0 4px 10px rgba(212, 175, 55, 0.5);
  animation: crownFloat 2s infinite ease-in-out alternate;
}

@keyframes crownFloat {
  from { transform: translateY(0px); }
  to { transform: translateY(-5px); }
}

.screen-team-logo {
  width: 90px;
  height: 90px;
  border-radius: 50%;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.winner .screen-team-logo {
  filter: brightness(1.2) saturate(1.3);
}

.loser-frame .screen-team-logo {
  filter: grayscale(0.2) brightness(1.1);
  opacity: 0.8;
}

.screen-team-name {
  font-family: 'Montserrat', sans-serif;
  font-size: 1.2rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 1px;
  text-align: center;
  max-width: 150px;
  word-wrap: break-word;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.your-team-badge {
  font-size: 0.8rem;
  font-weight: 500;
  color: #f4d03f;
  background-color: rgba(212, 175, 55, 0.1);
  padding: 2px 8px;
  border-radius: 12px;
  margin-top: 5px;
  white-space: nowrap;
}

.winner-name {
  color: #d4af37;
  text-shadow: 0 0 10px rgba(212, 175, 55, 0.5);
}

.loser-name {
  color: #f8f8f8;
  opacity: 0.8;
}

.draw-name {
  color: #f8f8f8;
  opacity: 0.8;
}

.team-status {
  font-family: 'Orbitron', sans-serif;
  font-size: 0.8rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 1px;
  padding: 4px 12px;
  border-radius: 15px;
}

.winner-label {
  background: rgba(212, 175, 55, 0.2);
  color: #d4af37;
  border: 1px solid #d4af37;
}

.loser-label {
  background: rgba(58, 58, 58, 0.3);
  color: #3a3a3a;
  border: 1px solid #3a3a3a;
}

.vs-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  flex-shrink: 0;
}

.screen-vs-separator {
  font-family: 'Orbitron', sans-serif;
  font-size: 2.5rem;
  color: #d4af37;
  font-weight: 900;
  text-shadow: 0 0 20px rgba(212, 175, 55, 0.7);
  animation: vsGlow 2s infinite alternate ease-in-out;
}

@keyframes vsGlow {
  from {
    text-shadow: 0 0 15px rgba(212, 175, 55, 0.5);
    transform: scale(1);
  }
  to {
    text-shadow: 0 0 25px rgba(212, 175, 55, 0.9);
    transform: scale(1.05);
  }
}

.vs-line {
  width: 60px;
  height: 2px;
  background: linear-gradient(90deg, transparent, #d4af37, transparent);
}

.match-info {
  display: flex;
  flex-direction: column;
  gap: 15px;
  padding-top: 20px;
  border-top: 1px solid #3a3a3a;
}

.screen-battle-date {
  display: flex;
  align-items: center;
  gap: 10px;
  font-family: 'Montserrat', sans-serif;
  font-size: 1.1rem;
  color: #a0a0a0;
  font-weight: 500;
  letter-spacing: 1px;
}

.winner-announcement {
  display: flex;
  align-items: center;
  gap: 12px;
  font-family: 'Orbitron', sans-serif;
  font-size: 1.2rem;
  color: #d4af37;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 1px;
  padding: 12px;
  background: rgba(212, 175, 55, 0.1);
  border-radius: 10px;
  border-left: 4px solid #d4af37;
}

.creator-info {
  display: flex;
  align-items: center;
  gap: 10px;
  font-family: 'Montserrat', sans-serif;
  font-size: 1rem;
  color: #f8f8f8;
  opacity: 0.8;
}

.your-creator-badge {
  font-size: 0.8rem;
  font-weight: 500;
  color: #f4d03f;
  background-color: rgba(212, 175, 55, 0.1);
  padding: 2px 8px;
  border-radius: 12px;
  margin-left: 5px;
  white-space: nowrap;
}

.creator-avatar-placeholder {
  width: 30px;
  height: 30px;
  border-radius: 50%;
  border: 2px solid #d4af37;
  background: linear-gradient(135deg, #d4af37, #f4d03f);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #0a0a0a;
  font-size: 0.8rem;
}

.team-logo-placeholder {
  width: 90px;
  height: 90px;
  border-radius: 50%;
  background: linear-gradient(135deg, #3a3a3a, #2a2a2a);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #d4af37;
  font-size: 2rem;
  transition: transform 0.3s ease;
}

.team-logo-placeholder.no-winner {
  background: linear-gradient(135deg, #3a3a3a, #4a4a4a);
  border: 2px solid #5a5a5a;
  color: #888;
}

.creator-avatar {
  width: 30px;
  height: 30px;
  border-radius: 50%;
  border: 2px solid #d4af37;
  object-fit: cover;
}

.creator-avatar-wrapper {
  width: 30px;
  height: 30px;
}

.click-hint {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  margin-top: auto;
  padding: 12px;
  background: rgba(212, 175, 55, 0.05);
  border-radius: 10px;
  color: #d4af37;
  font-size: 0.9rem;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 1px;
  opacity: 0.7;
  transition: all 0.3s ease;
}

.battle-screen-card:hover .click-hint {
  opacity: 1;
  background: rgba(212, 175, 55, 0.1);
}

.no-matches-message-classic {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
  padding: 60px 40px;
  background: linear-gradient(135deg, #1a1a1a, #3a3a3a);
  border-radius: 20px;
  border: 2px dashed #3a3a3a;
  text-align: center;
  margin-top: 40px;
}

.no-matches-icon {
  width: 80px;
  height: 80px;
  background: linear-gradient(135deg, #d4af37, #f4d03f);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 2rem;
  color: #0a0a0a;
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.4);
  animation: noMatchesPulse 2s infinite ease-in-out;
}

@keyframes noMatchesPulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.1); }
}

.no-matches-message-classic h3 {
  font-family: 'Orbitron', sans-serif;
  font-size: 1.8rem;
  color: #d4af37;
  margin: 0;
  text-transform: uppercase;
  letter-spacing: 2px;
}

.no-matches-message-classic p {
  font-family: 'Montserrat', sans-serif;
  font-size: 1.1rem;
  color: #a0a0a0;
  margin: 0;
  font-weight: 400;
}

@media (max-width: 1024px) {
  .title-main {
    font-size: 3.2rem;
    letter-spacing: 6px;
  }
  
  .title-sub {
    font-size: 1.8rem;
    letter-spacing: 3px;
  }
  
  .screen-teams-display {
    gap: 30px;
  }
  
  .match-grid-classic {
    max-width: 95%;
  }

  .logomatch-logo {
    width: 45px;
    height: 45px;
  }
  
  .screen-tournament-name {
    font-size: 1.6rem;
  }
}

@media (max-width: 768px) {
  .partidos-finalizados-container {
    padding: 30px 15px;
    padding-top: 180px;
  }

  .fixed-controls-classic {
    flex-direction: column;
    align-items: center;
    gap: 15px;
  }

  .back-button-classic {
    align-self: center;
    padding: 12px 20px;
    font-size: 0.9rem;
    margin-bottom: 10px;
  }
  
  .creator-badge {
    top: 15px;
    right: 15px;
    padding: 6px 12px;
  }
  
  .creator-logo-placeholder {
    width: 25px;
    height: 25px;
  }
  
  .creator-name {
    font-size: 0.8rem;
  }
  
  .title-main {
    font-size: 1.5rem;
    letter-spacing: 4px;
  }
  
  .title-sub {
    font-size: 1.4rem;
    letter-spacing: 2px;
  }
  
  .title-classic {
    margin-top: 20px;
    margin-bottom: 40px;
  }
  
  .controls-container-classic {
    gap: 20px;
  }
  
  .search-wrapper {
    max-width: 100%;
  }
  
  .input-classic {
    padding: 15px 18px 15px 45px;
    font-size: 1rem;
  }
  
  .filter-button-classic {
    padding: 15px 25px;
    font-size: 1rem;
  }
  
  .date-filter-group-classic {
    gap: 12px;
  }
  
  .date-select-classic {
    min-width: 110px;
    padding: 12px 15px;
  }

  .clear-filter-button {
    padding: 12px 15px;
    font-size: 0.9rem;
  }
  
  .battle-screen-card {
    padding: 25px;
    gap: 20px;
    min-height: 280px;
  }
  
  .match-title-with-logo {
    gap: 10px;
  }

  .logomatch-logo {
    width: 40px;
    height: 40px;
  }
  
  .screen-tournament-name {
    font-size: 1.4rem;
    letter-spacing: 1px;
  }
  
  .status-indicator {
    padding: 6px 12px;
    font-size: 0.8rem;
    gap: 4px;
  }
  
  .screen-teams-display {
    gap: 20px;
    flex-direction: column;
  }
  
  .vs-section {
    order: 2;
    transform: rotate(90deg);
  }
  
  .screen-vs-separator {
    font-size: 2rem;
  }
  
  .vs-line {
    width: 40px;
  }
  
  .team-frame {
    width: 80px;
    height: 80px;
  }
  
  .screen-team-logo {
    width: 70px;
    height: 70px;
  }
  
  .winner-crown {
    width: 25px;
    height: 25px;
    font-size: 0.8rem;
    top: -12px;
    right: -3px;
  }
  
  .screen-team-name {
    font-size: 1.1rem;
    max-width: 120px;
  }
  
  .your-team-badge {
    font-size: 0.7rem;
    padding: 2px 6px;
  }
  
  .team-status {
    font-size: 0.7rem;
    padding: 3px 10px;
  }
  
  .match-info {
    gap: 12px;
  }
  
  .screen-battle-date {
    font-size: 1rem;
  }
  
  .winner-announcement {
    font-size: 1.1rem;
    padding: 10px;
  }
  
  .creator-info {
    font-size: 0.9rem;
  }

  .your-creator-badge {
    font-size: 0.7rem;
  }
  
  .creator-avatar {
    width: 25px;
    height: 25px;
  }
  
  .creator-avatar-wrapper {
    width: 25px;
    height: 25px;
  }
  
  .creator-avatar-placeholder {
    width: 25px;
    height: 25px;
    font-size: 0.7rem;
  }
  
  .team-logo-placeholder {
    width: 60px;
    height: 60px;
    font-size: 1.5rem;
  }
  
  .click-hint {
    font-size: 0.8rem;
    padding: 10px;
  }
  
  .no-matches-icon {
    width: 60px;
    height: 60px;
    font-size: 1.5rem;
  }
  
  .no-matches-message-classic {
    padding: 40px 30px;
    gap: 15px;
  }
  
  .no-matches-message-classic h3 {
    font-size: 1.5rem;
    letter-spacing: 1px;
  }
  
  .no-matches-message-classic p {
    font-size: 1.0rem;
  }
}

@media (max-width: 480px) {
  .partidos-finalizados-container {
    padding: 15px 10px;
    padding-top: 120px;
  }

  .fixed-controls-classic {
    flex-direction: column;
    padding: 8px 10px;
    gap: 8px;
  }
  
  .fixed-controls-classic .back-button-classic {
    align-self: flex-start;
  }

  .controls-container-classic {
    flex-direction: row;
    justify-content: space-between;
    align-items: center;
    gap: 0;
    width: 100%;
    margin-top: 10px;
  }
  
  .search-wrapper {
    flex: 1;
    max-width: none;
    margin-right: 5px;
  }
  
  .search-wrapper .input-classic {
    width: 100%;
    padding: 8px 12px 8px 35px;
    font-size: 0.8rem;
  }

  .search-wrapper .search-icon {
    left: 12px;
    font-size: 0.9rem;
  }
  
  .filter-button-classic {
    padding: 8px 12px;
    font-size: 0.8rem;
    gap: 6px;
    white-space: nowrap;
  }
  
  .filter-button-classic span {
    display: none;
  }

  .filter-button-classic .fa-chevron-down {
    margin-left: -4px;
  }

  .date-filter-group-classic {
    flex-direction: column;
    align-items: center;
    gap: 8px;
    width: 100%;
    margin-top: 8px;
  }

  .date-select-classic {
    width: 100%;
    min-width: auto;
    padding: 8px 10px;
    font-size: 0.8rem;
  }
  
  .date-select-classic option {
    color: #f8f8f8 !important;
    background-color: #2a2a2a !important;
  }

  .clear-filter-button {
    padding: 8px 10px;
    font-size: 0.7rem;
    gap: 6px;
  }

  .battle-screen-card {
    padding: 15px;
    gap: 12px;
    min-height: 180px;
  }

  .logomatch-logo {
    width: 30px;
    height: 30px;
  }

  .screen-teams-display {
    flex-direction: row;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    padding: 10px 0;
  }
  
  .screen-team-unit {
    flex-direction: row;
    align-items: center;
    gap: 8px;
    flex: 1;
    justify-content: flex-start;
  }

  .screen-team-unit:last-child {
    justify-content: flex-end;
  }

  .team-frame {
    width: 50px;
    height: 50px;
    border-radius: 50%;
    overflow: hidden;
  }
  
  .winner-frame, .loser-frame, .draw-frame {
    border-radius: 50%;
  }

  .screen-team-logo {
    width: 100%;
    height: 100%;
    object-fit: cover;
  }

  .team-logo-placeholder {
    width: 100%;
    height: 100%;
    border-radius: 50%;
    font-size: 1.2rem;
  }

  .winner-crown {
    width: 16px;
    height: 16px;
    font-size: 0.5rem;
    top: -6px;
    right: -2px;
  }

  .screen-team-name {
    font-size: 0.8rem;
    max-width: 80px;
    letter-spacing: 0.5px;
  }
  
  .your-team-badge {
    font-size: 0.6rem;
    padding: 1px 4px;
    margin-top: 2px;
  }

  .team-status {
    font-size: 0.7rem;
    padding: 3px 10px;
  }
  
  .vs-section {
    order: 0;
    transform: none;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 5px;
  }

  .screen-vs-separator {
    font-size: 1.2rem;
  }

  .vs-line {
    display: none;
  }

  .screen-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }
  
  .screen-tournament-name {
    font-size: 1rem;
  }

  .status-indicator {
    padding: 4px 8px;
    font-size: 0.6rem;
    gap: 4px;
  }
  
  .match-info {
    gap: 8px;
  }
  
  .screen-battle-date {
    font-size: 0.8rem;
  }
  
  .winner-announcement {
    font-size: 0.8rem;
    padding: 6px;
    gap: 6px;
  }
  
  .winner-announcement i {
    font-size: 0.7rem;
  }

  .creator-info {
    font-size: 0.7rem;
    gap: 6px;
  }

  .your-creator-badge {
    font-size: 0.6rem;
  }

  .click-hint {
    font-size: 0.6rem;
    padding: 6px;
    gap: 4px;
  }
}
</style>
