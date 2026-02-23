<template>
  <div class="sala-espera">
    <button 
      @click="volverArriba" 
      class="btn-volver"
      v-show="mostrarBotonVolver"
    >
      ↑ Volver Arriba
    </button>

    <div class="header">
      <h1 class="titulo">SALA DE ESPERA TORNEO</h1>
      
      <div class="torneo-info">
        <div class="torneo-logo">
          <div class="logo-ejemplo">🏆</div>
        </div>
        <h2 class="torneo-nombre">{{ torneo.nombre }}</h2>

        <div class="creador-info">
          <div class="creador-logo">👤</div>
          <span class="creador-nombre">{{ creador.nombre }}</span>
          <button @click="verPerfilCreador" class="btn-perfil">
            Ver Perfil
          </button>
        </div>
      </div>
    </div>

    <div class="tu-equipo">
      <h3>Tu equipo es: {{ equipoUsuario.nombre }}</h3>
      <div class="equipo-info">
        <div class="equipo-logo">⚽</div>
        <span class="equipo-nombre">{{ equipoUsuario.nombre }}</span>
      </div>
    </div>
      <div class="info-torneo-section">
      <button 
        @click="toggleInfoTorneo" 
        class="btn-info-torneo"
      >
        <span>{{ mostrarInfoTorneo ? '▼' : '▶' }}</span>
        Información del Torneo
      </button>
      
      <div v-if="mostrarInfoTorneo" class="info-torneo-content">
        <div class="info-section">
          <h4>Detalles Generales</h4>
          <p><strong>ID del Torneo:</strong> {{ torneo.id_torneo }}</p>
          <p><strong>Tipo de Torneo:</strong> {{ torneo.tipo_torneo }}</p>
          <p><strong>Modalidad:</strong> {{ torneo.tp_futbol }}</p>
          <p><strong>Fecha de Inicio:</strong> {{ torneo.fecha_inicio }}</p>
          <p><strong>Categorías:</strong> {{ torneo.categorias }}</p>
          <p><strong>Participantes:</strong> {{ torneo.numero_participantes }}</p>
        </div>
        
        <div class="info-section">
          <h4>Ubicación</h4>
          <p><strong>Dirección:</strong> {{ torneo.ubicacion }}</p>
          <p><strong>Cómo llegar:</strong> {{ torneo.como_llegar }} 
            <a href="#" @click.prevent="verEnMaps" class="maps-link">Ver en Google Maps</a>
          </p>
        </div>
        
        <div class="info-section">
          <h4>Reglas y Premios</h4>
          <p><strong>Costo de Inscripción:</strong> {{ torneo.costo_inscripcion }}</p>
          <p><strong>Premiación:</strong> {{ torneo.premiacion }}</p>
          <p><strong>Reglas:</strong> {{ torneo.reglas }}</p>
        </div>
      </div>
    </div>
      
    <br>

    <div class="equipos-confirmados">
      <div class="equipos-confirmados-header">
        <h3>Equipos Confirmados ({{ filteredEquipos.length }})</h3>
        <button
          v-if="equiposConfirmados.length > 5"
          @click="toggleVerMasMenos"
          class="btn-toggle-equipos"
        >
          {{ verMasEquipos ? 'Ver menos' : 'Ver más' }}
        </button>
      </div>

      <div class="search-bar">
        <input
          type="text"
          v-model="busquedaEquipo"
          placeholder="Buscar por ID o nombre del equipo..."
        />
      </div>

      <div class="equipos-grid" :class="{ 'collapsed': !verMasEquipos && equiposConfirmados.length > 5 }">
        <div 
          v-for="equipo in paginatedEquipos" 
          :key="equipo.id"
          @click="inspeccionarEquipo(equipo)"
          class="equipo-card"
        >
          <div class="equipo-logo">⚽</div>
          <span class="equipo-nombre">{{ equipo.nombre }}</span>
        </div>
        <p v-if="filteredEquipos.length === 0" class="no-results">No se encontraron equipos.</p>
      </div>
    </div>
    <div class="cancelar-section">
      <button @click="cancelarParticipacion" class="btn-cancelar">
        ⚠️ CANCELAR PARTICIPACIÓN
      </button>
    </div>
  </div>
</template>
<script>
import { ref, onMounted, onUnmounted, computed } from 'vue'

export default {
  name: 'SalaEsperaTorneo',
  setup() {
    const mostrarBotonVolver = ref(false)
    const mostrarInfoTorneo = ref(false)
    const busquedaEquipo = ref('') // Nuevo estado para el campo de búsqueda
    const verMasEquipos = ref(false) // Nuevo estado para "ver más/menos"
    
    const torneo = ref({
      id_torneo: 'TRN-2025-001',
      nombre: 'Copa Dorada 2025',
      tipo_torneo: 'Eliminación Directa',
      tp_futbol: 'Fútbol 11',
      fecha_inicio: '2025-07-15',
      categorias: 'Profesional',
      numero_participantes: 16,
      ubicacion: 'Estadio Municipal, Calle 123 #45-67',
      como_llegar: 'Transporte público: Línea A, Estación Centro',
      costo_inscripcion: '$500,000 COP',
      premiacion: '1er lugar: $5,000,000 | 2do lugar: $3,000,000 | 3er lugar: $1,500,000',
      reglas: 'Reglamento FIFA vigente. Permitidos 5 cambios por equipo. Tiempo extra en eliminatorias.'
    })
    
    const creador = ref({
      nombre: 'Liga Metropolitana'
    })
    
    const equipoUsuario = ref({
      id: 1,
      nombre: 'Águilas FC'
    })
    
    const equiposConfirmados = ref([
      { id: 1, nombre: 'Águilas FC' },
      { id: 2, nombre: 'Leones United' },
      { id: 3, nombre: 'Tigres FC' },
      { id: 4, nombre: 'Cóndores SC' },
      { id: 5, nombre: 'Jaguares FC' },
      { id: 6, nombre: 'Halcones FC' },
      { id: 7, nombre: 'Pumas FC' },
      { id: 8, nombre: 'Lobos United' },
      { id: 9, nombre: 'Panteras Negras' },
      { id: 10, nombre: 'Dragones Rojos' }
    ])

    // Computed property para filtrar equipos
    const filteredEquipos = computed(() => {
      const query = busquedaEquipo.value.toLowerCase()
      if (!query) {
        return equiposConfirmados.value
      }
      return equiposConfirmados.value.filter(equipo =>
        equipo.nombre.toLowerCase().includes(query) ||
        String(equipo.id).includes(query)
      )
    })

    // Computed property para paginar o mostrar solo los primeros 5 equipos
    const paginatedEquipos = computed(() => {
      if (verMasEquipos.value || filteredEquipos.value.length <= 5) {
        return filteredEquipos.value
      } else {
        return filteredEquipos.value.slice(0, 5)
      }
    })
    
    const toggleVerMasMenos = () => {
      verMasEquipos.value = !verMasEquipos.value
    }

    const volverArriba = () => {
      window.scrollTo({ top: 0, behavior: 'smooth' })
    }
    
    const verPerfilCreador = () => {
      alert('Inspeccionando creador: ' + creador.value.nombre)
    }
    
    const inspeccionarEquipo = (equipo) => {
      alert('Inspeccionando equipo: ' + equipo.nombre + ' (ID: ' + equipo.id + ')')
    }
    
    const toggleInfoTorneo = () => {
      mostrarInfoTorneo.value = !mostrarInfoTorneo.value
    }
    
    const verEnMaps = () => {
      alert('Abriendo Google Maps...')
    }
    
    const cancelarParticipacion = () => {
      if (confirm('⚠️ ¿Estás seguro de que deseas cancelar tu participación en este torneo?')) {
        alert('Participación cancelada exitosamente')
      }
    }
    
    const handleScroll = () => {
      mostrarBotonVolver.value = window.scrollY > 200
    }
    
    onMounted(() => {
      window.addEventListener('scroll', handleScroll)
    })
    
    onUnmounted(() => {
      window.removeEventListener('scroll', handleScroll)
    })
    
    return {
      mostrarBotonVolver,
      mostrarInfoTorneo,
      torneo,
      creador,
      equipoUsuario,
      equiposConfirmados,
      busquedaEquipo,
      verMasEquipos,
      filteredEquipos,
      paginatedEquipos,
      toggleVerMasMenos,
      volverArriba,
      verPerfilCreador,
      inspeccionarEquipo,
      toggleInfoTorneo,
      verEnMaps,
      cancelarParticipacion
    }
  }
}
</script>

<style scoped>
.sala-espera {
  min-height: 100vh;
  background: linear-gradient(135deg, #000000 0%, #1a1a1a 100%);
  color: white;
  padding: 20px;
  font-family: Arial, sans-serif;
}

.btn-volver {
  position: fixed;
  bottom: 20px;
  right: 20px;
  background: linear-gradient(45deg, #FFD700 0%, #FFA500 100%);
  color: black;
  border: none;
  padding: 12px 16px;
  border-radius: 50px;
  cursor: pointer;
  font-weight: bold;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.3);
  z-index: 1000;
}

.btn-volver:hover {
  transform: translateY(-2px);
}

.header {
  text-align: center;
  margin-bottom: 40px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
}

.titulo {
  font-size: 2.5em;
  margin-bottom: 30px;
  background: linear-gradient(45deg, #FFD700 0%, #FFA500 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.torneo-info {
  background: #1a1a1a;
  padding: 30px;
  border-radius: 15px;
  border: 2px solid #FFD700;
}

.logo-ejemplo {
  font-size: 4em;
  margin-bottom: 15px;
}

.torneo-nombre {
  font-size: 2em;
  color: #FFD700;
  margin-bottom: 20px;
}

.creador-info {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 15px;
  background: rgba(255, 215, 0, 0.1);
  padding: 15px;
  border-radius: 10px;
  margin-top: 20px;
}

.creador-logo {
  font-size: 1.5em;
  width: 40px;
  height: 40px;
  background: #FFD700;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.creador-nombre {
  font-weight: bold;
  color: #FFD700;
}

.btn-perfil {
  background: linear-gradient(45deg, #FFD700 0%, #FFA500 100%);
  color: black;
  border: none;
  padding: 8px 16px;
  border-radius: 25px;
  cursor: pointer;
  font-weight: bold;
}

.btn-perfil:hover {
  transform: translateY(-2px);
}

.tu-equipo {
  background: #1a1a1a;
  padding: 25px;
  border-radius: 15px;
  border-left: 5px solid #FFD700;
  margin-bottom: 30px;
  text-align: center;
}

.tu-equipo h3 {
  color: #FFD700;
  margin-bottom: 15px;
  font-size: 1.3em;
}

.equipo-info {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 15px;
}

.equipo-logo {
  font-size: 2em;
  width: 60px;
  height: 60px;
  background: #FFD700;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.equipo-nombre {
  font-weight: bold;
  color: white;
  font-size: 1.2em;
}

.equipos-confirmados {
  background: #1a1a1a;
  padding: 30px;
  border-radius: 15px;
  margin-bottom: 30px;
  border: 1px solid #333;
}

.equipos-confirmados h3 {
  color: #FFD700;
  margin-bottom: 25px;
  text-align: center;
  font-size: 1.5em;
}

.equipos-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 20px;
}

.equipo-card {
  background: #2d2d2d;
  padding: 20px;
  border-radius: 12px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 2px solid transparent;
}

.equipo-card:hover {
  transform: translateY(-5px);
  border-color: #FFD700;
}

.equipo-card .equipo-logo {
  width: 80px;
  height: 80px;
  margin: 0 auto 10px;
  font-size: 2.5em;
}

.equipo-card .equipo-nombre {
  display: block;
  color: white;
  font-weight: bold;
}

.info-torneo-section {
  background: #1a1a1a;
  border-radius: 15px;
  margin-bottom: 30px;
  border: 1px solid #333;
  overflow: hidden;
}

.btn-info-torneo {
  width: 100%;
  background: linear-gradient(45deg, #FFD700 0%, #FFA500 100%);
  color: black;
  border: none;
  padding: 20px;
  font-size: 1.2em;
  font-weight: bold;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 10px;
}

.btn-info-torneo:hover {
  background: linear-gradient(45deg, #FFA500 0%, #FFD700 100%);
}

.info-torneo-content {
  padding: 30px;
}

.info-section {
  margin-bottom: 25px;
  padding: 20px;
  background: rgba(255, 215, 0, 0.05);
  border-radius: 10px;
  border-left: 4px solid #FFD700;
}

.info-section h4 {
  color: #FFD700;
  margin-bottom: 15px;
  font-size: 1.3em;
}

.info-section p {
  margin-bottom: 10px;
  line-height: 1.6;
}

.info-section strong {
  color: #FFD700;
}

.maps-link {
  color: #FFD700;
  text-decoration: none;
  font-weight: bold;
}

.maps-link:hover {
  text-decoration: underline;
}

.cancelar-section {
  text-align: center;
  margin-top: 40px;
}

.btn-cancelar {
  background: linear-gradient(45deg, #dc2626 0%, #b91c1c 100%);
  color: white;
  border: none;
  padding: 15px 30px;
  font-size: 1.1em;
  font-weight: bold;
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-cancelar:hover {
  transform: translateY(-2px);
  background: linear-gradient(45deg, #b91c1c 0%, #dc2626 100%);
}

@media (max-width: 768px) {
  .titulo {
    font-size: 2em;
  }
  
  .equipos-grid {
    grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
    gap: 15px;
  }
  
  .creador-info {
    flex-direction: column;
    gap: 10px;
  }
  
  .equipo-info {
    flex-direction: column;
    gap: 10px;
  }
}
</style>
<style scoped>
/* Estilos para el campo de búsqueda */
.search-bar {
  margin-bottom: 20px;
  display: flex;
  align-items: center;
  gap: 10px;
}

.search-bar input {
  flex-grow: 1;
  padding: 10px 15px;
  border: 1px solid #ccc;
  border-radius: 8px;
  font-size: 1rem;
  outline: none;
  transition: border-color 0.3s ease;
}

.search-bar input:focus {
  border-color: #007bff;
}

/* Estilos para el botón "Ver más/menos" */
.equipos-confirmados-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.btn-toggle-equipos {
  background: none;
  border: none;
  color: #007bff;
  font-size: 0.95rem;
  cursor: pointer;
  padding: 5px 10px;
  border-radius: 5px;
  transition: background-color 0.3s ease;
}

.btn-toggle-equipos:hover {
  background-color: #e9f5ff;
}

/* Estilos para limitar la altura y habilitar el scroll */
.equipos-grid.collapsed {
  max-height: 250px; /* Ajusta esta altura según sea necesario */
  overflow: hidden;
}
.equipos-grid {
  transition: max-height 0.5s ease-out; /* Transición suave para el colapso */
}

/* Otros estilos existentes (si los tienes, asegúrate de que no haya conflictos) */
.equipos-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
  gap: 15px;
}

.equipo-card {
  background-color: #f0f8ff;
  border: 1px solid #e0e0e0;
  border-radius: 10px;
  padding: 15px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}

.equipo-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.equipo-logo {
  font-size: 2.5rem;
  margin-bottom: 10px;
}

.equipo-nombre {
  font-weight: bold;
  font-size: 1.1rem;
  color: #333;
  word-break: break-word; /* Para nombres largos */
}
</style>