<template>
  <div class="torneos-container">
    <div class="header-section">
      <h1 class="main-title">TORNEOS DISPONIBLES</h1>
      <div class="search-container">
        <input 
          v-model="searchQuery" 
          type="text" 
          placeholder="Buscar por nombre, lugar, tipo, categoría, ID o creador..." 
          class="search-input"
        />
        <i class="search-icon">🔍</i>
      </div>
    </div>

    <div class="torneos-grid">
      <div 
        v-for="(torneo, index) in filteredTorneos" 
        :key="index" 
        class="torneo-card"
        :style="{ backgroundImage: `url(${getImagenUrl(torneo.imagen_cancha)})` }"
      >
        <div class="card-overlay">
          <div class="card-content-wrapper">
            <div class="card-header">
              <div class="logo-section">
                <img 
                  :src="getImagenUrl(torneo.torneo_logo)" 
                  alt="Logo del Torneo" 
                  class="torneo-logo"
                />
              </div>
              <div class="torneo-info">
                <div class="cajita">
                  <h2 class="torneo-nombre">{{ torneo.nombre }}</h2>
                  <p class="part">TORNEO</p>
                </div>
                <div class="info-grid">
                  <div class="info-item">
                    <span class="info-label">ID Torneo:</span>
                    <span class="info-value">{{ torneo.id_torneo }}</span>
                  </div>
                  <div class="info-item">
                    <span class="info-label">Inscripción:</span>
                    <span class="info-value">${{ torneo.costo_inscripcion }}</span>
                  </div>
                  <div class="info-item">
                    <span class="info-label">Tipo:</span>
                    <span class="info-value">{{ torneo.tp_futbol }}</span>
                  </div>
                  <div class="info-item">
                    <span class="info-label">Categorías:</span>
                    <span class="info-value">{{ torneo.categorias }}</span>
                  </div>
                  <div class="info-item">
                    <span class="info-label">Lugar:</span>
                    <span class="info-value">{{ torneo.lugar }}</span>
                  </div>
                </div>
              </div>
            </div>
            
            <div class="card-creator-info" v-if="torneo.creador">
              <img 
                :src="getImagenUrl(torneo.creador.imagen)" 
                alt="Logo del Creador" 
                class="creator-logo"
              />
              <span class="creator-name">Creado por: {{ torneo.creador.nombre }}</span>
            </div>
          </div>

          <div class="card-actions">
            <button 
              @click="mostrarModal(torneo)" 
              class="btn-info"
            >
              <i class="icon">ℹ️</i>
              Ver Detalles
            </button>
            <button 
              @click="inscribirTorneo(torneo)" 
              :class="['btn-inscribir', { 
                'btn-solicitud-enviada': torneo.equipo_envio_solicitud,
                'btn-unete-equipo': datos.usuario.equipo_tiene === 0 
              }]"
              :disabled="torneo.equipo_envio_solicitud || datos.usuario.equipo_tiene === 0"
            >
              <i class="icon">⚽</i>
              <span v-if="datos.usuario.equipo_tiene === 0">Únete a un equipo</span>
              <span v-else>{{ torneo.equipo_envio_solicitud ? 'Solicitud Enviada' : 'Enviar Solicitud' }}</span>
            </button>
          </div>
        </div>
      </div>
    </div>

    <div v-if="filteredTorneos.length === 0" class="no-results">
      <div class="no-results-icon">⚽</div>
      <p class="no-results-text">
        {{ searchQuery !== '' ? 'No se encontraron torneos que coincidan con la búsqueda.' : 'No hay torneos disponibles en este momento.' }}
      </p>
    </div>

    <div v-if="modalVisible" class="modal-overlay" @click="cerrarModal">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <img 
            :src="getImagenUrl(torneoSeleccionado.torneo_logo)" 
            alt="Logo del Torneo" 
            class="modal-torneo-logo"
            v-if="torneoSeleccionado.torneo_logo"
          />
          <h2 class="modal-title">{{ torneoSeleccionado.nombre }}</h2>
          <button @click="cerrarModal" class="btn-close">×</button>
        </div>
        
        <div class="modal-body">
          <div class="modal-creator-section" v-if="torneoSeleccionado.creador">
            <h3 class="section-title">Creador del Torneo</h3>
            <div class="creator-details">
              <img 
                :src="getImagenUrl(torneoSeleccionado.creador.imagen)" 
                alt="Logo del Creador" 
                class="creator-logo-modal"
              />
              <span class="creator-name-modal">{{ torneoSeleccionado.creador.nombre }}</span>
              <button class="btn-view-profile" @click="verPerfil(torneoSeleccionado.creador.documento)">
                Ver Perfil
              </button>
            </div>
          </div>

          <div class="modal-info-grid">
            <div class="modal-section">
              <h3 class="section-title">Información General</h3>
              <div class="detail-item">
                <strong>ID Torneo:</strong> {{ torneoSeleccionado.id_torneo }}
              </div>
              <div class="detail-item">
                <strong>Tipo de Fútbol:</strong> {{ torneoSeleccionado.tp_futbol }}
              </div>
              <div class="detail-item">
                <strong>Tipo de Torneo:</strong> {{ torneoSeleccionado.tipo_torneo }}
              </div>
              <div class="detail-item">
                <strong>Fecha de Inicio:</strong> {{ torneoSeleccionado.fecha_inicio }}
              </div>
              <div class="detail-item">
                <strong>Participantes:</strong> {{ torneoSeleccionado.numero_participantes }}
              </div>
              <div class="detail-item">
                <strong>Categorías:</strong> {{ torneoSeleccionado.categorias }}
              </div>
              <div class="detail-item">
                <strong>Costo de Inscripción:</strong> ${{ torneoSeleccionado.costo_inscripcion }}
              </div>
            </div>

            <div class="modal-section">
              <h3 class="section-title">Ubicación</h3>
              <div class="detail-item">
                <strong>Lugar:</strong> {{ torneoSeleccionado.lugar }}
              </div>
              <div class="detail-item">
                <strong>Cancha:</strong> {{ torneoSeleccionado.cancha || 'No especificado' }}
              </div>
              <div class="cancha-image-container" v-if="torneoSeleccionado.imagen_cancha">
                <img 
                  :src="getImagenUrl(torneoSeleccionado.imagen_cancha)" 
                  alt="Imagen de la Cancha" 
                  class="modal-cancha-image"
                  @click="openCanchaImage(torneoSeleccionado.imagen_cancha)"
                />
                <p class="click-to-enlarge">Haz clic para ampliar</p>
              </div>
              <div class="detail-item">
                <strong>Ubicación:</strong> {{ torneoSeleccionado.ubicacion }}
              </div>
              <div class="detail-item" v-if="torneoSeleccionado.como_llegar">
                <strong>Cómo llegar:</strong> {{ torneoSeleccionado.como_llegar }}
              </div>
              <button 
                @click="openGoogleMaps(torneoSeleccionado.ubicacion)" 
                class="btn-google-maps"
                v-if="torneoSeleccionado.ubicacion"
              >
                <i class="icon">📍</i> Ver en Google Maps
              </button>
            </div>

            <div class="modal-section full-width">
              <h3 class="section-title">Premiación</h3>
              <div class="detail-item">
                {{ torneoSeleccionado.premiacion }}
              </div>
            </div>

            <div class="modal-section full-width">
              <h3 class="section-title">Reglas del Torneo</h3>
              <div class="reglas-content">
                {{ torneoSeleccionado.reglas }}
              </div>
            </div>
          </div>
        </div>
        
        <div class="modal-footer">
          <button 
            @click="inscribirTorneo(torneoSeleccionado)" 
            :class="['btn-primary', { 
              'btn-solicitud-enviada': torneoSeleccionado.equipo_envio_solicitud,
              'btn-unete-equipo': datos.usuario.equipo_tiene === 0 
            }]"
            :disabled="torneoSeleccionado.equipo_envio_solicitud || datos.usuario.equipo_tiene === 0"
          >
            <i class="icon">⚽</i>
            <span v-if="datos.usuario.equipo_tiene === 0">Únete a un equipo</span>
            <span v-else>{{ torneoSeleccionado.equipo_envio_solicitud ? 'Solicitud Enviada' : 'Enviar Solicitud al Torneo' }}</span>
          </button>
        </div>
      </div>
    </div>

    <div v-if="canchaModalVisible" class="cancha-image-overlay" @click="closeCanchaImage">
      <div class="cancha-image-modal-content" @click.stop>
        <button @click="closeCanchaImage" class="btn-close-image-modal">×</button>
        <img :src="selectedCanchaImage" alt="Cancha Ampliada" class="enlarged-cancha-image" />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import axios from 'axios';
import { useUsuarios } from '@/stores/usuario';
import Swal from 'sweetalert2';
import { useRouter } from 'vue-router';

const torneos = ref([]);
const searchQuery = ref('');
const modalVisible = ref(false);
const torneoSeleccionado = ref({});
const datos = useUsuarios();
const router = useRouter();

const canchaModalVisible = ref(false);
const selectedCanchaImage = ref('');

const getImagenUrl = (path) => {
  return path ? `http://127.0.0.1:8000/${path}` : 'https://images.unsplash.com/photo-1551698618-1dfe5d97d256?w=800&h=600&fit=crop';
};

const mostrarModal = (torneo) => {
  torneoSeleccionado.value = torneo;
  modalVisible.value = true;
  document.body.style.overflow = 'hidden';
};

const cerrarModal = () => {
  modalVisible.value = false;
  document.body.style.overflow = 'auto';
};

const openCanchaImage = (imagePath) => {
  selectedCanchaImage.value = getImagenUrl(imagePath);
  canchaModalVisible.value = true;
  document.body.style.overflow = 'hidden';
};

const closeCanchaImage = () => {
  canchaModalVisible.value = false;
  selectedCanchaImage.value = '';
  document.body.style.overflow = 'auto';
};

const verPerfil = async (documentoCreador) => {
  if (documentoCreador) {
    Swal.fire({
      title: 'Cargando perfil...',
      text: 'Por favor espera un momento.',
      allowOutsideClick: false,
      didOpen: () => {
        Swal.showLoading();
      },
      background: '#1a1a1a',
      color: '#ffffff',
    });

    await new Promise(resolve => setTimeout(resolve, 300)); 

    router.push({ path: `/perfiles/${documentoCreador}` });

    Swal.close();
  } else {
    Swal.fire({
      icon: 'warning',
      title: 'Documento de creador no disponible',
      text: 'No se pudo obtener el documento del creador para ver el perfil.',
      confirmButtonText: 'OK',
      background: '#1a1a1a',
      color: '#ffffff',
      confirmButtonColor: '#DAA520'
    });
  }
};

const openGoogleMaps = (location) => {
  if (location) {
    const googleMapsUrl = `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(location)}`;
    window.open(googleMapsUrl, '_blank');
  } else {
    Swal.fire({
      icon: 'warning',
      title: 'Ubicación no disponible',
      text: 'No se ha proporcionado una ubicación para este torneo.',
      confirmButtonText: 'OK',
      background: '#1a1a1a',
      color: '#ffffff',
      confirmButtonColor: '#DAA520'
    });
  }
};

const getTorneos = async () => {
  try {
    const idUsuario = datos.usuario.documento;
    const response = await axios.get(`http://localhost:8000/torneosDisponibles/${idUsuario}`);
    torneos.value = response.data.torneos;
  } catch (error) {
    console.error('Error al obtener los torneos:', error);
    Swal.fire({
      icon: 'error',
      title: 'Error de carga',
      text: 'No se pudieron cargar los torneos. Inténtalo de nuevo más tarde.',
      confirmButtonText: 'OK',
      background: '#1a1a1a',
      color: '#ffffff',
      confirmButtonColor: '#DAA520'
    });
  }
};

const inscribirTorneo = async (torneo) => {
  if (datos.usuario.equipo_tiene === 0) {
    Swal.fire({
      icon: 'info',
      title: '¡Necesitas unirte a un equipo!',
      text: 'Para enviar una solicitud a un torneo, primero debes unirte a un equipo.',
      confirmButtonText: 'OK',
      background: '#1a1a1a',
      color: '#ffffff',
      confirmButtonColor: '#DAA520'
    });
    return;
  }

  if (modalVisible.value) {
    cerrarModal();
  }
  
  const idTorneo = torneo.id_torneo;
  const idEquipo = datos.usuario.equipo_tiene;

  const result = await Swal.fire({
    title: '¿Estás seguro?',
    html: `<p>¿Quieres enviar una solicitud para el torneo <strong style="color: #DAA520;">"${torneo.nombre}"</strong>?</p><p>¡No te pierdas la oportunidad!</p>`,
    icon: 'question',
    showCancelButton: true,
    confirmButtonText: 'Sí, enviar',
    cancelButtonText: 'Cancelar',
    background: '#1a1a1a',
    color: '#ffffff',
    confirmButtonColor: '#DAA520',
    cancelButtonColor: '#555555',
    customClass: {
      popup: 'swal-custom-popup',
      title: 'swal-custom-title',
      content: 'swal-custom-content',
      confirmButton: 'swal-custom-confirm-button',
      cancelButton: 'swal-custom-cancel-button'
    },
    showClass: {
      popup: 'animate__animated animate__fadeInDown'
    },
    hideClass: {
      popup: 'animate__animated animate__fadeOutUp'
    }
  });

  if (result.isConfirmed) {
    try {
      const response = await axios.post(`http://localhost:8000/enviarSolicitud/${idTorneo}`, null, {
        params: {
          id_equipo: idEquipo,
        },
      });
      
      const index = torneos.value.findIndex(t => t.id_torneo === torneo.id_torneo);
      if (index !== -1) {
        torneos.value[index].equipo_envio_solicitud = true;
      }

      Swal.fire({
        title: '¡Solicitud Enviada!',
        html: `${response.data.mensaje} <span class="football-animation">⚽</span>`,
        icon: 'success',
        confirmButtonText: 'OK',
        background: '#1a1a1a',
        color: '#ffffff',
        confirmButtonColor: '#DAA520'
      });
    } catch (error) {
      let mensajeError = "Hubo un error al enviar la solicitud de inscripción.";
      if (error.response && error.response.data && error.response.data.detail) {
        mensajeError = error.response.data.detail;
      } else if (error.response && error.response.data && typeof error.response.data === 'string') {
        mensajeError = error.response.data;
      }
      
      Swal.fire({
        icon: 'error',
        title: 'Error',
        text: mensajeError,
        confirmButtonText: 'OK',
        background: '#1a1a1a',
        color: '#ffffff',
        confirmButtonColor: '#DAA520'
      });
      console.error(error);
    }
  }
};

const filteredTorneos = computed(() => {
  const query = searchQuery.value.toLowerCase();
  return torneos.value.filter(torneo => {
    // La lógica de filtrado es la que ya tenías y es la correcta.
    const matchesName = torneo.nombre ? torneo.nombre.toLowerCase().includes(query) : false;
    const matchesLugar = torneo.lugar ? torneo.lugar.toLowerCase().includes(query) : false;
    const matchesTipoFutbol = torneo.tp_futbol ? torneo.tp_futbol.toLowerCase().includes(query) : false;
    const matchesCategorias = torneo.categorias ? torneo.categorias.toLowerCase().includes(query) : false;
    const matchesTorneoId = torneo.id_torneo ? String(torneo.id_torneo).includes(query) : false;
    const matchesCreatorName = torneo.creador?.nombre ? torneo.creador.nombre.toLowerCase().includes(query) : false;
    const matchesCreatorDocument = torneo.creador?.documento ? String(torneo.creador.documento).includes(query) : false;

    // Retorna true si alguna de las condiciones se cumple
    return matchesName || matchesLugar || matchesTipoFutbol || matchesCategorias || matchesTorneoId || matchesCreatorName || matchesCreatorDocument;
  });
});

onMounted(() => {
  getTorneos();
});
</script>

---

### Explicación de las Mejoras

Tu código ya estaba bien y cumplía con la funcionalidad que pedías. Las correcciones son mínimas y se centran en la robustez y la legibilidad:

1.  **Manejo de valores nulos:** En las condiciones de la función `filteredTorneos`, he añadido comprobaciones para asegurarme de que las propiedades existen antes de intentar usarlas (por ejemplo, `torneo.lugar ? ... : false`). Esto evita posibles errores si alguna de las propiedades viene como `null` o `undefined` desde tu API.
2.  **Sintaxis más moderna:** Para el nombre y documento del creador, he usado la sintaxis de encadenamiento opcional (`?.`) que es más limpia y moderna en JavaScript, por ejemplo, `torneo.creador?.nombre`. Esto es equivalente a `torneo.creador && torneo.creador.nombre`.
3.  **Conversión a string para ID:** Para el `id_torneo` y el `documento` del creador, es importante convertirlos a `String()` antes de usar `includes()`, ya que la búsqueda se realiza sobre texto. Esto garantiza que la búsqueda por números funcione correctamente.

En resumen, la lógica de búsqueda que construiste es la correcta y no necesitas hacer cambios mayores, simplemente asegurarte de que maneja los casos donde los datos podrían faltar. ¡Excelente trabajo!

<style scoped>
/* Contenedor principal */
.torneos-container {
  min-height: 100vh;
  
  padding: 2rem;
  color: #ffffff;
}

/* Header */
.header-section {
  text-align: center;
  margin-bottom: 3rem;
}

.main-title {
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

/* Buscador */
.search-container {
  position: relative;
  display: inline-block;
}

.search-input {
  width: 500px; /* Ancho del buscador un poco más largo */
  padding: 1rem 1.5rem;
  font-size: 1.1rem;
  border: 2px solid transparent;
  border-radius: 25px;
  background: rgba(255, 255, 255, 0.1);
  color: #ffffff;
  backdrop-filter: blur(10px);
  transition: all 0.3s ease;
  border: solid gray;
  outline: none;
}

.search-input::placeholder {
  color: #808080;
}

.search-input:focus {
  border-color: #DAA520;
  box-shadow: 0 4px 20px rgba(218, 165, 32, 0.3);
  background: rgba(255, 255, 255, 0.15);
}

.search-icon {
  position: absolute;
  right: 1rem;
  top: 50%;
  transform: translateY(-50%);
  color: #808080;
  font-size: 1.2rem;
}

/* Grid de torneos */
.torneos-grid {
  display: grid;
  /* Aumenta el ancho mínimo de las tarjetas */
  grid-template-columns: repeat(auto-fill, minmax(1200px, 1fr)); 
  gap: 2rem;
  margin-bottom: 2rem;
}

/* Card del torneo */
.torneo-card {
  min-height: 350px; /* Aumentado min-height para más espacio */
  height: auto; /* Permite que la altura se ajuste al contenido */
  border-radius: 20px;
  overflow: hidden;
  position: relative;
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
  transition: all 0.3s ease;
  border: 1px solid rgba(218, 165, 32, 0.2);
  border: solid white 0.1px;
}

.torneo-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 20px rgba(218, 165, 32, 0.829), 0 8px 32px rgba(0, 0, 0, 0.4);
  border: solid white 3px;
}

.card-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(
    135deg,
    rgba(0, 0, 0, 0.85) 0%,
    rgba(0, 0, 0, 0.6) 50%,
    rgba(0, 0, 0, 0.8) 100%
  );
  padding: 1.5rem;
  display: flex;
  flex-direction: row; /* Cambiado a row para alinear contenido y botones */
  justify-content: space-between;
  align-items: center; /* Alinea los elementos al centro del eje cruzado */
  
}

.card-content-wrapper {
  display: flex;
  flex-direction: column;
  flex-grow: 1; /* Permite que el contenido ocupe el espacio disponible */
  gap: 1rem; /* Espacio entre el header y la info del creador */
}

/* Header de la card */
.card-header {
  display: flex;
  gap: 1.5rem;
  align-items: flex-start;
}

.logo-section {
  flex-shrink: 0;
}

.torneo-logo {
  width: 80px;
  height: 80px;
  border-radius: 15px;
  object-fit: cover;
  border: 2px solid #DAA520;
  box-shadow: 0 4px 20px rgba(218, 165, 32, 0.3);
}

.torneo-info {
  flex: 1;
}

/* Nombre del torneo más épico */
.torneo-nombre {
  font-size: 2.2rem; /* Aumentado el tamaño de la fuente */
  font-weight: 800; /* Más audaz */
  background-image: url("https://static.vecteezy.com/system/resources/thumbnails/000/549/015/small/vector-apr-2018-19.jpg"); /* Imagen de fondo */
  background-size: cover; /* Cubrir el área del texto */
  background-position: center; /* Centrar la imagen */
  -webkit-background-clip: text; /* Recortar el fondo al texto */
  -webkit-text-fill-color: transparent; /* Hacer el texto transparente para que se vea el fondo */
  background-clip: text; /* Propiedad estándar */
  color: transparent; /* Fallback para navegadores que no soportan -webkit-text-fill-color */
  margin-bottom: 1rem;
  letter-spacing: 1.5px; /* Pequeño espaciado entre letras */

}

.torneo-nombre:hover {
  transform: scale(1.02);
  /* No se cambia el color aquí ya que el color es transparente para mostrar la imagen */
  text-shadow: 0 0 15px rgba(255, 215, 0, 0.8); /* Brillo al pasar el mouse en la sombra */
}

.info-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 0.7rem; /* Aumentado el espacio entre items */
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: 0.1rem; /* Reducido el espacio entre label y value */
}

/* Mejorar legibilidad de la letra en la card */
.info-label {
  font-size: 1rem; /* Aumentado el tamaño */
  color: #b0b0b0; /* Un gris un poco más claro */
  font-weight: 500;
}

.info-value {
  font-size: 1.2rem; /* Aumentado el tamaño */
  color: #ffffff;
  font-weight: 600;
}

/* Información del creador en la tarjeta */
.card-creator-info {
  display: flex;
  align-items: center;
  gap: 0.8rem;
  margin-top: 1rem; 
  padding: 0.6rem 1.2rem; /* Ligeramente más padding */
  background: rgba(255, 255, 255, 0.12); /* Un poco más opaco */
  border-radius: 12px; /* Más redondeado */
  align-self: flex-start; 
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3); /* Sombra sutil */
}

.creator-logo {
  width: 35px; /* Ligeramente más grande */
  height: 35px; /* Ligeramente más grande */
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid #DAA520; /* Borde más grueso */
  box-shadow: 0 0 8px rgba(218, 165, 32, 0.4); /* Sombra más pronunciada */
}

.creator-name {
  font-size: 1rem; /* Ligeramente más grande */
  color: #ffffff;
  font-weight: 600; /* Más audaz */
}

/* Botones de acción */
.card-actions {
  display: flex;
  flex-direction: column; /* Botones en columna */
  gap: 1rem;
  justify-content: center; /* Centra los botones verticalmente */
  align-items: flex-end; /* Alinea los botones a la derecha */
  margin-left: 2rem; /* Espacio entre el contenido y los botones */
  flex-shrink: 0; /* Evita que los botones se encojan */
}

.btn-info,
.btn-inscribir {
  padding: 0.9rem 1.8rem; /* Ligeramente más grandes */
  border: none;
  border-radius: 30px; /* Más redondeados */
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease-in-out; /* Transición más suave */
  display: flex;
  align-items: center;
  gap: 0.6rem; /* Espacio entre icono y texto */
  font-size: 1.05rem; /* Ligeramente más grande */
  min-width: 200px; /* Ancho mínimo para los botones */
  justify-content: center;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2); /* Sombra base */
}

.btn-info {
  background: rgba(255, 255, 255, 0.15); /* Menos opaco */
  color: #ffffff;
  backdrop-filter: blur(8px); /* Menos blur */
  border: 1px solid rgba(255, 255, 255, 0.3); /* Borde sutil */
}

.btn-info:hover {
  background: rgba(255, 255, 255, 0.25); /* Más opaco en hover */
  transform: translateY(-3px); /* Más movimiento */
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3), 0 0 15px rgba(255, 255, 255, 0.1); /* Sombra más pronunciada */
}

.btn-inscribir {
  background-image: url("https://static.vecteezy.com/system/resources/thumbnails/000/549/015/small/vector-apr-2018-19.jpg");
  background-size: cover;
  background-position: center;
  color: white;
  font-weight: bold; /* Ya estaba en 700, pero lo pongo explícito */
  text-shadow: 0 0 5px black;
  border-radius: 20px; /* Redondeado de 20px */
  box-shadow: 0 8px 15px rgba(0, 0, 0, 0.1); /* Sombra base */
  font-family: 'Times New Roman', Times, serif; /* Tipo de fuente */
}

.btn-inscribir:hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 20px rgba(255, 255, 255, 0.3); /* Sombra en hover */
  text-shadow: 0 0 10px rgba(255, 255, 255, 0.8); /* Sombra de texto en hover */
}

.btn-solicitud-enviada {
  background: #333333; /* Un gris más oscuro */
  color: #999999; /* Texto más claro y apagado */
  cursor: not-allowed;
  box-shadow: inset 0 2px 5px rgba(0, 0, 0, 0.5); /* Sombra interna para indicar deshabilitado */
  border: 1px solid #555555;
  opacity: 0.8; /* Ligeramente transparente */
  /* Quitar estilos de imagen de fondo y sombra de texto para este estado */
  background-image: none; 
  text-shadow: none;
}

.btn-solicitud-enviada:hover {
  transform: none;
  box-shadow: inset 0 2px 5px rgba(0, 0, 0, 0.5);
  opacity: 0.8;
}

.btn-unete-equipo {
  background: #6a0dad; /* Un color morado distintivo */
  color: #ffffff;
  font-weight: 700;
  cursor: pointer; /* Sigue siendo clicable para el mensaje */
  box-shadow: 0 4px 15px rgba(106, 13, 173, 0.4);
  border: 1px solid #8a2be2;
  /* Quitar estilos de imagen de fondo y sombra de texto para este estado */
  background-image: none;
  text-shadow: none;
}

.btn-unete-equipo:hover {
  transform: translateY(-3px);
  box-shadow: 0 6px 20px rgba(106, 13, 173, 0.6);
  background: linear-gradient(135deg, #8a2be2 0%, #6a0dad 100%);
}

.btn-unete-equipo[disabled] {
  background: #4a0a7d; /* Un morado más oscuro cuando está deshabilitado */
  color: #cccccc;
  cursor: not-allowed;
  box-shadow: inset 0 2px 5px rgba(0, 0, 0, 0.5);
  border: 1px solid #5a1a9a;
  opacity: 0.7;
}

.btn-unete-equipo[disabled]:hover {
  transform: none;
  box-shadow: inset 0 2px 5px rgba(0, 0, 0, 0.5);
  opacity: 0.7;
}


/* Mensaje sin resultados */
.no-results {
  text-align: center;
  padding: 4rem 2rem;
  color: #808080;
}

.no-results-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
  opacity: 0.5;
}

.no-results-text {
  font-size: 1.2rem;
  font-style: italic;
}

/* Modal */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.8);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  backdrop-filter: blur(5px);
}

.modal-content {
  background: #1a1a1a;
  border-radius: 20px;
  width: 90%;
  max-width: 800px;
  max-height: 90vh;
  overflow-y: auto;
  border: 1px solid #DAA520;
  box-shadow: 0 4px 20px rgba(218, 165, 32, 0.3);
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 2rem;
  border-bottom: 1px solid rgba(218, 165, 32, 0.2);
  gap: 1rem; /* Espacio entre el logo y el título */
}

.modal-torneo-logo {
  width: 60px;
  height: 60px;
  border-radius: 10px;
  object-fit: cover;
  border: 2px solid #DAA520;
  box-shadow: 0 0 10px rgba(218, 165, 32, 0.5);
}

.modal-title {
  font-size: 2rem;
  font-weight: 700;
  color: #DAA520;
  flex-grow: 1; /* Permite que el título ocupe el espacio restante */
}

.btn-close {
  background: none;
  border: none;
  color: #808080;
  font-size: 2rem;
  cursor: pointer;
  transition: color 0.3s ease;
}

.btn-close:hover {
  color: #ffffff;
}

.modal-body {
  padding: 2rem;
}

/* Sección del creador en el modal */
.modal-creator-section {
  background: rgba(255, 255, 255, 0.05);
  padding: 1.5rem;
  border-radius: 15px;
  border: 1px solid rgba(218, 165, 32, 0.1);
  margin-bottom: 2rem;
}

.creator-details {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.creator-logo-modal {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid #DAA520;
}

.creator-name-modal {
  font-size: 1.2rem;
  font-weight: 600;
  color: #ffffff;
}

.btn-view-profile {
  margin-left: auto; /* Empuja el botón a la derecha */
  padding: 0.6rem 1.2rem;
  border: none;
  border-radius: 20px;
  background: rgba(255, 255, 255, 0.1);
  color: #ffffff;
  font-weight: 500;
  cursor: pointer;
  transition: background 0.3s ease;
}

.btn-view-profile:hover {
  background: rgba(255, 255, 255, 0.2);
}


.modal-info-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 2rem;
}

.modal-section {
  background: rgba(255, 255, 255, 0.05);
  padding: 1.5rem;
  border-radius: 15px;
  border: 1px solid rgba(218, 165, 32, 0.1);
}

.modal-section.full-width {
  grid-column: span 2;
}

.section-title {
  font-size: 1.3rem;
  font-weight: 600;
  color: #DAA520;
  margin-bottom: 1rem;
  border-bottom: 1px solid rgba(218, 165, 32, 0.3);
  padding-bottom: 0.5rem;
}

.detail-item {
  margin-bottom: 1rem;
  line-height: 1.5;
  color: #ffffff;
}

.detail-item strong {
  color: #DAA520;
  font-weight: 600;
}

.cancha-image-container {
  margin-top: 1.5rem;
  text-align: center;
  cursor: pointer; /* Indica que la imagen es clicable */
}

.modal-cancha-image {
  max-width: 100%;
  height: auto;
  border-radius: 15px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
  border: 2px solid #DAA520;
  transition: transform 0.3s ease; /* Animación al hacer hover */
}

.modal-cancha-image:hover {
  transform: scale(1.02); /* Ligeramente más grande al hacer hover */
}

.click-to-enlarge {
  font-size: 0.85rem;
  color: #b0b0b0;
  margin-top: 0.5rem;
  font-style: italic;
}

.btn-google-maps {
  margin-top: 1rem;
  padding: 0.8rem 1.5rem;
  border: none;
  border-radius: 25px;
  background: #4285F4; /* Color de Google Maps */
  color: #ffffff;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 1rem;
}

.btn-google-maps:hover {
  background: #357ae8;
}

.reglas-content {
  background: rgba(0, 0, 0, 0.3);
  padding: 1.5rem;
  border-radius: 10px;
  border-left: 4px solid #DAA520;
  line-height: 1.6;
  color: #ffffff;
}

.modal-footer {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
  padding: 2rem;
  border-top: 1px solid rgba(218, 165, 32, 0.2);
}

.btn-primary {
  background-image: url("https://static.vecteezy.com/system/resources/thumbnails/000/549/015/small/vector-apr-2018-19.jpg");
  background-size: cover;
  background-position: center;
  color: white;
  font-weight: bold;
  text-shadow: 0 0 5px black;
  border-radius: 20px;
  box-shadow: 0 8px 15px rgba(0, 0, 0, 0.1);
  font-family: 'Times New Roman', Times, serif;
  padding: 0.8rem 2rem; /* Mantener el padding original para el tamaño */
  font-size: 1rem; /* Mantener el tamaño de fuente original */
  border: none;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 20px rgba(255, 255, 255, 0.3);
  text-shadow: 0 0 10px rgba(255, 255, 255, 0.8);
}

.btn-secondary {
  background: rgba(255, 255, 255, 0.15); /* Un poco más opaco para que se vea */
  color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.3); /* Borde sutil */
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.2); /* Sombra para profundidad */
  transition: all 0.3s ease; /* Transición suave */
}

.btn-secondary:hover {
  background: rgba(255, 255, 255, 0.25); /* Más opaco en hover */
  transform: translateY(-2px); /* Pequeño levantamiento */
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3); /* Sombra más pronunciada en hover */
}


/* Estilos para la animación del balón de fútbol */
@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.football-animation {
  display: inline-block;
  animation: spin 1s linear infinite;
  margin-left: 0.5rem;
}
.part{
  font-size: 90%;
  color: #ffa600;
  font-family:'Franklin Gothic Medium', 'Arial Narrow', Arial, sans-serif ;
}
/* Nuevo modal para imagen de cancha ampliada */
.cancha-image-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.9); /* Fondo más oscuro */
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 2000; /* Z-index más alto que el modal principal */
  backdrop-filter: blur(8px);
}

.cancha-image-modal-content {
  position: relative;
  max-width: 90%;
  max-height: 90%;
  display: flex;
  justify-content: center;
  align-items: center;
  background: transparent; /* Sin fondo para la imagen */
}

.enlarged-cancha-image {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain; /* Asegura que la imagen se vea completa */
  border-radius: 15px;
  box-shadow: 0 8px 30px rgba(218, 165, 32, 0.5); /* Sombra dorada */
  border: 3px solid #DAA520; /* Borde más pronunciado */
}

.btn-close-image-modal {
  position: absolute;
  top: 1rem;
  right: 1rem;
  background: rgba(255, 255, 255, 0.2);
  border: none;
  border-radius: 50%;
  color: #ffffff;
  font-size: 2rem;
  width: 40px;
  height: 40px;
  display: flex;
  justify-content: center;
  align-items: center;
  cursor: pointer;
  transition: background 0.3s ease, transform 0.3s ease;
  z-index: 2001; /* Asegura que el botón esté por encima de la imagen */
}

.btn-close-image-modal:hover {
  background: rgba(255, 255, 255, 0.4);
  transform: scale(1.1);
}


/* Estilos personalizados para SweetAlert2 */
.swal-custom-popup {
  background: #1a1a1a !important; /* Fondo oscuro */
  border: 1px solid #DAA520 !important; /* Borde dorado */
  border-radius: 20px !important;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4), 0 0 20px rgba(218, 165, 32, 0.3) !important;
}

.swal-custom-title {
  color: #DAA520 !important; /* Título dorado */
  font-size: 1.8rem !important;
  font-weight: 700 !important;
  text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.5) !important;
}

.swal-custom-content {
  color: #ffffff !important; /* Texto blanco */
  font-size: 1.1rem !important;
  line-height: 1.6 !important;
}

.swal-custom-confirm-button {
  background: linear-gradient(45deg, #FFD700, #DAA520) !important; /* Botón de confirmación dorado */
  color: #1a1a1a !important;
  font-weight: 700 !important;
  border-radius: 25px !important;
  padding: 0.7rem 1.5rem !important;
  box-shadow: 0 4px 10px rgba(218, 165, 32, 0.3) !important;
  transition: all 0.2s ease-in-out !important;
}
.cajita{
  display: flex;
}

.swal-custom-confirm-button:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 6px 15px rgba(218, 165, 32, 0.5) !important;
}

.swal-custom-cancel-button {
  background: #555555 !important; /* Botón de cancelar gris */
  color: #ffffff !important;
  font-weight: 600 !important;
  border-radius: 25px !important;
  padding: 0.7rem 1.5rem !important;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2) !important;
  transition: all 0.2s ease-in-out !important;
}

.swal-custom-cancel-button:hover {
  transform: translateY(-2px) !important;
  background: #666666 !important;
  box-shadow: 0 6px 15px rgba(0, 0, 0, 0.3) !important;
}


/* Responsividad */
@media (max-width: 768px) {
  .torneos-container {
    padding: 1rem;
  }
  
  .main-title {
    font-size: 2.5rem;
  }
  
  .search-input {
    width: 100%;
    max-width: 300px;
  }
  
  .torneos-grid {
    grid-template-columns: 1fr;
  }
  
  .torneo-card {
    height: auto; /* Ajuste automático para el contenido */
    min-height: 250px;
  }
  
  .card-header {
    flex-direction: column;
    text-align: center;
  }
  
  .info-grid {
    grid-template-columns: 1fr;
  }
  
  .card-actions {
    flex-direction: column;
    gap: 0.5rem;
  }
  
  .modal-info-grid {
    grid-template-columns: 1fr;
  }
  
  .modal-section.full-width {
    grid-column: span 1;
  }
}

@media (max-width: 480px) {
  .main-title {
    font-size: 2rem;
  }
  
  .torneo-card {
    height: auto;
    min-height: 200px;
  }
  
  .card-overlay {
    padding: 1rem;
  }
  
  .torneo-nombre {
    font-size: 1.4rem;
  }
  
  .modal-content {
    width: 95%;
  }
  
  .modal-header,
  .modal-body,
  .modal-footer {
    padding: 1rem;
  }
}
</style>