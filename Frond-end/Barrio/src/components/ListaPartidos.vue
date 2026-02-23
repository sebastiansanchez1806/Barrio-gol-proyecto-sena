<template>
  <div class="matches-container">
    <h2 class="section-title">Partidos Disponibles</h2>

    <input v-model="searchQuery" type="text" placeholder="Buscar partidos..." class="search-input" />

    <div v-if="filteredPartidos.length > 0" class="wide-cards-list">
      <div v-for="item in filteredPartidos" :key="item.id_partido" class="wide-match-card">
        <div class="card-background-overlay" :style="{ backgroundImage: 'url(' + getImagenUrl(item.imagen_cancha) + ')' }"></div>

        <div class="card-content-grid">
          <div class="column main-info">
            <img :src="getImagenUrl(item.logomatch)" alt="Logo del partido" class="match-logo-wide round-logo" />
            <h3 class="match-name">{{ item.name }}</h3>
            <p class="part">PARTIDO</p>
            <p class="match-id">ID: {{ item.id_partido }}</p>
            <p class="apuesta-tag">${{ formatearMoneda(item.apuesta) }}</p>
          </div>

          <div class="column details-column">
            <div class="detail-group">
              <span class="label">Lugar:</span>
              <p class="text-detail">{{ item.lugar }}</p>
            </div>
            <div class="detail-group">
              <span class="label">Hora:</span>
              <p class="text-detail">{{ formatearHora(item.hora) }}</p>
            </div>
            <div class="detail-group">
              <span class="label">Tipo:</span>
              <p class="text-detail">{{ item.tipo_futbol }}</p>
            </div>
          </div>

          <div class="column teams-info">
            <div class="team-creator-group">
              <span class="label">Creador:</span>
              <div class="info-with-logo">
                <img :src="getImagenUrl(item.creador.nombre)" alt="Logo del Creador" class="small-logo" />
                <p class="text-detail creator-name">{{ item.creador.logo }}</p>
              </div>
            </div>
            <div class="team-creator-group">
              <span class="label">Equipo Local:</span>
              <div class="info-with-logo">
                <img :src="getImagenUrl(item.equipo_local.logo)" alt="Logo del Equipo" class="small-logo" />
                <p class="text-detail team-name">{{ item.equipo_local.nombre }}</p>
              </div>
            </div>
          </div>

          <div class="column actions-column">
            <button class="button secondary-button" @click="verDetalles(item)">Ver Detalles</button>
            <button
              :class="['button', {
                'no-team-button': idEquipo === 0,
                'sent-request-button': idEquipo !== 0 && item.solicitud_enviada,
                'primary-button': idEquipo !== 0 && !item.solicitud_enviada
              }]"
              @click="idEquipo === 0 ? mostrarMensajeUnirseEquipo() : (item.solicitud_enviada ? null : unirsePartido(item.id_partido))"
              :disabled="idEquipo === 0 || item.solicitud_enviada"
            >
              <span v-if="idEquipo === 0">Únete a un equipo para jugar</span>
              <span v-else-if="item.solicitud_enviada">Solicitud Enviada</span>
              <span v-else>Unirse al Partido</span>
            </button>
          </div>
        </div>
      </div>
    </div>

    <p v-else-if="filteredPartidos.length === 0 && searchQuery !== ''" class="no-results-message">No se encontraron partidos que coincidan con la búsqueda.</p>
    <p v-else-if="filteredPartidos.length === 0 && searchQuery === ''" class="no-results-message">No hay partidos disponibles en este momento.</p>

    <div v-if="mostrarModal && partidoSeleccionado" class="modal-overlay" @click.self="cerrarModal">
      <div class="modal-content">
        <h2 class="modal-title">Detalles del Partido</h2>

        <div class="modal-section-grid">
          <div class="modal-detail-group">
            <strong class="detail-label">Partido:</strong>
            <img :src="getImagenUrl(partidoSeleccionado.logomatch)" alt="Logo del Partido" class="modal-image round-logo" />
            <p class="detail-text">{{ partidoSeleccionado.name }}</p>
          </div>

          <div class="modal-detail-group">
            <strong class="detail-label">Creador:</strong>
            <img :src="getImagenUrl(partidoSeleccionado.creador.nombre)" alt="Logo del Creador" class="modal-image round-logo" />
            <button class="inspect-button" @click="irACreador(partidoSeleccionado.creador.documento)" @mouseover="tooltipCreador = true" @mouseleave="tooltipCreador = false">
              {{ partidoSeleccionado.creador.logo }}
            </button>
            <span v-if="tooltipCreador" class="tooltip">Inspeccionar</span>
          </div>

          <div class="modal-detail-group">
            <strong class="detail-label">Equipo Local:</strong>
            <img :src="getImagenUrl(partidoSeleccionado.equipo_local.logo)" alt="Logo del Equipo Local" class="modal-image round-logo" />
            <button class="inspect-button" @click="irAEquipo(partidoSeleccionado.equipo_local.id)" @mouseover="tooltipEquipo = true" @mouseleave="tooltipEquipo = false">
              <strong class="team-name">{{ partidoSeleccionado.equipo_local.nombre }}</strong>
            </button>
            <span v-if="tooltipEquipo" class="tooltip">Inspeccionar</span>
          </div>
        </div>

        <div class="modal-full-width-section">
          <strong class="section-heading">Información Adicional:</strong>
          <ul class="details-list">
            <li><strong>ID:</strong> <span>{{ partidoSeleccionado.id_partido }}</span></li>
            <li><strong>Hora:</strong> <span>{{ formatearHora(partidoSeleccionado.hora) }}</span></li>
            <li><strong>Lugar:</strong> <span>{{ partidoSeleccionado.lugar }}</span></li>
            <li><strong>Día:</strong> <span>{{ partidoSeleccionado.dia }}</span></li>
            <li><strong>Apuesta:</strong> <span>${{ formatearMoneda(partidoSeleccionado.apuesta) }}</span></li>
            <li><strong>Tipo:</strong> <span>{{ partidoSeleccionado.tipo_futbol }}</span></li>
            <li><strong>Categoría:</strong> <span>{{ partidoSeleccionado.categoria }}</span></li>
            <li><strong>Cómo Llegar:</strong> <span>{{ partidoSeleccionado.como_llegar }}</span></li>
            <li><strong>Ubicación:</strong> <span>{{ partidoSeleccionado.ubicacionpartido }}</span></li>
          </ul>
        </div>
        <div class="modal-full-width-section">
          <div class="rules-content">
            <h3 class="rules-title">Reglas:</h3>
            <p class="rules-text">{{ partidoSeleccionado.reglas }}</p>
          </div>
        </div>
        <div class="modal-full-width-section">
          <strong class="section-heading">Cancha:</strong>
          <img
            :src="getImagenUrl(partidoSeleccionado.imagen_cancha)"
            alt="Imagen de la Cancha"
            class="field-image-modal zoomable"
            @click="zoomImage(getImagenUrl(partidoSeleccionado.imagen_cancha))"
          />
          <button class="map-button" @click="verEnMapa(partidoSeleccionado.ubicacionpartido)">
            <i class="fas fa-map-marker-alt"></i> Ver ubicación en mapa
          </button>
        </div>

        <div class="modal-actions">
          <button
            :class="['button', {
              'no-team-button': idEquipo === 0,
              'sent-request-button': idEquipo !== 0 && partidoSeleccionado.solicitud_enviada,
              'primary-button': idEquipo !== 0 && !partidoSeleccionado.solicitud_enviada
            }]"
            @click="idEquipo === 0 ? mostrarMensajeUnirseEquipo() : (partidoSeleccionado.solicitud_enviada ? null : unirsePartido(partidoSeleccionado.id_partido))"
            :disabled="idEquipo === 0 || partidoSeleccionado.solicitud_enviada"
          >
            <span v-if="idEquipo === 0">Únete a un equipo para jugar</span>
            <span v-else-if="partidoSeleccionado.solicitud_enviada">Solicitud Enviada</span>
            <span v-else>Unirse al Partido</span>
          </button>
          <button class="button close-button" @click="cerrarModal">Cerrar</button>
        </div>
      </div>
    </div>

    <div v-if="showZoomedImage" class="zoomed-image-overlay" @click.self="closeZoomedImage">
      <img :src="currentZoomedImageUrl" alt="Imagen de la Cancha Ampliada" class="zoomed-image" />
      <button class="close-zoom-button" @click="closeZoomedImage">X</button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import axios from 'axios';
import { useUsuarios } from '@/stores/usuario';
import { useRouter } from 'vue-router';
import Swal from 'sweetalert2';

const partidos = ref([]);
const searchQuery = ref('');
const datos = useUsuarios();
const router = useRouter();
const mostrarModal = ref(false);
const partidoSeleccionado = ref(null);
const tooltipCreador = ref(false);
const tooltipEquipo = ref(false);

const showZoomedImage = ref(false);
const currentZoomedImageUrl = ref('');

const idEquipo = computed(() => datos.usuario.equipo_tiene);

const getImagenUrl = (path) => {
  return path ? `http://127.0.0.1:8000/${path}` : 'https://via.placeholder.com/200x80?text=No+Image';
};

// Función para formatear moneda con separador de miles
const formatearMoneda = (valor) => {
  if (!valor && valor !== 0) return '0';
  return Number(valor).toLocaleString('es-CO');
};

// Función para formatear hora en formato colombiano con AM/PM
const formatearHora = (hora) => {
  if (!hora) return 'N/A';
  
  // Si la hora viene en formato HH:MM o HH:MM:SS
  const partes = hora.split(':');
  if (partes.length >= 2) {
    let horas = parseInt(partes[0]);
    const minutos = partes[1];
    const periodo = horas >= 12 ? 'PM' : 'AM';
    
    // Convertir a formato 12 horas
    if (horas === 0) {
      horas = 12;
    } else if (horas > 12) {
      horas = horas - 12;
    }
    
    return `${horas}:${minutos} ${periodo}`;
  }
  
  return hora;
};

const irACreador = (documentoCreador) => {
  if (documentoCreador) {
    router.push(`/perfiles/${documentoCreador}`);
  } else {
    Swal.fire({
      icon: 'info',
      title: 'Información no disponible',
      text: 'El documento del creador no está disponible.',
      confirmButtonText: 'OK'
    });
  }
};

const irAEquipo = (idEquipo) => {
  if (idEquipo) {
    router.push(`/inspeccion_equipo/${idEquipo}`);
  } else {
    Swal.fire({
      icon: 'info',
      title: 'Información no disponible',
      text: 'El ID del equipo no está disponible.',
      confirmButtonText: 'OK'
    });
  }
};

const verDetalles = (item) => {
  partidoSeleccionado.value = item;
  mostrarModal.value = true;
};

const cerrarModal = () => {
  mostrarModal.value = false;
  partidoSeleccionado.value = null;
};

const zoomImage = (imageUrl) => {
  currentZoomedImageUrl.value = imageUrl;
  showZoomedImage.value = true;
};

const closeZoomedImage = () => {
  showZoomedImage.value = false;
  currentZoomedImageUrl.value = '';
};

const getPartidos = async () => {
  try {
    const idUsuario = datos.usuario.documento;
    const equipoId = datos.usuario.equipo_tiene || 0;
    const response = await axios.get(`http://localhost:8000/listar_partidos_filtrados/${idUsuario}/${equipoId}`);
    partidos.value = response.data;
  } catch (error) {
    console.error('Error al obtener los partidos:', error);
    if (error.response && error.response.status === 404) {
      partidos.value = [];
    } else {
      Swal.fire({
        icon: 'error',
        title: 'Error de carga',
        text: 'No se pudieron cargar los partidos. Intenta de nuevo más tarde.',
        confirmButtonText: 'OK'
      });
    }
  }
};

const verEnMapa = (ubicacion) => {
  if (ubicacion) {
    const url = `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(ubicacion)}`;
    window.open(url, "_blank");
  } else {
    Swal.fire({
      icon: 'info',
      title: 'Ubicación no disponible',
      text: 'La ubicación del partido no está especificada.',
      confirmButtonText: 'OK'
    });
  }
};

const mostrarMensajeUnirseEquipo = () => {
  Swal.fire({
    icon: 'warning',
    title: '¡No tienes equipo!',
    text: 'Para unirte a un partido, primero debes pertenecer a un equipo. Visita la sección de equipos.',
    confirmButtonText: 'Entendido'
  });
};

const unirsePartido = async (idPartido) => {
  if (idEquipo.value === 0 || partidoSeleccionado.value?.solicitud_enviada) {
    return;
  }

  const confirmacion = await Swal.fire({
    title: '¿Estás seguro?',
    text: 'Se enviará una solicitud al creador del partido para unirte. Deberá esperar su aprobación.',
    icon: 'question',
    showCancelButton: true,
    confirmButtonText: 'Sí, enviar solicitud',
    cancelButtonText: 'Cancelar'
  });

  if (confirmacion.isConfirmed) {
    try {
      const solicitud = {
        id_usuario: datos.usuario.documento,
        id_equipo: idEquipo.value,
        id_partido: idPartido,
      };

      const response = await axios.post(`http://localhost:8000/solicitar_unirse/`, solicitud);

      Swal.fire({
        icon: 'success',
        title: '¡Solicitud enviada!',
        text: response.data.mensaje || 'Tu solicitud para unirte al partido ha sido enviada exitosamente. ¡Mantente atento a la respuesta!',
        confirmButtonText: 'OK'
      });
      getPartidos();
    } catch (error) {
      console.error('Error al unirse al partido:', error);
      let mensajeError = 'Hubo un error al intentar enviar tu solicitud para unirte al partido.';

      if (error.response && error.response.data) {
        mensajeError = error.response.data.detail || error.response.data;
      }

      Swal.fire({
        icon: 'error',
        title: 'Error',
        text: mensajeError,
        confirmButtonText: 'OK'
      });
    }
  } else {
    Swal.fire({
      icon: 'info',
      title: 'Solicitud cancelada',
      text: 'No se envió la solicitud para unirte al partido.',
      confirmButtonText: 'OK'
    });
  }
};

const filteredPartidos = computed(() => {
  if (!searchQuery.value) {
    return partidos.value;
  }
  const query = searchQuery.value.toLowerCase();
  return partidos.value.filter(partido =>
    partido.name.toLowerCase().includes(query) ||
    partido.lugar.toLowerCase().includes(query) ||
    partido.tipo_futbol.toLowerCase().includes(query) ||
    (partido.creador.logo && partido.creador.logo.toLowerCase().includes(query)) ||
    (partido.creador.documento && String(partido.creador.documento).includes(query)) ||
    (partido.equipo_local.nombre && partido.equipo_local.nombre.toLowerCase().includes(query)) ||
    String(partido.id_partido).includes(query)
  );
});

onMounted(() => {
  getPartidos();
});
</script>

<style scoped>
/* SweetAlert2 Custom Theme */
:global(.swal2-popup) {
  background: linear-gradient(135deg, #222, #333) !important;
  color: #fff !important;
  border: 2px solid #FFD700 !important;
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.4), 0 0 30px rgba(0, 0, 0, 0.7) !important;
  border-radius: 15px !important;
}

:global(.swal2-title) {
  color: #FFD700 !important;
  font-weight: bold !important;
  text-shadow: 1px 1px 5px rgba(255, 215, 0, 0.5) !important;
}

:global(.swal2-html-container) {
  color: #DDD !important;
  font-size: 1.1rem !important;
}

:global(.swal2-icon) {
  border-color: #FFD700 !important;
}
:global(.swal2-success [class^=swal2-success-line][class$=long]) {
  background-color: #FFD700 !important;
}
:global(.swal2-success [class^=swal2-success-line][class$=tip]) {
  background-color: #FFD700 !important;
}
:global(.swal2-success-circular-line-left) {
  background-color: transparent !important;
}
:global(.swal2-success-circular-line-right) {
  background-color: transparent !important;
}
:global(.swal2-success-fix) {
  background-color: transparent !important;
}
:global(.swal2-warning) {
  color: #FFA500 !important;
  border-color: #FFA500 !important;
}
:global(.swal2-warning .swal2-warning-ring) {
  border-color: #FFA500 !important;
}
:global(.swal2-error) {
  color: #dc3545 !important;
  border-color: #dc3545 !important;
}

:global(.swal2-confirm) {
  background: linear-gradient(90deg, #FFD700, #FFA500) !important;
  color: #000 !important;
  font-weight: bold !important;
  border-radius: 8px !important;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.4) !important;
  transition: all 0.2s ease-in-out !important;
}
:global(.swal2-confirm:hover) {
  background: linear-gradient(90deg, #FFA500, #FFD700) !important;
  transform: translateY(-2px) !important;
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.6) !important;
}

:global(.swal2-cancel) {
  background-color: #555 !important;
  color: #fff !important;
  font-weight: bold !important;
  border-radius: 8px !important;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.3) !important;
  transition: all 0.2s ease-in-out !important;
}
:global(.swal2-cancel:hover) {
  background-color: #777 !important;
  transform: translateY(-2px) !important;
  box-shadow: 0 6px 15px rgba(0, 0, 0, 0.5) !important;
}

/* Contenedor principal */
.matches-container {
  background-image: url('https://png.pngtree.com/background/20210714/original/pngtree-football-pitch-stadium-grass-picture-image_1223938.jpg');
  background-size: cover;
  background-position: center;
  min-height: 100vh;
  padding: 30px 20px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 25px;
  color: #fff;
  font-family: 'Roboto', sans-serif;
  text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.7);
}

/* Títulos y Mensajes */
.section-title {
  font-size: 3.5rem;
  font-weight: 900;
  background: linear-gradient(45deg, #DAA520, #fffefa);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  text-shadow: 0 0 30px rgba(218, 165, 32, 0.5);
  margin-bottom: 2rem;
  letter-spacing: 2px;
}

.no-results-message {
  text-align: center;
  color: #CCC;
  margin-top: 30px;
  font-style: italic;
  font-size: 1.2rem;
  background-color: rgba(0, 0, 0, 0.6);
  padding: 15px;
  border-radius: 12px;
}

/* Buscador */
.search-input {
  font-size: 1.3rem;
  border: 2px solid #FFD700;
  width: clamp(250px, 40vw, 400px);
  padding: 0.9em 1.2em;
  outline: none;
  background-color: rgba(255, 255, 255, 0.1);
  border-radius: 30px;
  transition: all 0.4s ease;
  color: #FFF;
  box-shadow: 0 0 10px rgba(255, 215, 0, 0.4);
  margin-top: -10px;
  margin-bottom: 30px;
}

.search-input::placeholder {
  color: #DDD;
}

.search-input:hover,
.search-input:focus {
  border-color: #FFD700;
  box-shadow: 0 0 0 8px rgba(255, 215, 0, 0.2), 0 0 20px rgba(255, 215, 0, 0.6);
  background-color: rgba(255, 255, 255, 0.25);
  transform: translateY(-2px);
}

/* Listado de Tarjetas */
.wide-cards-list {
  display: flex;
  flex-direction: column;
  gap: 25px;
  width: 100%;
  max-width: 1600px;
  padding: 0 20px;
}

/* Tarjeta de Partido */
.wide-match-card {
  position: relative;
  background: #1A1A1A;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6), 0 0 20px rgba(255, 215, 0, 0.4);
  min-height: 180px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: transform 0.3s ease-in-out, box-shadow 0.3s ease-in-out, border 0.3s ease-in-out;
  border: 2px solid transparent;
  box-shadow: inset 0 0 0 2px rgba(255, 215, 0, 0.2);
  border: solid white 1px;
}

.wide-match-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 18px 45px rgba(0, 0, 0, 0.8), 0 0 30px rgba(255, 215, 0, 0.7);
  border: 2px solid #FFD700;
  box-shadow: inset 0 0 15px rgba(255, 215, 0, 0.7);
}

/* Fondo de cancha */
.card-background-overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-size: cover;
  background-position: center;
  opacity: 0.2;
  z-index: 0;
  filter: brightness(0.6) grayscale(0.5);
  transition: opacity 0.3s ease;
}

.wide-match-card:hover .card-background-overlay {
  opacity: 0.3;
}

/* Grid de contenido */
.card-content-grid {
  position: relative;
  z-index: 1;
  display: grid;
  grid-template-columns: 1.5fr 1fr 1fr 0.8fr;
  gap: 25px;
  width: 100%;
  padding: 20px 30px;
  align-items: center;
}

/* Columnas */
.column {
  display: flex;
  flex-direction: column;
  gap: 10px;
  text-align: center;
  height: 100%;
  justify-content: center;
}

/* Columna Principal */
.column.main-info {
  align-items: center;
  gap: 12px;
}

/* Logo principal */
.match-logo-wide {
  width: 90px;
  height: 90px;
  object-fit: cover;
  border-radius: 50%;
  border: 4px solid #FFD700;
  background-color: rgba(0, 0, 0, 0.6);
  padding: 5px;
  box-shadow: 0 0 15px rgba(255, 215, 0, 0.6), 0 0 25px rgba(0, 0, 0, 0.7);
  transition: transform 0.2s ease-in-out;
}

.match-logo-wide:hover {
  transform: scale(1.05);
}

/* Nombre del partido */
.match-name {
  font-size: 2.2rem;
  font-weight: 800;
  background-image: url("https://static.vecteezy.com/system/resources/thumbnails/000/549/015/small/vector-apr-2018-19.jpg");
  background-size: cover;
  background-position: center;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  color: transparent;
  margin-bottom: 0;
  letter-spacing: 1.5px;
  text-shadow: none;
  line-height: 1.2;
}

.part {
  font-size: 90%;
  color: #ffa600;
  font-family: 'Franklin Gothic Medium', 'Arial Narrow', Arial, sans-serif;
  margin: 0;
}

/* ID del partido - NUEVO */
.match-id {
  font-size: 1rem;
  color: #FFD700;
  font-weight: 700;
  background-color: rgba(0, 0, 0, 0.5);
  padding: 5px 12px;
  border-radius: 15px;
  border: 1px solid #FFD700;
  margin: 5px 0;
  letter-spacing: 0.5px;
}

/* Apuesta */
.apuesta-tag {
  background: linear-gradient(45deg, #FFD700, #FFA500);
  color: #222;
  padding: 8px 18px;
  border-radius: 25px;
  font-size: 1.15rem;
  font-weight: 900;
  box-shadow: 0 5px 20px rgba(255, 215, 0, 0.6);
  margin-top: 8px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

/* Columna de Detalles */
.column.details-column {
  align-items: flex-start;
  border-left: 1px dashed rgba(255, 255, 255, 0.2);
  padding-left: 20px;
}

.detail-group {
  display: flex;
  flex-direction: column;
  gap: 2px;
  text-align: left;
}

.label {
  color: #EEE;
  font-weight: bold;
  font-size: 0.9rem;
  text-transform: uppercase;
  white-space: nowrap;
  opacity: 0.9;
}

.text-detail {
  color: #FFF;
  font-size: 1.1rem;
  font-weight: 500;
}

/* Columna de Equipos */
.column.teams-info {
  align-items: flex-start;
  border-left: 1px dashed rgba(255, 255, 255, 0.2);
  padding-left: 20px;
}

.team-creator-group {
  display: flex;
  flex-direction: column;
  gap: 5px;
  text-align: left;
}

.info-with-logo {
  display: flex;
  align-items: center;
  gap: 10px;
}

.small-logo {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  border: 2px solid #FFD700;
  object-fit: cover;
  background-color: rgba(0, 0, 0, 0.4);
}

.creator-name,
.team-name {
  font-weight: bold;
  color: #FFF;
  font-size: 1rem;
  text-align: left;
}

/* Columna de Acciones */
.column.actions-column {
  align-items: center;
  gap: 12px;
  border-left: 1px dashed rgba(255, 255, 255, 0.2);
  padding-left: 20px;
}

/* Botones */
.button {
  padding: 12px 25px;
  font-size: 1.05rem;
  border-radius: 12px;
  cursor: pointer;
  font-weight: bold;
  transition: all 0.3s ease-in-out;
  border: none;
  text-align: center;
  text-decoration: none;
  width: 100%;
  max-width: 200px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
}

.primary-button {
  background-image: url("https://static.vecteezy.com/system/resources/thumbnails/000/549/015/small/vector-apr-2018-19.jpg");
  background-size: cover;
  background-position: center;
  color: #000;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.4);
  position: relative;
  overflow: hidden;
}

.primary-button:hover {
  transform: translateY(-4px) scale(1.03);
  box-shadow: 0 10px 25px rgba(255, 215, 0, 0.7);
  background-size: 120%;
  background-position: center 20%;
}

.secondary-button {
  background-color: #555;
  color: #FFF;
}

.secondary-button:hover {
  background-color: #777;
  transform: translateY(-4px) scale(1.03);
  box-shadow: 0 10px 20px rgba(0, 0, 0, 0.6);
}

.no-team-button {
  background: linear-gradient(90deg, #6A1B9A, #9C27B0);
  color: #FFF;
  cursor: not-allowed;
  box-shadow: 0 4px 15px rgba(106, 27, 154, 0.4);
}

.no-team-button:hover {
  background: linear-gradient(90deg, #9C27B0, #6A1B9A);
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(106, 27, 154, 0.6);
}

.sent-request-button {
  background-color: rgba(100, 100, 100, 0.3);
  color: #eee;
  cursor: not-allowed;
  box-shadow: inset 0 0 10px rgba(0, 0, 0, 0.5);
  border: 1px solid rgba(200, 200, 200, 0.2);
}

.sent-request-button:hover {
  background-color: rgba(100, 100, 100, 0.5);
  box-shadow: inset 0 0 12px rgba(0, 0, 0, 0.7);
}

/* Modal */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.75);
  display: flex;
  align-items: center;
  justify-content: center;
  backdrop-filter: blur(12px);
  z-index: 1000;
}

.modal-content {
  background: linear-gradient(135deg, #222, #333);
  color: #fff;
  padding: 30px;
  border-radius: 20px;
  width: clamp(350px, 80vw, 700px);
  max-height: 90vh;
  overflow-y: auto;
  text-align: center;
  box-shadow: 0 0 35px rgba(255, 215, 0, 0.7), 0 0 60px rgba(0, 0, 0, 0.9);
  border: 2px solid #FFD700;
  display: flex;
  flex-direction: column;
  gap: 25px;
}

.modal-title {
  font-size: 2.8rem;
  color: #FFD700;
  font-weight: bold;
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.7);
  margin-bottom: 20px;
  text-transform: uppercase;
  letter-spacing: 1px;
  border-bottom: 2px solid rgba(255, 215, 0, 0.5);
  padding-bottom: 10px;
}

.modal-section-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
  gap: 20px;
  margin-bottom: 20px;
}

.modal-detail-group {
  background: rgba(255, 255, 255, 0.08);
  border-radius: 15px;
  padding: 15px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  box-shadow: inset 0 0 12px rgba(255, 215, 0, 0.3);
  border: 1px solid rgba(255, 215, 0, 0.4);
}

.detail-label {
  color: #FFD700;
  font-size: 1.2rem;
  font-weight: bold;
  text-transform: uppercase;
  text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.7);
}

.detail-text {
  color: #FFF;
  font-size: 1.1rem;
  font-weight: normal;
}

.modal-image {
  width: 70px;
  height: 70px;
  border-radius: 50%;
  border: 3px solid #FFD700;
  object-fit: cover;
  background-color: rgba(0, 0, 0, 0.4);
}

.inspect-button {
  background: none;
  color: #FFD700;
  border: 1px solid #FFD700;
  padding: 8px 15px;
  border-radius: 25px;
  cursor: pointer;
  transition: all 0.3s ease;
  font-weight: bold;
  position: relative;
}

.inspect-button:hover {
  background: #FFD700;
  color: #000;
  box-shadow: 0 0 18px #FFD700;
  transform: scale(1.08);
}

.tooltip {
  background: #333;
  color: #fff;
  padding: 7px 10px;
  border-radius: 8px;
  font-size: 0.9rem;
  position: absolute;
  bottom: 105%;
  left: 50%;
  transform: translateX(-50%);
  white-space: nowrap;
  opacity: 0;
  visibility: hidden;
  transition: opacity 0.3s ease, visibility 0.3s ease;
  z-index: 10;
}

.inspect-button:hover .tooltip {
  opacity: 1;
  visibility: visible;
}

.modal-full-width-section {
  background: rgba(255, 255, 255, 0.05);
  border-radius: 15px;
  padding: 20px;
  margin-bottom: 20px;
  text-align: left;
  box-shadow: inset 0 0 18px rgba(0, 0, 0, 0.5);
}

.section-heading {
  font-size: 1.6rem;
  color: #FFD700;
  text-transform: uppercase;
  font-weight: bold;
  border-bottom: 1px dashed rgba(255, 215, 0, 0.5);
  padding-bottom: 8px;
  margin-bottom: 15px;
  display: block;
  text-align: center;
}

.details-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.details-list li {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

.details-list li:last-child {
  border-bottom: none;
}

.details-list li strong {
  color: #CCC;
  font-weight: 600;
  min-width: 120px;
}

.details-list li span {
  color: #FFF;
  font-weight: normal;
  text-align: right;
  flex-grow: 1;
}

.field-image-modal {
  width: 100%;
  max-height: 300px;
  object-fit: cover;
  border-radius: 15px;
  margin-top: 15px;
  border: 2px solid #FFD700;
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.5);
  cursor: zoom-in;
  transition: transform 0.2s ease-in-out;
}

.field-image-modal.zoomable:hover {
  transform: scale(1.01);
}

.map-button {
  background: linear-gradient(45deg, #FFD700, #FFB800);
  color: #000;
  padding: 12px 20px;
  font-size: 1.1rem;
  border: none;
  border-radius: 12px;
  cursor: pointer;
  font-weight: bold;
  margin-top: 20px;
  transition: 0.3s ease-in-out;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  box-shadow: 0 8px 20px rgba(255, 215, 0, 0.4);
}

.map-button:hover {
  background: linear-gradient(45deg, #FFB800, #FFD700);
  transform: scale(1.06);
  box-shadow: 0 0 25px rgba(255, 215, 0, 0.8);
}

.map-button i {
  font-size: 1.3em;
}

.modal-actions {
  display: flex;
  justify-content: center;
  gap: 20px;
  margin-top: 20px;
}

.close-button {
  background-color: #666;
  color: #FFF;
}

.close-button:hover {
  background-color: #888;
}

.round-logo {
  border-radius: 50% !important;
  object-fit: cover !important;
}

/* Reglas */
.rules-content {
  border: 1px solid #555555;
  padding: 15px;
  margin-top: 10px;
  border-radius: 8px;
  max-height: 300px;
  overflow-y: auto;
}

.rules-title {
  color: #DAA520;
  font-size: 1.2em;
  font-weight: bold;
  margin-bottom: 10px;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.rules-text {
  color: #FFFFFF;
  font-size: 1em;
  line-height: 1.7;
  margin-bottom: 0;
}

.rules-content::-webkit-scrollbar {
  width: 10px;
}

.rules-content::-webkit-scrollbar-track {
  background: #333333;
  border-radius: 10px;
}

.rules-content::-webkit-scrollbar-thumb {
  background: #666666;
  border-radius: 10px;
}

.rules-content::-webkit-scrollbar-thumb:hover {
  background: #888888;
}

/* Zoom imagen */
.zoomed-image-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.9);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
  backdrop-filter: blur(15px);
}

.zoomed-image {
  max-width: 90%;
  max-height: 90%;
  object-fit: contain;
  border: 5px solid #FFD700;
  border-radius: 20px;
  box-shadow: 0 0 40px rgba(255, 215, 0, 0.8), 0 0 60px rgba(0, 0, 0, 0.9);
  animation: fadeInZoom 0.3s ease-out;
}

.close-zoom-button {
  position: absolute;
  top: 20px;
  right: 30px;
  background-color: #FFD700;
  color: #000;
  border: none;
  border-radius: 50%;
  width: 50px;
  height: 50px;
  font-size: 1.8rem;
  font-weight: bold;
  cursor: pointer;
  box-shadow: 0 5px 15px rgba(255, 215, 0, 0.5);
  transition: all 0.3s ease;
  z-index: 2001;
}

.close-zoom-button:hover {
  background-color: #FFA500;
  transform: rotate(90deg) scale(1.1);
  box-shadow: 0 8px 20px rgba(255, 215, 0, 0.8);
}

@keyframes fadeInZoom {
  from {
    opacity: 0;
    transform: scale(0.8);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

/* RESPONSIVE - Tablet */
@media (max-width: 1200px) {
  .section-title {
    font-size: 3rem;
  }
  
  .card-content-grid {
    grid-template-columns: 1fr 1fr;
    gap: 20px;
    padding: 20px;
  }
  
  .column {
    text-align: left;
    padding-left: 0;
    border-left: none;
    gap: 8px;
  }
  
  .column.main-info {
    grid-column: span 2;
    flex-direction: row;
    justify-content: space-around;
    align-items: center;
    text-align: center;
    flex-wrap: wrap;
  }
  
  .column.main-info .match-logo-wide {
    width: 80px;
    height: 80px;
  }
  
  .column.main-info .match-name {
    font-size: 1.9rem;
    flex-basis: 100%;
  }
  
  .column.main-info .part,
  .column.main-info .match-id,
  .column.main-info .apuesta-tag {
    flex-basis: auto;
  }
  
  .column.main-info .apuesta-tag {
    font-size: 1rem;
    padding: 6px 15px;
  }

  .column.details-column,
  .column.teams-info {
    align-items: flex-start;
    gap: 10px;
    padding-left: 10px;
  }
  
  .info-with-logo {
    justify-content: flex-start;
  }
  
  .column.actions-column {
    grid-column: span 2;
    flex-direction: row;
    justify-content: space-around;
    gap: 15px;
  }
  
  .button {
    max-width: none;
    flex: 1;
  }
}

/* RESPONSIVE - Mobile */
@media (max-width: 768px) {
  .matches-container {
    padding: 20px 10px;
    gap: 20px;
  }
  
  .section-title {
    font-size: 2.5rem;
    margin-bottom: 1.5rem;
  }
  
  .search-input {
    width: 90vw;
    font-size: 1.1rem;
    padding: 0.8em 1em;
  }
  
  .wide-cards-list {
    padding: 0 5px;
    gap: 20px;
  }
  
  .wide-match-card {
    min-height: auto;
    border-radius: 15px;
  }
  
  .card-content-grid {
    grid-template-columns: 1fr;
    gap: 20px;
    padding: 20px 15px;
  }
  
  .column {
    text-align: center;
    padding: 0;
    border-left: none;
    gap: 10px;
  }
  
  .column.main-info {
    grid-column: span 1;
    flex-direction: column;
    align-items: center;
    text-align: center;
    padding-bottom: 20px;
    border-bottom: 2px dashed rgba(255, 215, 0, 0.3);
  }
  
  .match-logo-wide {
    width: 85px;
    height: 85px;
  }
  
  .match-name {
    font-size: 1.9rem;
    margin-top: 10px;
  }
  
  .part {
    font-size: 85%;
    margin: 5px 0;
  }
  
  .match-id {
    font-size: 0.95rem;
    padding: 6px 14px;
  }
  
  .apuesta-tag {
    font-size: 1.05rem;
    padding: 8px 16px;
    margin-top: 5px;
  }
  
  .column.details-column,
  .column.teams-info {
    grid-column: span 1;
    align-items: center;
    text-align: center;
    padding: 20px 0;
    border-bottom: 1px dashed rgba(255, 255, 255, 0.15);
    gap: 15px;
  }
  
  .detail-group,
  .team-creator-group {
    width: 100%;
    align-items: center;
    text-align: center;
  }
  
  .label {
    font-size: 0.85rem;
    text-align: center;
  }
  
  .text-detail {
    font-size: 1rem;
    text-align: center;
  }
  
  .info-with-logo {
    flex-direction: row;
    justify-content: center;
    gap: 12px;
  }
  
  .small-logo {
    width: 45px;
    height: 45px;
  }
  
  .creator-name,
  .team-name {
    font-size: 0.95rem;
  }
  
  .column.actions-column {
    grid-column: span 1;
    flex-direction: column;
    align-items: center;
    gap: 12px;
    padding-top: 15px;
    border-bottom: none;
  }
  
  .button {
    font-size: 0.95rem;
    padding: 12px 20px;
    width: 100%;
    max-width: 280px;
  }
  
  /* Modal mobile */
  .modal-content {
    width: 95vw;
    padding: 25px 20px;
    max-height: 85vh;
  }
  
  .modal-section-grid {
    grid-template-columns: 1fr;
    gap: 15px;
  }
  
  .modal-title {
    font-size: 2.2rem;
  }
  
  .detail-label {
    font-size: 1.1rem;
  }
  
  .detail-text {
    font-size: 1rem;
  }
  
  .modal-image {
    width: 60px;
    height: 60px;
  }
  
  .details-list li {
    flex-direction: row;
    justify-content: space-between;
    flex-wrap: wrap;
  }
  
  .details-list li strong {
    min-width: 100px;
    flex-basis: 40%;
  }
  
  .details-list li span {
    flex-basis: 55%;
    text-align: right;
  }
  
  .zoomed-image {
    max-width: 95%;
    max-height: 85%;
  }
  
  .close-zoom-button {
    top: 10px;
    right: 10px;
    width: 45px;
    height: 45px;
    font-size: 1.6rem;
  }
}

/* RESPONSIVE - Small Mobile */
@media (max-width: 480px) {
  .section-title {
    font-size: 2rem;
    letter-spacing: 1px;
  }
  
  .search-input {
    font-size: 1rem;
    padding: 0.7em 0.9em;
  }
  
  .match-logo-wide {
    width: 75px;
    height: 75px;
  }
  
  .match-name {
    font-size: 1.6rem;
    letter-spacing: 1px;
  }
  
  .part {
    font-size: 80%;
  }
  
  .match-id {
    font-size: 0.9rem;
    padding: 5px 12px;
  }
  
  .apuesta-tag {
    font-size: 0.95rem;
    padding: 7px 14px;
  }
  
  .label {
    font-size: 0.8rem;
  }
  
  .text-detail {
    font-size: 0.9rem;
  }
  
  .small-logo {
    width: 40px;
    height: 40px;
  }
  
  .creator-name,
  .team-name {
    font-size: 0.85rem;
  }
  
  .button {
    font-size: 0.85rem;
    padding: 10px 16px;
  }
  
  .modal-content {
    padding: 20px 15px;
  }
  
  .modal-title {
    font-size: 1.8rem;
  }
  
  .section-heading {
    font-size: 1.3rem;
  }
  
  .details-list li {
    flex-direction: column;
    align-items: flex-start;
    gap: 5px;
  }
  
  .details-list li strong {
    min-width: auto;
    flex-basis: auto;
  }
  
  .details-list li span {
    flex-basis: auto;
    text-align: left;
  }
  
  .map-button {
    font-size: 1rem;
    padding: 10px 18px;
  }
}
</style>