<template>
  <header>
<<<<<<< HEAD:Frond-end/Barrio/src/components/Eventos.vue
    <div class="d-none d-md-block">
      <Headerapp></Headerapp>
    </div>
    <div class="d-block d-md-none">
      <headermobile></headermobile>
    </div>
=======


    <!-- Header de escritorio -->
    <div class="d-none d-md-block">
      <Headerapp></Headerapp>
    </div>

    <!-- Header para móviles -->
    <div class="d-block d-md-none">
      <headermobile></headermobile>
    </div>


>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/Eventos.vue
  </header>

  <h1 class="titulo_torneo">Lista de Torneos y Partidos</h1>

  <div class="main-container">
    <div class="buscador_torneo">
      <div class="search-container">
<<<<<<< HEAD:Frond-end/Barrio/src/components/Eventos.vue
        <div class="selector-wrapper">
          <div class="selector-container" @click="toggleSelector">
            <div class="selector-display">
              <span class="selector-icon">{{ tipoSeleccionado === 'torneos' ? '🏆' : '⚽' }}</span>
              <span class="selector-text">{{ tipoSeleccionado === 'torneos' ? 'Torneos' : 'Partidos' }}</span>
              <span class="selector-arrow" :class="{ 'rotated': selectorAbierto }">
                <svg width="12" height="8" viewBox="0 0 12 8" fill="none">
                  <path d="M1 1.5L6 6.5L11 1.5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
              </span>
            </div>
            <div class="selector-dropdown" :class="{ 'open': selectorAbierto }">
              <div class="selector-option" @click.stop="seleccionarTipo('torneos')">
                <span class="option-icon">🏆</span>
                <span>Torneos</span>
              </div>
              <div class="selector-option" @click.stop="seleccionarTipo('partidos')">
                <span class="option-icon">⚽</span>
                <span>Partidos</span>
              </div>
            </div>
          </div>
        </div>

        <div class="buttons-row">
            <div class="crear-dropdown relative">
              <button @click="abrirModal('crear')" class="crear-btn">
                <span class="btn-icon">➕</span>
                <span class="btn-text">Crear</span>
              </button>
            </div>
            <div class="menu-wrapper">
              <button @click="abrirModal('creados')" class="menu-btn">
                <span class="btn-icon">📁</span>
                <span class="btn-text">Creados</span>
              </button>
            </div>
            <div class="menu-wrapper">
              <button @click="abrirModal('finalizados')" class="menu-btn">
                <span class="btn-icon">✅</span>
                <span class="btn-text">Finalizados</span>
              </button>
            </div>
        </div>

      </div>
    </div>

    <ListaTorneos v-if="tipoSeleccionado === 'torneos'" />
    <ListaPartidos v-else-if="tipoSeleccionado === 'partidos'" />
  </div>

  <div v-if="modalAbierto" class="modal-overlay" @click.self="cerrarModal">
    <div class="modal-menu">
      <h3 class="modal-title">{{ modalTitulo }}</h3>
      
      <template v-if="modalTipo === 'crear'">
        <router-link to="/creartorneo" class="dropdown-option" @click="cerrarModal">
          <span class="option-icon">🏆</span>
          <span>Crear Torneo</span>
        </router-link>
        <router-link to="/crearpartido" class="dropdown-option" @click="cerrarModal">
          <span class="option-icon">⚽</span>
          <span>Crear Partido</span>
        </router-link>
      </template>

      <template v-else-if="modalTipo === 'creados'">
        <div @click="irATorneosCreados" class="dropdown-option">
          <span class="option-icon">🏆</span>
          <span>Torneos Creados</span>
        </div>
        <div @click="irAPartidosCreados" class="dropdown-option">
          <span class="option-icon">⚽</span>
          <span>Partidos Creados</span>
        </div>
      </template>

      <template v-else-if="modalTipo === 'finalizados'">
        <div @click="irATorneosFinalizados" class="dropdown-option">
          <span class="option-icon">🏆</span>
          <span>Torneos Finalizados</span>
        </div>
        <div @click="irAPartidosFinalizados" class="dropdown-option">
          <span class="option-icon">⚽</span>
          <span>Partidos Finalizados</span>
        </div>
      </template>
=======
        <input v-model="searchQuery" type="text" placeholder="Buscar torneos o partidos..." class="search-input" />
        <div class="crear-dropdown relative">
          <button @click="mostrarOpciones = true" class="crear-btn">
            Crear ➕
          </button>
          <div v-if="mostrarOpciones" class="modal-overlay" @click.self="mostrarOpciones = false">
            <div class="modal-menu">
              <span class="dropdown-option deshabilitado">
                🔒 Crear Torneo <small class="proximamente">(Próximamente)</small>
              </span>
              <router-link to="/crearpartido" class="dropdown-option" @click="mostrarOpciones = false">
                ⚽ Crear Partido
              </router-link>
            </div>

          </div>
        </div>
        <div class="relative inline-block text-left">
          <button @click="mostrarMenu = !mostrarMenu" class="boton-creados">
            Creados▼
          </button>
          <div v-if="mostrarMenu"
            class="menu-creados absolute right-0 mt-2 w-48 bg-black text-white border border-gold rounded shadow-lg z-50">

            <div class="opcion-menu deshabilitado">
              🔒 Torneos Creados <small class="proximamente">(Próximamente)</small>
            </div>

            <hr class="border-gold my-1" />

            <div @click="irAPartidos" class="opcion-menu">⚽ Partidos Creados</div>
          </div>
        </div>
        <div class="relative inline-block text-left" @mouseleave="mostrarMenu2 = false">
          <button @click="mostrarMenu2 = !mostrarMenu2" class="boton-creados">
            Eventos finalizados▼
          </button>
          <div v-if="mostrarMenu2"
            class="menu-creados absolute right-0 mt-2 w-48 bg-black text-white border border-gold rounded shadow-lg z-50">

            <hr class="border-gold my-1" />

            <div class="opcion-menu deshabilitado">
              🔒 Torneos Finalizados <small class="proximamente">(Próximamente)</small>
            </div>

            <hr class="border-gold my-1" />

            <div @click="irAFinalizados" class="opcion-menu">⚽ Partidos Finalizados</div>
          </div>
        </div>
      </div>
    </div>
    <div>
      <div v-for="(item, index) in filteredTorneos" :key="index" class="card3">
        <div class="card-header-tor">
          <img :src="getImagenUrl(item.torneo_logo)" alt="Logo del Torneo" class="logo-img" />
          <div class="card-info-tor">
            <h2 class="titu">Nombre Torneo: {{ item.nombre }}</h2>
            <p>Participantes Torneo: {{ item.numero_participantes }}</p>
            <p>Precio de Inscripción Torneo: ${{ item.costo_inscripcion }}</p>
          </div>
        </div>
        <div class="uno_solo">
          <div class="rules-container">
            <button @mouseover="showRules('torneo', index)" @mouseleave="hideRules('torneo', index)"
              class="torn_boton">Ver Reglas</button>
            <div v-if="activeRules.torneo === index" class="rules-info-tor">
              <p class="reglas">Reglas del Torneo: {{ item.reglas }}</p>
            </div>
          </div>
          <button class="action-button-tor" @click="inscribirTorneo(item)">Inscribir</button>
        </div>
      </div>
    </div>
    <div>
      <div v-for="(item, index) in filteredPartidos" :key="index" class="card3">
        <div class="card-header-tor">
          <img :src="getImagenUrl(item.logomatch)" alt="Logo del partido" class="logo-img" />
          <div class="card-info-tor">
            <h2 class="titu">Partido: {{ item.name }}</h2>
            <span class="letra-tit">Creador:</span>
            <div class="creador-info">
              <img :src="getImagenUrl(item.creador.nombre)" alt="Logo del Creador" class="logo-pequeno" />
              <p class="letrass">{{ item.creador.logo }}</p>
            </div>
            <p class="letrass"> <span class="letra-tit"> Partido:</span>{{ item.hora }}</p>
            <p class="letrass"> <span class="letra-tit"> Tipo:</span>{{ item.tipo_futbol }}</p>
            <p class="letrass"> <span class="letra-tit"> Apuesta: $</span> {{ item.apuesta }}</p>
            <p class="letrass"> <span class="letra-tit"> Ubicación:</span> {{ item.ubicacionpartido }}</p>
            <span class="letra-tit">equipo local:</span>
            <div class="equipo-info">
              <img :src="getImagenUrl(item.equipo_local.logo)" alt="Logo del Equipo" class="logo-pequeno" />
              <p class="letrass">{{ item.equipo_local.nombre }}</p>
            </div>

          </div>
          <button class="action-button-tor2" @click="verDetalles(item)">Ver Detalles</button>
          <button class="action-button-tor" @click="unirsePartido(item.id_Partido)">Unirse</button>


        </div>

      </div>
    </div>

    <!-- Modal para detalles del partido -->
    <div v-if="mostrarModal" class="modal-overlay2" @click.self="cerrarModal">
      <div class="modal-content2">
        <h2 class="dettt">Detalles del Partido</h2>

        <!-- Logo y nombre del partido -->
        <div class="modal-section">
          <strong class="let">partido:</strong>
          <img :src="getImagenUrl(partidoSeleccionado.logomatch)" alt="Logo del Partido" class="logo-modal" />
          <p class="dettt">{{ partidoSeleccionado.name }}</p>
        </div>
        <!-- Creador -->
        <div class="modal-section">
          <span><strong class="let">creador:</strong></span>
          <img :src="getImagenUrl(partidoSeleccionado.creador.nombre)" alt="Logo del Creador" class="logo-modal" />
          <button class="inspect-button" @click="irACreador(partidoSeleccionado.creador.documento)"
            @mouseover="tooltipCreador = true" @mouseleave="tooltipCreador = false">
            {{ partidoSeleccionado.creador.logo }}
          </button>
          <span v-if="tooltipCreador" class="tooltip">Inspeccionar</span>
        </div>
        <div class="modal-section">
          <strong class="let">equipo local:</strong>
          <img :src="getImagenUrl(partidoSeleccionado.equipo_local.logo)" alt="Logo del Equipo Local"
            class="logo-modal" />
          <button class="inspect-button" @click="irAEquipo(partidoSeleccionado.equipo_local.id)"
            @mouseover="tooltipEquipo = true" @mouseleave="tooltipEquipo = false">
            <strong class="nombre-partido">{{ partidoSeleccionado.equipo_local.nombre }} </strong>
          </button>
          <span v-if="tooltipEquipo" class="tooltip">Inspeccionar</span>
        </div>

        <!-- Datos del partido -->
        <div class="modal-section2">
          <strong class="titulo-detalle">Detalles del Partido:</strong>
          <p><strong>Hora:</strong> <span class="detalle-texto">{{ partidoSeleccionado.hora }}</span></p>
          <p><strong>Dia:</strong> <span class="detalle-texto">{{ partidoSeleccionado.dia }}</span></p>
          <p><strong>Apuesta:</strong> <span class="detalle-texto">${{ partidoSeleccionado.apuesta }}</span></p>
          <p><strong>Tipo:</strong> <span class="detalle-texto">{{ partidoSeleccionado.tipo_futbol }}</span></p>
          <p><strong>Reglas:</strong> <span class="detalle-texto">{{ partidoSeleccionado.reglas }}</span></p>
          <div class="modal-section">
            <strong class="let">Cancha:</strong>
            <img :src="getImagenUrl(partidoSeleccionado.imagen_cancha)" alt="Imagen de la Cancha"
              class="imagen-cancha-modal" />
          </div>
          <p><strong>Como llegar:</strong> <span class="detalle-texto">{{ partidoSeleccionado.como_llegar }}</span></p>
          <p><strong>Ubicación:</strong> <span class="detalle-texto">{{ partidoSeleccionado.ubicacionpartido }}</span>
          </p>
          <button class="map-button" @click="verEnMapa(partidoSeleccionado.ubicacionpartido)">
            📍 Ver ubicación en mapa
          </button>

        </div>
        <!-- Equipo local -->
        <div>
          <button class="action-button-tor3" @click="unirsePartido(partidoSeleccionado.idPartido)">Unirse</button>
        </div>

        <button class="close-button2" @click="cerrarModal">Cerrar</button>
      </div>

>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/Eventos.vue
    </div>
  </div>
</template>

<script setup>
<<<<<<< HEAD:Frond-end/Barrio/src/components/Eventos.vue
import { ref, onMounted, onUnmounted, computed } from 'vue';
import { useRouter } from 'vue-router';
import Headerapp from '@/components/Headerapp.vue';
import headermobile from '@/components/headermobile.vue';
import ListaTorneos from './ListaTorneos.vue';
import ListaPartidos from './ListaPartidos.vue';

=======
import { ref, computed, onMounted } from 'vue';
import axios from 'axios';
import { useUsuarios } from '@/stores/usuario';
import { useRouter } from 'vue-router';
import Headerapp from '../layout/Headerapp.vue';
import headermobile from '../layout/headermobile.vue';
const documento_equipo = ref("");
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/Eventos.vue
const router = useRouter();

// Variables de estado para el nuevo modal
const modalAbierto = ref(false);
const modalTipo = ref(''); // 'crear', 'creados', o 'finalizados'

<<<<<<< HEAD:Frond-end/Barrio/src/components/Eventos.vue
// Variables existentes
const tipoSeleccionado = ref('torneos');
const selectorAbierto = ref(false);

// Título del modal basado en el tipo
const modalTitulo = computed(() => {
  switch (modalTipo.value) {
    case 'crear':
      return '¿Qué quieres crear?';
    case 'creados':
      return 'Ver Eventos Creados';
    case 'finalizados':
      return 'Ver Eventos Finalizados';
    default:
      return '';
  }
});

// Funciones para el modal
const abrirModal = (tipo) => {
  modalTipo.value = tipo;
  modalAbierto.value = true;
=======

const irACreador = (documentoCreador) => {
  router.push(`/perfiles/${documentoCreador}`);
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/Eventos.vue
};

const cerrarModal = () => {
  modalAbierto.value = false;
  modalTipo.value = '';
};

// Funciones para el selector personalizado (sin cambios)
const toggleSelector = () => {
  selectorAbierto.value = !selectorAbierto.value;
};

const seleccionarTipo = (tipo) => {
  tipoSeleccionado.value = tipo;
  selectorAbierto.value = false;
};

<<<<<<< HEAD:Frond-end/Barrio/src/components/Eventos.vue
// Cerrar dropdowns (solo el selector queda) al hacer click fuera
const handleClickOutside = (event) => {
  // Solo se necesita manejar el selector
  if (!event.target.closest('.selector-container')) {
    selectorAbierto.value = false;
=======
const getImagenUrl = (path) => {
  return path ? `http://127.0.0.1:8000/${path}` : '';
};

const irATorneos = () => {
  router.push('/torneo_creados');
};

const irAPartidos = () => {
  router.push('/partidos_creados');
};
const getTorneos = async () => {
  try {
    const idUsuario = datos.usuario.documento;
    const response = await axios.get(`http://localhost:8000/torneosDisponibles/${idUsuario}`);
    torneos.value = response.data.torneos; // Asumiendo que la respuesta tiene una propiedad 'torneos'
  } catch (error) {
    throw new Error("Error al obtener los torneos");

>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/Eventos.vue
  }
  // El modal se cierra al hacer click en el overlay gracias a @click.self
};

<<<<<<< HEAD:Frond-end/Barrio/src/components/Eventos.vue
onMounted(() => {
  document.addEventListener('click', handleClickOutside);
});

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside);
});

// Funciones de navegación
const irATorneosCreados = () => {
  router.push('/torneo_creados');
  cerrarModal();
};

const irAPartidosCreados = () => {
  router.push('/partidos_creados');
  cerrarModal();
};

const irATorneosFinalizados = () => {
  router.push('/torneos_finalizados');
  cerrarModal();
};

const irAPartidosFinalizados = () => {
  router.push('/partido_finalizados');
  cerrarModal();
};
</script>

<style scoped>
/* Estilos sin variables CSS */

/* General */
* {
  box-sizing: border-box;
}

=======

const getPartidos = async () => {
  try {
    const idUsuario = datos.usuario.documento;
    const idEquipo = datos.usuario.equipo_tiene;
    const response = await axios.get(`http://localhost:8000/listar_partidos_filtrados/${idUsuario}/${idEquipo}`);
    partidos.value = response.data;
  } catch (error) {
    throw new Error("Error al obtener los partidos");

  }
};


onMounted(async() => {
  if (partidos.value && partidos.value.length > 0 && torneos.value && torneos.value.length>0 ) {
    await getPartidos();
    await getTorneos();
    
  } else {
    throw new Error("Error al obtener");

  }
})

const verEnMapa = (ubicacion) => {
  const url = `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(ubicacion)}`;
  window.open(url, "_blank");
};
const showRules = (type, index) => {
  activeRules.value[type] = index;
};

const hideRules = (type, index) => {
  if (activeRules.value[type] === index) {
    activeRules.value[type] = null;
  }
};

// Función para unirse a un partido
const unirsePartido = async (idPartido) => {
  const idUsuario = datos.usuario.documento;
  const idEquipo = datos.usuario.equipo_tiene; // Usamos el equipo del usuario

  try {
    const solicitud = {
      id_usuario: idUsuario,
      id_equipo: idEquipo,
      id_partido: idPartido, // Aseguramos que se incluya el id_partido
    };

    const response = await axios.post(`http://localhost:8000/solicitar_unirse/`, solicitud);
    alert(response.data.mensaje); // Muestra el mensaje del backend
  } catch (error) {
    alert('tu equipo ya envio solicitud a este partido.');
  }
};
const inscribirTorneo = async (torneo) => {
  const idTorneo = torneo.id_torneo;
  const idEquipo = datos.usuario.equipo_tiene;

  try {
    const response = await axios.post(`http://localhost:8000/enviarSolicitud/${idTorneo}`, null, {
      params: {
        id_equipo: idEquipo,
      },
    });

    alert(response.data.mensaje);
  } catch (error) {
    if (error.response && error.response.data && error.response.data.detail) {
      alert("❌ " + error.response.data.detail);
    } else {
      alert("el equipo ya envio solicitud.");
    }
    console.error(error);
  }
};
const filteredTorneos = computed(() => {
  return torneos.value.filter(torneo =>
    torneo.nombre.toLowerCase().includes(searchQuery.value.toLowerCase())
  );
});

const filteredPartidos = computed(() => {
  return partidos.value.filter(partido =>
    partido.name.toLowerCase().includes(searchQuery.value.toLowerCase())
  );
});

</script>


<style scoped>
.letrass {
  font-family: 'Times New Roman', Times, serif;
  color: rgb(173, 173, 173);
}

.letra-tit {
  color: #ffffff;
  text-shadow: #ffe100 0 0 5px;
  font-family: Cambria, Cochin, Georgia, Times, 'Times New Roman', serif;
  font-size: 21px
}

.creador-info {
  display: flex;
  align-items: center;
  border-bottom: 2px white solid;

}

.search-container {
  display: flex;
  flex-direction: row;
  width: 100%;
  align-content: space-between;

  justify-content: space-between;
}

.uno_solo {
  display: flex;
  flex-direction: row;
  justify-content: flex-end;
}

>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/Eventos.vue
.main-container {
  padding: 20px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  margin-top: 2rem;
}

.buscador_torneo {
  width: 100%;
  max-width: 1200px;
  margin-bottom: 2rem;
}

.search-container {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
  align-items: center;
  justify-content: center;
  padding: 1rem;
}

/* Nuevo Contenedor para los 3 Botones */
.buttons-row {
    display: flex;
    gap: 1rem;
    flex-wrap: nowrap; /* Evita que los botones salten de línea en pantallas medianas */
    justify-content: center;
    width: 100%; /* Permite que el contenedor de botones se alinee con los demás elementos */
}

.crear-dropdown, .menu-wrapper {
    flex-grow: 1; /* Permite que los botones crezcan para ocupar el espacio disponible */
    max-width: 33.33%; /* Limita el ancho para que no se extiendan demasiado en desktop */
}

/* Estilos Título, Selector y Botones (Mantienen la corrección anterior) */
/* ... (Mantener estilos de .titulo_torneo, .selector-wrapper, .crear-btn, .menu-btn, etc.) ... */


.titulo_torneo {
  margin-top: 8rem;
  text-align: center;
  color: #FFFFFF;
  font-size: clamp(1.5rem, 4vw, 3rem);
  font-weight: 700;
  text-shadow: 0 0 20px rgba(255, 255, 255, 0.5);
  background: linear-gradient(45deg, #FFD700, #FFA500, #FFD700);
  background-size: 200% 200%;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  animation: gradient-shift 3s ease-in-out infinite;
}

<<<<<<< HEAD:Frond-end/Barrio/src/components/Eventos.vue
@keyframes gradient-shift {
  0%, 100% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
}

/* Selector personalizado */
.selector-wrapper {
=======
.buscador_torneo {
  display: flex;
  flex-direction: row;
  margin-bottom: 2%;
}

.header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 20px;

}

.search-bar {
  width: 40%;
  padding: 10px;
  font-size: 16px;
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/Eventos.vue
  position: relative;
  min-width: 200px;
}

.selector-container {
  position: relative;
  cursor: pointer;
  user-select: none;
}

.selector-display {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.875rem 1.25rem;
  background: linear-gradient(135deg, #000000 0%, #1a1a1a 100%);
  border: 2px solid #FFD700;
  border-radius: 12px;
  color: #FFFFFF;
  font-weight: 600;
  font-size: 1rem;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.selector-display:hover {
  background: linear-gradient(135deg, #1a1a1a 0%, #2a2a2a 100%);
  border-color: rgba(255, 215, 0, 0.8);
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.3);
  transform: translateY(-2px);
}

.selector-icon {
  font-size: 1.25rem;
  animation: bounce 2s infinite;
}

@keyframes bounce {
  0%, 20%, 50%, 80%, 100% { transform: translateY(0); }
  40% { transform: translateY(-5px); }
  60% { transform: translateY(-3px); }
}

.selector-text {
  flex: 1;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.selector-arrow {
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  color: #FFD700;
}

.selector-arrow.rotated {
  transform: rotate(180deg);
}

.selector-dropdown {
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  background: #000000;
  border: 2px solid #FFD700;
  border-radius: 12px;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
  z-index: 1000;
  opacity: 0;
  transform: translateY(-10px);
  pointer-events: none;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  margin-top: 0.5rem;
}

.selector-dropdown.open {
  opacity: 1;
  transform: translateY(0);
  pointer-events: all;
}

.selector-option {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem 1.25rem;
  color: #FFFFFF;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  font-weight: 500;
}

.selector-option:hover {
  background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
  color: #000000;
  transform: translateX(5px);
}

.selector-option:not(:last-child) {
  border-bottom: 1px solid rgba(255, 215, 0, 0.2);
}

.option-icon {
  font-size: 1.25rem;
}

/* Botones mejorados (Crear, Creados, Finalizados) */
.crear-btn, .menu-btn {
  display: flex;
  align-items: center;
  justify-content: center; /* Centrar el contenido dentro del botón */
  gap: 0.5rem;
  width: 100%; /* Ocupa todo el ancho de su contenedor (.crear-dropdown o .menu-wrapper) */
  padding: 0.875rem 1.5rem;
  background: linear-gradient(135deg, #000000 0%, #1a1a1a 100%);
  color: #FFD700;
  border: 2px solid #FFD700;
  border-radius: 12px;
  font-weight: 600;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  position: relative;
  overflow: hidden;
}

.crear-btn::before, .menu-btn::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 215, 0, 0.2), transparent);
  transition: left 0.5s;
}

.crear-btn:hover::before, .menu-btn:hover::before {
  left: 100%;
}

<<<<<<< HEAD:Frond-end/Barrio/src/components/Eventos.vue
.crear-btn:hover, .menu-btn:hover {
  background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
  color: #000000;
  box-shadow: 0 0 25px rgba(255, 215, 0, 0.4);
  transform: translateY(-3px);
}
=======
.view-games-button {

  background-color: #0c0452;
  color: white;
  padding: 10px 20px;
  font-size: 16px;
  border: none;
  cursor: pointer;
  transition: background-color 0.3s ease;
  border: 2px solid white;
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/Eventos.vue

.btn-icon {
  font-size: 1.25rem;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.crear-btn:hover .btn-icon, .menu-btn:hover .btn-icon {
  transform: scale(1.2) rotate(180deg);
}

.btn-text {
  font-weight: 60;
}


<<<<<<< HEAD:Frond-end/Barrio/src/components/Eventos.vue
/* Modal mejorado (Único para los 3 botones) */
=======
.card-list {
  display: flex;
  flex-direction: column;
  /* Mostrar en vertical */
  gap: 20px;
}

.card3 {
  color: white;
  width: 60vw;
  /* 60% del ancho de la vista del usuario */
  min-height: 100%;
  min-width: 150%;
  background-color: #000000;
  padding: 15px;
  box-shadow: 0px 4px 2px rgb(255, 255, 255);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  border: none;
  /* Sin bordes redondeados */
  box-sizing: border-box;
  /* Asegura que el padding no aumente el ancho total */
  overflow: hidden;
  /* Asegura que no haya bordes redondeados */
  position: relative;
  right: 10%;
  gap: 50px;
  border: solid rgb(108, 107, 107);
  margin-bottom: 30px;
}

.card-header-tor,
.card-header-match {
  display: flex;
  align-items: center;
  gap: 50px;
}

.logo-img {
  width: 15%;
  height: 15%;
  object-fit: cover;

  border: solid white;
}

.card-info-tor,
.card-info-match {
  flex-grow: 1;

  text-align: left;
  font-size: 120%;
  width: 10%;
  display: inline;
}

.rules-container {
  margin-right: 35%;
  height: auto;
  font-size: 90%;
}

.card-info-tor,
.card-info-match {
  flex-grow: 0;
  /* Elimina el crecimiento del elemento */
  text-align: left;
  font-size: 120%;
  width: auto;
  /* Elimina la ocupación total del ancho */
  display: inline-block;
  /* Solo ocupa el ancho del contenido */
}

.titulo_torneo {
  margin-top: 20%;
  text-align: center;
  text-shadow: 0 0 6px rgb(255, 255, 255);
  color: #ffffff;
  font-size: 250%;
}

.action-button-tor,
.action-button-match {
  margin-top: 10px;
  background-image: url("https://static.vecteezy.com/system/resources/thumbnails/000/549/015/small/vector-apr-2018-19.jpg");
  height: auto;
  color: white;
  padding: 10px;
  font-size: 300%;
  cursor: pointer;
  border-radius: 20px;
  margin-left: 13%;
  bottom: 35%;
  font-family: 'Times New Roman', Times, serif;
  text-shadow: 0 0 5px black;
  font-weight: bold;
  transition: all 0.3s ease;
  /* Transición suave */
  box-shadow: 0 8px 15px rgba(0, 0, 0, 0.1);
}

.action-button-tor2 {
  margin-top: 2px;
  background-color: #989898;
  height: auto;
  color: white;
  padding: 10px;
  font-size: 150%;
  cursor: pointer;
  font-family: 'Times New Roman', Times, serif;
  text-shadow: 0 0 5px black;
  font-weight: bold;
  transition: all 0.3s ease;
  box-shadow: 0 8px 15px rgba(0, 0, 0, 0.1);
  border-radius: 5px;
  /* Bordes redondeados */
}

.action-button-tor2:hover {
  background-color: #7a7a7a;
  /* Color más oscuro al pasar el cursor */
  box-shadow: 0 12px 20px rgba(0, 0, 0, 0.3);
  /* Sombra más intensa */
  transform: scale(1.05);
  /* Aumenta ligeramente el tamaño */
}

.action-button-tor3 {
  margin-top: 5px;
  background-image: url("https://static.vecteezy.com/system/resources/thumbnails/000/549/015/small/vector-apr-2018-19.jpg");
  height: auto;
  color: white;
  padding: 5px;
  font-size: 200%;
  cursor: pointer;
  margin-bottom: 10px;
  bottom: 35%;
  font-family: 'Times New Roman', Times, serif;
  text-shadow: 0 0 5px black;
  font-weight: bold;
  transition: all 0.3s ease;
  /* Transición suave */
  border-radius: 20px;
  box-shadow: 0 8px 15px rgba(0, 0, 0, 0.1);
}

/* Hover */
.action-button-tor3 {
  margin-top: 5px;
  background-image: url("https://static.vecteezy.com/system/resources/thumbnails/000/549/015/small/vector-apr-2018-19.jpg");
  height: auto;
  color: white;
  padding: 5px;
  font-size: 200%;
  cursor: pointer;
  margin-bottom: 10px;
  bottom: 35%;
  font-family: 'Times New Roman', Times, serif;
  text-shadow: 0 0 5px black;
  font-weight: bold;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  /* Transición suave */
  border-radius: 20px;
  box-shadow: 0 8px 15px rgba(0, 0, 0, 0.1);
}

/* Hover mejorado */
.action-button-tor:hover {
  transform: translateY(-3px);
  /* Efecto de elevación */
  box-shadow: 0 12px 20px rgba(255, 255, 255, 0.3);
  /* Sombra más brillante */
  text-shadow: 0 0 10px rgba(255, 255, 255, 0.8);
  /* Brillo sutil en el texto */
}

.action-button-tor3:hover {
  transform: translateY(-3px);
  /* Efecto de elevación */
  box-shadow: 0 12px 20px rgba(255, 255, 255, 0.3);
  /* Sombra más brillante */
  text-shadow: 0 0 10px rgba(255, 255, 255, 0.8);
  /* Brillo sutil en el texto */
}


.torn_boton {
  color: rgb(0, 0, 0);
  position: relative;
  border-radius: 10px;
  font-size: 150%;
  font-family: Cambria, Cochin, Georgia, Times, 'Times New Roman', serif;

}

.reglas {
  background-color: rgb(90, 90, 90);
  width: 15%;
  height: auto;
  position: absolute;
}

.titu {
  font-size: 170%;
  font-weight: bold;
  text-align: center;

  background-image: url("https://static.vecteezy.com/system/resources/thumbnails/000/549/015/small/vector-apr-2018-19.jpg");
  background-size: cover;
  /* Ajusta el tamaño de la imagen para que cubra todo el texto */
  background-clip: text;
  -webkit-background-clip: text;
  /* Para navegadores que requieren prefijo */
  color: transparent;
  /* Hace el texto transparente para mostrar el fondo */
  text-shadow: none;
  /* Elimina sombras en el texto si hay */
}

.search-input {
  font-size: 140%;
  border: 2px solid transparent;
  width: 15em;
  height: 2.5em;
  padding-left: 0.8em;
  outline: none;
  overflow: hidden;
  background-color: #f3f3f3;
  border-radius: 10px;
  transition: all 0.5s;
}

.search-input:hover,
.search-input:focus {
  border: 2px solid #4a9dec;
  box-shadow: 0px 0px 0px 7px rgb(74, 157, 236, 20%);
  background-color: white;
}

.titu2 {
  font-size: 170%;
  font-weight: bold;

  left: 300%;
  background-image: url("https://static.vecteezy.com/system/resources/thumbnails/000/549/015/small/vector-apr-2018-19.jpg");
  background-size: cover;
  /* Ajusta el tamaño de la imagen para que cubra todo el texto */
  background-clip: text;
  -webkit-background-clip: text;
  /* Para navegadores que requieren prefijo */
  color: transparent;
  /* Hace el texto transparente para mostrar el fondo */
  text-shadow: none;
}

.crear-btn {
  background-color: black;
  color: gold;
  padding: 10px 25px;
  border: 2px solid gold;
  border-radius: 10px;
  font-weight: bold;
  cursor: pointer;
  transition: background 0.3s, color 0.3s;
  z-index: 10;
  font-size: 16px;
}

.crear-btn:hover {
  background-color: gold;
  color: black;
}

>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/Eventos.vue
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
<<<<<<< HEAD:Frond-end/Barrio/src/components/Eventos.vue
  background: rgba(0, 0, 0, 0.85); /* Fondo más oscuro para enfoque */
=======
  background-color: rgba(0, 0, 0, 0.7);
  /* fondo oscuro translúcido */
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/Eventos.vue
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 2000;
  backdrop-filter: blur(8px); /* Blur más fuerte */
  animation: fadeIn 0.3s ease-out;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.modal-menu {
  /* TAMAÑO DEFINIDO Y RESPONSIVE */
  width: 90%; /* Ocupa el 90% del ancho en pantallas pequeñas */
  max-width: 400px; /* Máximo 400px en pantallas grandes */
  min-width: 280px; /* Mínimo 280px para asegurar legibilidad */
  
  background: linear-gradient(135deg, #2a2a2a 0%, #000000 100%); /* Fondo oscuro */
  border-radius: 16px; /* Borde más redondeado */
  padding: 2rem 1.5rem;
  box-shadow: 0 10px 30px rgba(255, 215, 0, 0.2), 0 0 0 4px #FFD700; /* Sombra y borde dorado visible */
  animation: slideIn 0.3s ease-out;
  border: 2px solid #FFD700; /* Borde adicional */
}

@keyframes slideIn {
  from { transform: scale(0.8) rotateX(-30deg); opacity: 0; }
  to { transform: scale(1) rotateX(0deg); opacity: 1; }
}

.modal-title {
  text-align: center;
  color: #FFFFFF; /* Título blanco */
  font-size: 1.75rem;
  font-weight: 800;
  margin-bottom: 2rem;
  padding-bottom: 0.5rem;
  border-bottom: 3px solid #FFD700; /* Separador bajo el título */
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.5);
}

/* Estilos de las Opciones del Modal (dropdown-option) */
.dropdown-option {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1.2rem 1rem; /* Más padding para que sean más grandes */
  color: #FFFFFF;
  text-decoration: none;
  font-weight: 700;
  font-size: 1.1rem;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  
  /* Borde, Sombra y Estilo para hacerlo más bonito */
  border-radius: 10px;
  margin-bottom: 1rem;
  background-color: #1a1a1a; /* Fondo para el botón */
  border: 2px solid #FFD700; /* El borde que pediste */
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.5);
  cursor: pointer;
  position: relative;
  overflow: hidden;
}

.dropdown-option:hover {
  background: linear-gradient(90deg, #FFD700 0%, #FFA500 100%);
  color: #000000;
  transform: translateY(-3px) scale(1.02); /* Efecto 3D al pasar el mouse */
  border-color: #000000;
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.5);
}

.dropdown-option span {
    z-index: 1; /* Asegura que el texto esté sobre cualquier efecto */
}

<<<<<<< HEAD:Frond-end/Barrio/src/components/Eventos.vue
.dropdown-option .option-icon {
    font-size: 1.5rem;
}

/* --- Responsive Design Corregido para los Botones --- */

/* Por defecto (Mobile First) */
@media (max-width: 768px) {
=======
.border-gold {
  border-color: gold;
}

.logo-pequeno {
  width: 50px;
  height: 50px;
  border-radius: 50px;
  border: solid rgb(255, 200, 0);
  margin-right: 10px;
  margin-bottom: 10px;
}

.equipo-info {
  display: flex;
  justify-content: center;
  align-items: center;
}

.modal-overlay2 {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.6);
  display: flex;
  align-items: center;
  justify-content: center;
  backdrop-filter: blur(8px);
}

.modal-content2 {
  margin-top: 125px;
  background: linear-gradient(135deg, #1c1c1c, #444);
  color: #fff;
  padding: 20px;
  border-radius: 10px;
  width: 400px;
  max-height: 80vh;
  /* Limita la altura del modal */
  overflow-y: auto;
  /* Agrega barra de desplazamiento vertical */
  text-align: center;
  box-shadow: 0 0 15px rgba(255, 215, 0, 0.5);
  border: 1px solid #FFD700;
}


.modal-section {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  margin: 10px 0;
  padding: 10px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 8px;
}

.modal-section2 {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin: 10px 0;
  padding: 15px;
  background: rgba(255, 255, 255, 0.15);
  border-radius: 10px;
  box-shadow: 0 0 10px rgba(255, 215, 0, 0.3);
  text-align: left;
}

.logo-modal {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  border: 2px solid #FFD700;
}

.inspect-button {
  background: none;
  color: #FFD700;
  border: 1px solid #FFD700;
  padding: 5px 10px;
  border-radius: 5px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.inspect-button:hover {
  background: #FFD700;
  color: #000;
  box-shadow: 0 0 10px #FFD700;
}

.tooltip {
  background: #333;
  color: #fff;
  padding: 5px;
  border-radius: 5px;
  font-size: 12px;
  position: absolute;
  transform: translateY(-150%);
}

.close-button2 {
  background: #FFD700;
  color: #000;
  border: none;
  padding: 10px 15px;
  border-radius: 5px;
  cursor: pointer;
  font-weight: bold;
  transition: 0.3s;
}

.close-button2:hover {
  background: #fff;
  color: #000;
  box-shadow: 0 0 10px #FFD700;
}

.titulo-detalle {
  font-size: 1.4rem;
  color: #FFD700;
  text-transform: uppercase;
  text-align: center;
  font-weight: bold;
  border-bottom: 2px solid #FFD700;
  padding-bottom: 5px;
  margin-bottom: 8px;
  letter-spacing: 1px;
}

.detalle-texto {
  font-weight: bold;
  color: #fff;
  font-size: 1rem;
}

.modal-section2 p {
  display: flex;
  justify-content: space-between;
  background: rgba(0, 0, 0, 0.3);
  padding: 8px;
  border-radius: 5px;
  box-shadow: inset 0 0 5px rgba(255, 215, 0, 0.4);
}

.modal-section2 p strong {
  color: #FFD700;
  font-size: 1rem;
  font-weight: bold;
}


.map-button {
  background: linear-gradient(45deg, #FFD700, #FFB800);
  color: #000;
  padding: 10px;
  font-size: 1rem;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-weight: bold;
  margin-top: 10px;
  transition: 0.3s ease-in-out;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
}

.map-button:hover {
  background: linear-gradient(45deg, #FFB800, #FFD700);
  transform: scale(1.05);
  box-shadow: 0 0 10px rgba(255, 215, 0, 0.6);
}

.let {
  color: rgb(255, 255, 255);
  font-size: 1.1rem;
  /* Tamaño de letra más grande */
  font-weight: bold;
  /* Negrita */
  text-transform: uppercase;
  /* Convertir el texto en mayúsculas */
  text-shadow: 2px 2px 5px rgba(255, 242, 0, 0.5);
  /* Sombra roja suave */
  letter-spacing: 1px;
  /* Espaciado entre letras */
  font-family: 'Poppins', sans-serif;
  /* Fuente moderna */
}

.dettt {

  color: #ffffff;
  /* Dorado */
  font-size: 1.1rem;
  /* Más grande que los demás textos */
  font-weight: bold;
  /* Negrita */
  text-transform: uppercase;
  /* Convertir en mayúsculas */
  text-shadow: 3px 3px 8px rgba(255, 215, 0, 0.8);
  /* Sombra más fuerte */
  font-family: 'Poppins', sans-serif;
  /* Fuente elegante */
  text-align: center;
  /* Centrado */
  display: block;
  /* Para ocupar toda la línea */
  margin-bottom: 10px;
  /* Espaciado debajo */
  border-radius: 8px;
  /* Bordes redondeados */


}

.imagen-cancha-modal {
  width: 100%;
  max-height: 250px;
  object-fit: cover;
  border-radius: 10px;
  margin-top: 10px;
}

@media (max-width: 767px) {
  .search-container {
    flex-direction: column;
    align-items: center;
  }

  .titulo_torneo {
    font-size: 150%;
  }

  .view-games-button {
    margin-top: 10px;
  }

  .uno_solo {
    flex-direction: column;
    align-items: center;
  }

  .buscador_torneo {
    width: 100%;
    justify-content: center;
  }

  .search-input {
    width: 100%;
    font-size: 120%;
  }

  .crear-btn {
    width: 100%;
    text-align: center;
  }
}

@media (min-width: 768px) and (max-width: 1024px) {
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/Eventos.vue
  .main-container {
    padding: 1rem;
    margin-top: 1rem;
    gap: 2rem;
  }

  .titulo_torneo {
    margin-top: 6rem;
    font-size: 2rem;
  }

  .search-container {
    /* Aquí permitimos que el contenedor principal siga siendo columna */
    flex-direction: column;
    gap: 1rem;
    padding: 1.5rem 1rem;
  }
  
  .selector-wrapper {
      width: 100%;
  }

  .buttons-row {
    flex-direction: column; /* Forzamos que los botones se apilen en mobile */
    gap: 1rem;
  }
  
  .crear-dropdown,
  .menu-wrapper {
    width: 100%;
    max-width: unset; /* Deshacemos la limitación de max-width */
  }

  .selector-display,
  .crear-btn,
  .menu-btn {
    justify-content: center;
    padding: 1rem;
    width: 100%;
  }

  .modal-menu {
    margin: 1rem;
    width: calc(100% - 2rem);
    max-width: 400px;
  }
}

/* Small Mobile (Solo Iconos) */
@media (max-width: 480px) {
  .titulo_torneo {
    font-size: 1.5rem;
    margin-top: 4rem;
  }
  
  .buttons-row {
    flex-direction: row; /* Aquí los ponemos en fila, solo con iconos, para ahorrar espacio */
    flex-wrap: nowrap;
    width: 100%;
    justify-content: space-between;
  }
  
  .crear-dropdown,
  .menu-wrapper {
    flex-grow: 1; /* Crecen equitativamente */
  }

  .btn-text {
    display: none; /* Ocultamos el texto para dejar solo el icono */
  }

  .crear-btn,
  .menu-btn {
    min-width: 60px;
    padding: 0.75rem; /* Ajuste de padding para que sean más pequeños */
  }
}

<<<<<<< HEAD:Frond-end/Barrio/src/components/Eventos.vue
/* Desktop/Tablet (Botones uno al lado del otro) */
@media (min-width: 769px) {
    .search-container {
      /* Volvemos a la fila para escritorio */
      flex-direction: row;
      justify-content: space-between;
    }
    
    .selector-wrapper {
        margin-right: auto; /* Empuja el selector a la izquierda */
        max-width: 250px; /* Limita el tamaño del selector */
    }

    .buttons-row {
        flex-direction: row;
        width: auto; /* Dejamos que el ancho se ajuste al contenido */
        flex-grow: 0; /* No obligamos a que crezca innecesariamente */
    }
    
    /* Aseguramos que los botones de menú se vean bien en fila */
    .crear-dropdown, .menu-wrapper {
        max-width: unset;
        flex-grow: 1;
        flex-basis: 0;
    }

    .btn-text {
        display: block; /* Aseguramos que el texto se vea en desktop */
    }
=======
.proximamente {
  font-size: 0.75rem;
  font-style: italic;
  color: #aaa;
  margin-left: 0.5rem;
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/Eventos.vue
}
</style>