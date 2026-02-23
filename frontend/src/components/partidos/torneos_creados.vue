<template>
  <div class="background-container">
    <div class="content-wrapper">
      <router-link to="/torneos" class="btn-volver">
        <svg
          xmlns="http://www.w3.org/2000/svg"
          width="24"
          height="24"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          stroke-width="2"
          stroke-linecap="round"
          stroke-linejoin="round"
          class="icon-arrow-left"
        >
          <path d="M19 12H5M12 19l-7-7 7-7" />
        </svg>
        <span>Volver</span>
      </router-link>
      <h1 class="titulo-principal">Tus Torneos Creados</h1>

      <div class="search-and-tabs-container">
        <input
          type="text"
          v-model="busqueda"
          placeholder="Buscar torneo por nombre..."
          class="buscador"
        />
        <div class="tabs-navigation">
          <button
            :class="{ active: activeTab === 'en_curso' }"
            @click="activeTab = 'en_curso'"
            class="tab-button"
          >
            Torneos en Sorteo y en Espera
          </button>
          <button
            :class="{ active: activeTab === 'terminados' }"
            @click="activeTab = 'terminados'"
            class="tab-button"
          >
            Torneos Terminados
          </button>
        </div>
      </div>

      <div class="contenedor-torneos">
        <section v-if="activeTab === 'en_curso'" class="torneo-columna">
          <div v-if="torneosFiltradosEnJuego.length" class="lista-torneos">
            <div
              v-for="torneo in torneosFiltradosEnJuego"
              :key="torneo.id_torneo"
              class="card"
              :style="{ backgroundImage: `url(${getImagenUrl(torneo.imagen_cancha)})` }"
            >
              <div class="card-overlay">
                <div class="card-inner">
                  <div
                    class="card-status"
                    :class="{
                      'status-en-espera': torneo.estado === 'en espera',
                      'status-en-juego': torneo.estado === 'en juego'
                    }"
                  >
                    {{ formatearEstado(torneo.estado) }}
                  </div>
                  <div class="card-header">
                    <div class="logo-circle">
                      <img
                        :src="getImagenUrl(torneo.torneo_logo)"
                        alt="Logo torneo"
                        class="logo-torneo"
                      />
                    </div>
                    <div class="card-info">
                      <h3 class="nombre-torneo">{{ torneo.nombre }}</h3>
                      <p class="card-item">
                        <span class="card-label">ID:</span>
                        {{ torneo.id_torneo }}
                      </p>
                      <p class="card-item">
                        <span class="card-label">Lugar:</span>
                        {{ torneo.lugar }}
                      </p>
                      <p class="card-item">
                        <span class="card-label">Inicio:</span>
                        {{ formatearFecha(torneo.fecha_inicio) }}
                      </p>
                    </div>
                  </div>
                  <div class="card-footer">
                    <button @click="abrirModal(torneo)" class="btn-info">Información</button>
                    <button
                      @click="ingresarTorneo(torneo.id_torneo)"
                      class="btn-action"
                    >
                      Ingresar
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>
          <p v-else class="mensaje-vacio">
            Aún no tienes torneos en sorteo o en espera que coincidan.
          </p>
        </section>

        <section v-if="activeTab === 'terminados'" class="torneo-columna">
          <div v-if="torneosFiltradosTerminados.length" class="lista-torneos">
            <div
              v-for="torneo in torneosFiltradosTerminados"
              :key="torneo.id_torneo"
              class="card"
              :style="{ backgroundImage: `url(${getImagenUrl(torneo.imagen_cancha)})` }"
            >
              <div class="card-overlay">
                <div class="card-inner">
                  <div
                    class="card-status status-terminado"
                  >
                    {{ formatearEstado(torneo.estado) }}
                  </div>
                  <div class="card-header">
                    <div class="logo-circle">
                      <img
                        :src="getImagenUrl(torneo.torneo_logo)"
                        alt="Logo torneo"
                        class="logo-torneo"
                      />
                    </div>
                    <div class="card-info">
                      <h3 class="nombre-torneo">{{ torneo.nombre }}</h3>
                      <p class="card-item">
                        <span class="card-label">ID:</span>
                        {{ torneo.id_torneo }}
                      </p>
                      <p class="card-item">
                        <span class="card-label">Lugar:</span>
                        {{ torneo.lugar }}
                      </p>
                    </div>
                  </div>
                  <div class="card-footer">
                    <button @click="abrirModal(torneo)" class="btn-info">Información</button>
                    <button
                      @click="ingresarTorneo(torneo.id_torneo)"
                      class="btn-action"
                    >
                      Ver Resultado
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>
          <p v-else class="mensaje-vacio">
            Aún no tienes torneos terminados que coincidan.
          </p>
        </section>
      </div>
    </div>

    <div v-if="mostrarModal" class="modal-overlay" @click="cerrarModal">
      <div class="modal-contenido" @click.stop>
        <button class="btn-cerrar" @click="cerrarModal">
          <svg
            width="24"
            height="24"
            viewBox="0 0 24 24"
            fill="none"
            xmlns="http://www.w3.org/2000/svg"
          >
            <path
              d="M18 6L6 18M6 6L18 18"
              stroke="currentColor"
              stroke-width="2"
              stroke-linecap="round"
              stroke-linejoin="round"
            />
          </svg>
        </button>

        <div class="modal-header">
          <div class="logo-modal-container">
            <img
              :src="getImagenUrl(torneoSeleccionado.torneo_logo)"
              alt="Logo del torneo"
              class="logo-modal"
            />
          </div>
          <h2 class="modal-title">{{ torneoSeleccionado.nombre }}</h2>
        </div>

        <div class="modal-body">
          <div class="modal-info-grid">
            <div class="info-item">
              <span class="modal-label">ID del Torneo</span>
              <span class="modal-value">{{ torneoSeleccionado.id_torneo }}</span>
            </div>

            <div class="info-item">
              <span class="modal-label">Tipo de Torneo</span>
              <span class="modal-value">{{ torneoSeleccionado.tipo_torneo }}</span>
            </div>

            <div class="info-item">
              <span class="modal-label">Tipo de Fútbol</span>
              <span class="modal-value">{{ torneoSeleccionado.tp_futbol }}</span>
            </div>

            <div class="info-item">
              <span class="modal-label">Fecha de Inicio</span>
              <span class="modal-value">{{
                formatearFecha(torneoSeleccionado.fecha_inicio)
              }}</span>
            </div>

            <div class="info-item">
              <span class="modal-label">Categoría</span>
              <span class="modal-value">{{ torneoSeleccionado.categorias }}</span>
            </div>

            <div class="info-item">
              <span class="modal-label">Costo de Inscripción</span>
              <span class="modal-value precio">{{
                formatearPrecio(torneoSeleccionado.costo_inscripcion)
              }}</span>
            </div>
          </div>

          <div class="ubicacion-section">
            <div class="section-header">
              <span class="modal-label">Ubicación</span>
              <button @click="verEnMaps(torneoSeleccionado.lugar)" class="btn-map">
                <svg
                  width="16"
                  height="16"
                  viewBox="0 0 24 24"
                  fill="none"
                  xmlns="http://www.w3.org/2000/svg"
                >
                  <path
                    d="M21 10C21 17L12 23L3 10C3 5.58172 7.02944 2 12 2C16.9706 2 21 5.58172 21 10Z"
                    stroke="currentColor"
                    stroke-width="2"
                  />
                  <circle cx="12" cy="10" r="3" stroke="currentColor" stroke-width="2" />
                </svg>
                Ver en Maps
              </button>
            </div>
            <p class="modal-value">{{ torneoSeleccionado.lugar }}</p>
          </div>

          <div class="premiacion-section">
            <span class="modal-label">Premiación</span>
            <div class="premiacion-content">
              <div class="premio-icon">🏆</div>
              <p class="modal-value">{{ torneoSeleccionado.premiacion }}</p>
            </div>
          </div>

          <div class="reglas-section">
            <span class="modal-label">Reglas del Torneo</span>
            <div class="reglas-content">
              <p class="modal-value reglas-text">{{ torneoSeleccionado.reglas }}</p>
            </div>
          </div>

          <div v-if="torneoSeleccionado.imagen_cancha" class="cancha-section">
            <span class="modal-label">Imagen de la Cancha</span>
            <div class="cancha-image-container">
              <img
                :src="getImagenUrl(torneoSeleccionado.imagen_cancha)"
                alt="Imagen cancha"
                class="img-cancha"
              />
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<<<<<<< HEAD:Frond-end/Barrio/src/components/torneos_creados.vue
<script>
import { useUsuarios } from '@/stores/usuario';
import axios from 'axios';
import Headerapp from './Headerapp.vue';
import headermobile from './headermobile.vue';
=======
  <script>
  import { useUsuarios } from '@/stores/usuario';
  import axios from 'axios';
  import Headerapp from '../layout/Headerapp.vue';
  import headermobile from '../layout/headermobile.vue';
import Statustorneos from './statustorneos.vue';
  export default {
    components: {
      Headerapp,
      headermobile
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/partidos/torneos_creados.vue

export default {
  components: {
    Headerapp,
    headermobile,
  },
  data() {
    return {
      mostrarModal: false,
      torneoSeleccionado: {},
      busqueda: '',
      torneos: [],
      activeTab: 'en_curso',
    };
  },
  computed: {
    torneosEnJuegoYEspera() {
      return this.torneos.filter(
        (t) => t.estado === 'en espera' || t.estado === 'en juego'
      );
    },
    torneosTerminados() {
      return this.torneos.filter((t) => t.estado === 'terminado');
    },
    torneosFiltradosEnJuego() {
      return this.torneosEnJuegoYEspera.filter((t) =>
        t.nombre.toLowerCase().includes(this.busqueda.toLowerCase())
      );
    },
    torneosFiltradosTerminados() {
      return this.torneosTerminados.filter((t) =>
        t.nombre.toLowerCase().includes(this.busqueda.toLowerCase())
      );
    },
  },
  methods: {
    abrirModal(torneo) {
      this.torneoSeleccionado = torneo;
      this.mostrarModal = true;
      document.body.classList.add('modal-open');
    },
    cerrarModal() {
      this.mostrarModal = false;
      document.body.classList.remove('modal-open');
    },
    getImagenUrl(path) {
      if (path && (path.startsWith('http://') || path.startsWith('https://'))) {
        return path;
      }
      return path ? `http://127.0.0.1:8000/${path}` : '';
    },
    verEnMaps(ubicacion) {
      const url = `http://maps.google.com/?q=$${encodeURIComponent(ubicacion)}`;
      window.open(url, '_blank');
    },
    ingresarTorneo(id_torneo) {
      this.$router.push({ name: 'statustorneos', params: { id_torneo: id_torneo } });
    },
    formatearFecha(fecha) {
      if (!fecha) return '';
      const date = new Date(fecha);
      return date.toLocaleDateString('es-ES', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
      });
    },
    formatearPrecio(precio) {
      if (!precio) return 'Gratuito';
      return new Intl.NumberFormat('es-CO', {
        style: 'currency',
        currency: 'COP',
        minimumFractionDigits: 0,
        maximumFractionDigits: 0,
      }).format(precio);
    },
    formatearEstado(estado) {
      if (!estado) return '';
      // Normalizar el estado y capitalizar la primera letra de cada palabra
      return estado.split(' ').map(word => word.charAt(0).toUpperCase() + word.slice(1)).join(' ');
    },
    async cargarTorneos() {
      const usuarioStore = useUsuarios();
      try {
        if (usuarioStore.usuario && usuarioStore.usuario.documento) {
          const documentoCreador = usuarioStore.usuario.documento;
          const [responseTerminados, responseEnJuego] = await Promise.all([
            axios.get(`http://127.0.0.1:8000/torneosFinalizados/${documentoCreador}`),
            axios.get(`http://127.0.0.1:8000/torneosEnJuego/${documentoCreador}`),
          ]);

          const normalizarEstado = (estado) =>
            estado ? estado.replace(/_/g, ' ').toLowerCase().trim() : '';

          const terminados = (responseTerminados.data.torneos || []).map((t) => ({
            ...t,
            estado: normalizarEstado(t.estado),
          }));
          const enJuego = (responseEnJuego.data.torneos || []).map((t) => ({
            ...t,
            estado: normalizarEstado(t.estado),
          }));

          this.torneos = [...terminados, ...enJuego];
        } else {
          console.error('No se encontró el documento del usuario');
        }
      } catch (error) {
        console.error('Error al cargar los torneos:', error);
      }
    },
  },
  mounted() {
    this.cargarTorneos();
  },
};
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body, html {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  background-color: #000000;
  color: #ffffff;
  overflow-x: hidden;
}

/* Agregado: Clase para deshabilitar el scroll del body */
body.modal-open {
  overflow: hidden;
}

.background-container {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  min-height: 100vh;
  background-image: url('https://res.cloudinary.com/duuwq7c4d/image/upload/v1725835260/image_2a55b9_s8w4d4.jpg');
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
  overflow-y: auto;
  padding: 0;
  margin: 0;
}

.content-wrapper {
  position: relative;
  z-index: 10;
  background-color: rgba(0, 0, 0, 0.85);
  backdrop-filter: blur(10px);
  min-height: 100vh;
  width: 100%;
  padding: 2rem;
  box-sizing: border-box;
}

.btn-volver {
  display: inline-flex;
  align-items: center;
  gap: 0.75rem;
  color: #D4AF37;
  text-decoration: none;
  font-size: 1.1rem;
  font-weight: 600;
  margin-bottom: 2rem;
  padding: 0.75rem 1.5rem;
  border-radius: 50px;
  background-color: rgba(212, 175, 55, 0.1);
  border: 1px solid rgba(212, 175, 55, 0.3);
  transition: all 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
  text-transform: uppercase;
  letter-spacing: 1px;
}

.btn-volver .icon-arrow-left {
  width: 20px;
  height: 20px;
  transition: transform 0.4s ease;
}

.btn-volver:hover {
  background-color: #D4AF37;
  color: #000000;
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.4);
  transform: translateY(-5px);
}

.btn-volver:hover .icon-arrow-left {
  transform: translateX(-5px);
}

.titulo-principal {
  font-size: clamp(2.5rem, 6vw, 4rem);
  font-weight: 800;
  text-align: center;
  margin-bottom: 3rem;
  color: #D4AF37;
  text-transform: uppercase;
  letter-spacing: 3px;
  text-shadow: 0 0 20px rgba(212, 175, 55, 0.5);
}

.search-and-tabs-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 2rem;
  margin-bottom: 3rem;
}

.buscador {
  width: 100%;
  max-width: 600px;
  padding: 1rem 1.5rem;
  border: 2px solid rgba(212, 175, 55, 0.3);
  background-color: rgba(26, 26, 26, 0.9);
  color: #ffffff;
  border-radius: 12px;
  font-size: 1rem;
  font-family: 'Inter', sans-serif;
  transition: all 0.4s ease;
}

.buscador::placeholder {
  color: rgba(255, 255, 255, 0.6);
}

.buscador:focus {
  outline: none;
  border-color: #D4AF37;
  box-shadow: 0 0 20px rgba(212, 175, 55, 0.3);
  background-color: rgba(26, 26, 26, 1);
}

.tabs-navigation {
  display: flex;
  justify-content: center;
  gap: 0;
  background-color: rgba(26, 26, 26, 0.9);
  border-radius: 12px;
  padding: 0.5rem;
  border: 1px solid rgba(212, 175, 55, 0.2);
}

.tab-button {
  background: none;
  border: none;
  color: rgba(255, 255, 255, 0.7);
  font-size: 0.95rem;
  font-weight: 600;
  padding: 0.875rem 1.5rem;
  cursor: pointer;
  transition: all 0.3s ease;
  border-radius: 8px;
  font-family: 'Inter', sans-serif;
  white-space: nowrap;
}

.tab-button.active {
  background-color: #D4AF37;
  color: #000000;
  box-shadow: 0 4px 15px rgba(212, 175, 55, 0.4);
}

.tab-button:hover:not(.active) {
  color: #D4AF37;
  background-color: rgba(212, 175, 55, 0.1);
}

.lista-torneos {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 2rem;
  width: 100%;
  max-width: 1400px;
  margin: 0 auto;
}

.card {
  background-size: cover;
  background-position: center;
  border: 1px solid rgba(212, 175, 55, 0.2);
  border-radius: 16px;
  overflow: hidden;
  position: relative;
  transition: all 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
  min-height: 250px;
}

.card-overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.6);
  backdrop-filter: blur(5px);
  display: flex;
  flex-direction: column;
}

.card-status {
  position: absolute;
  top: 1rem;
  right: 1rem;
  padding: 0.5rem 1rem;
  border-radius: 50px;
  font-size: 0.85rem;
  font-weight: 700;
  z-index: 5;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.status-terminado {
  background-color: rgba(255, 50, 50, 0.3);
}

.status-en-juego {
  background-color: rgba(50, 255, 50, 0.3);
}

.status-en-espera {
  background-color: rgba(255, 200, 50, 0.3);
}

.card:hover {
  transform: translateY(-8px);
  box-shadow: 0 20px 40px rgba(212, 175, 55, 0.2);
  border-color: rgba(212, 175, 55, 0.4);
}

.card-inner {
  padding: 1.5rem;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 1.5rem;
}

.card-header {
  display: flex;
  align-items: flex-start;
  gap: 1rem;
}

.logo-circle {
  width: 80px;
  height: 80px;
  border-radius: 12px;
  background-color: #ffffff;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  border: 2px solid #D4AF37;
  flex-shrink: 0;
  box-shadow: 0 4px 15px rgba(212, 175, 55, 0.3);
}

.logo-torneo {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.card-info {
  flex: 1;
  min-width: 0;
}

.nombre-torneo {
  font-size: 1.5rem;
  font-weight: 700;
  color: #D4AF37;
  margin: 0 0 1rem 0;
  line-height: 1.3;
  word-wrap: break-word;
}

.card-item {
  margin: 0.5rem 0;
  font-size: 0.95rem;
  color: rgba(255, 255, 255, 0.9);
  line-height: 1.5;
}

.card-label {
  font-weight: 600;
  color: #ffffff;
  margin-right: 0.5rem;
}

.card-footer {
  display: flex;
  gap: 1rem;
  margin-top: auto;
  position: relative;
  z-index: 2;
}

.btn-info,
.btn-action {
  flex: 1;
  padding: 0.875rem 1rem;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  font-size: 0.9rem;
  cursor: pointer;
  transition: all 0.3s ease;
  font-family: 'Inter', sans-serif;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.btn-info {
  background-color: rgba(255, 255, 255, 0.1);
  color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.btn-info:hover {
  background-color: rgba(255, 255, 255, 0.2);
  transform: translateY(-2px);
}

.btn-action {
  background: linear-gradient(135deg, #D4AF37, #B8941F);
  color: #000000;
  border: none;
  box-shadow: 0 4px 15px rgba(212, 175, 55, 0.3);
}

.btn-action:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(212, 175, 55, 0.5);
}

.mensaje-vacio {
  text-align: center;
  font-size: 1.5rem;
  font-weight: 500;
  color: rgba(255, 255, 255, 0.6);
  margin-top: 5rem;
  padding: 3rem;
}

/* MODAL STYLES */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background-color: rgba(0, 0, 0, 0.9);
  backdrop-filter: blur(5px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: 2rem;
  box-sizing: border-box;
}

.modal-contenido {
  background: linear-gradient(135deg, rgba(26, 26, 26, 0.95), rgba(0, 0, 0, 0.95));
  border: 1px solid rgba(212, 175, 55, 0.3);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  width: 100%;
  max-width: 800px;
  max-height: 90vh;
  position: relative;
  overflow-y: auto;
  box-shadow: 0 25px 50px rgba(0, 0, 0, 0.8);
  scrollbar-width: thin;
  scrollbar-color: rgba(212, 175, 55, 0.6) rgba(255, 255, 255, 0.1);
}

.modal-contenido::-webkit-scrollbar {
  width: 8px;
}

.modal-contenido::-webkit-scrollbar-track {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 4px;
}

.modal-contenido::-webkit-scrollbar-thumb {
  background: rgba(212, 175, 55, 0.6);
  border-radius: 4px;
}

.modal-contenido::-webkit-scrollbar-thumb:hover {
  background: rgba(212, 175, 55, 0.8);
}

.btn-cerrar {
  position: absolute;
  top: 1.5rem;
  right: 1.5rem;
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: #ffffff;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
  z-index: 10;
}

.btn-cerrar:hover {
  background-color: rgba(212, 175, 55, 0.2);
  color: #D4AF37;
  transform: rotate(90deg);
}

.modal-header {
  text-align: center;
  padding: 3rem 3rem 2rem 3rem;
  border-bottom: 1px solid rgba(212, 175, 55, 0.2);
}

.logo-modal-container {
  margin-bottom: 1.5rem;
}

.logo-modal {
  width: 120px;
  height: 120px;
  border-radius: 16px;
  object-fit: cover;
  border: 3px solid #D4AF37;
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.4);
}

.modal-title {
  font-size: 2.5rem;
  font-weight: 800;
  color: #D4AF37;
  margin: 0;
  line-height: 1.2;
}

.modal-body {
  padding: 2rem 3rem 3rem 3rem;
}

.modal-info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  margin-bottom: 2rem;
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  padding: 1.25rem;
  background-color: rgba(255, 255, 255, 0.05);
  border-radius: 12px;
  border: 1px solid rgba(212, 175, 55, 0.1);
}

.modal-label {
  font-size: 0.9rem;
  font-weight: 600;
  color: #D4AF37;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.modal-value {
  font-size: 1.1rem;
  font-weight: 500;
  color: #ffffff;
  line-height: 1.5;
}

.modal-value.precio {
  font-size: 1.3rem;
  font-weight: 700;
  color: #D4AF37;
}

.ubicacion-section,
.premiacion-section,
.reglas-section,
.cancha-section {
  margin: 2rem 0;
  padding: 1.5rem;
  background-color: rgba(255, 255, 255, 0.03);
  border-radius: 12px;
  border: 1px solid rgba(212, 175, 55, 0.1);
}

.section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1rem;
  flex-wrap: wrap;
  gap: 1rem;
}

.btn-map {
  background-color: transparent;
  border: 1px solid #D4AF37;
  color: #D4AF37;
  padding: 0.625rem 1rem;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 600;
  font-size: 0.875rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  transition: all 0.3s ease;
  font-family: 'Inter', sans-serif;
}

.btn-map:hover {
  background-color: #D4AF37;
  color: #000000;
  transform: translateY(-2px);
}

.premiacion-content {
  display: flex;
  align-items: flex-start;
  gap: 1rem;
  margin-top: 1rem;
}

.premio-icon {
  font-size: 3rem;
  filter: hue-rotate(30deg);
  flex-shrink: 0;
}

.reglas-content {
  margin-top: 1rem;
}

.reglas-text {
  line-height: 1.7;
  white-space: pre-wrap;
  color: rgba(255, 255, 255, 0.9);
}

.cancha-image-container {
  margin-top: 1rem;
}

.img-cancha {
  width: 100%;
  height: auto;
  max-height: 400px;
  object-fit: cover;
  border-radius: 12px;
  border: 2px solid rgba(212, 175, 55, 0.3);
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.5);
}

/* RESPONSIVE DESIGN */
@media (max-width: 768px) {
  .background-container {
    background-attachment: local;
  }

  .content-wrapper {
    padding: 1rem;
  }

  .titulo-principal {
    font-size: 2.2rem;
    margin-bottom: 2rem;
    letter-spacing: 1px;
  }

  .search-and-tabs-container {
    gap: 1.5rem;
  }

  .tabs-navigation {
    width: 100%;
    flex-direction: column;
    gap: 0.5rem;
  }

  .tab-button {
    padding: 1rem;
    font-size: 0.9rem;
  }

  .lista-torneos {
    grid-template-columns: 1fr;
    gap: 1.5rem;
  }

  .card-footer {
    display: flex;
    flex-direction: row;
    gap: 0.75rem;
    position: relative;
    z-index: 2;
  }

  .card-header {
    flex-direction: column;
    align-items: center;
    text-align: center;
    gap: 1rem;
  }

  .card-info {
    text-align: center;
  }

  .logo-circle {
    width: 65px;
    height: 65px;
  }

  .nombre-torneo {
    font-size: 1.25rem;
  }

  .btn-info,
  .btn-action {
    padding: 0.875rem 0.75rem;
    font-size: 0.8rem;
  }

  /* MODAL MOBILE OPTIMIZATIONS */
  .modal-overlay {
    padding: 0;
    align-items: stretch;
    justify-content: stretch;
  }

  .modal-contenido {
    max-height: 100vh;
    height: 100vh;
    max-width: 100vw;
    width: 100vw;
    border-radius: 0;
    border: none;
  }

  .modal-header {
    padding: 2rem 2rem 1.5rem 2rem;
  }

  .modal-body {
    padding: 1.5rem 2rem 2rem 2rem;
  }

  .logo-modal {
    width: 80px;
    height: 80px;
  }

  .modal-title {
    font-size: 1.6rem;
    line-height: 1.3;
  }

  .modal-info-grid {
    grid-template-columns: 1fr;
    gap: 1rem;
  }

  .info-item {
    padding: 1rem;
  }

  .modal-label {
    font-size: 0.8rem;
  }

  .modal-value {
    font-size: 0.95rem;
  }

  .modal-value.precio {
    font-size: 1.1rem;
  }

  .ubicacion-section,
  .premiacion-section,
  .reglas-section,
  .cancha-section {
    margin: 1.5rem 0;
    padding: 1rem;
  }

  .section-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.75rem;
  }

  .btn-map {
    width: 100%;
    justify-content: center;
    padding: 0.75rem 1rem;
    font-size: 0.8rem;
  }

  .premiacion-content {
    flex-direction: column;
    align-items: center;
    text-align: center;
    gap: 1rem;
  }

  .premio-icon {
    font-size: 2.2rem;
  }

  .btn-cerrar {
    width: 40px;
    height: 40px;
    top: 1.5rem;
    right: 1.5rem;
  }

  .img-cancha {
    max-height: 250px;
  }
}

@media (max-width: 480px) {
  .titulo-principal {
    font-size: 1.8rem;
    letter-spacing: 0.5px;
    margin-bottom: 1.5rem;
  }

  .buscador {
    padding: 0.75rem 1rem;
    font-size: 0.9rem;
  }

  .card-inner {
    padding: 1rem;
  }

  .logo-circle {
    width: 55px;
    height: 55px;
  }

  .nombre-torneo {
    font-size: 1.1rem;
  }

  .card-item {
    font-size: 0.85rem;
  }

  .btn-info,
  .btn-action {
    padding: 0.75rem 0.5rem;
    font-size: 0.75rem;
  }

  /* MODAL EXTRA SMALL SCREENS */
  .modal-overlay {
    padding: 0;
    align-items: stretch;
    justify-content: stretch;
  }

  .modal-contenido {
    border-radius: 0;
    height: 100vh;
    width: 100vw;
    max-height: 100vh;
    max-width: 100vw;
    border: none;
  }

  .modal-header {
    padding: 1.5rem 1.5rem 1rem 1.5rem;
  }

  .modal-body {
    padding: 1rem 1.5rem 1.5rem 1.5rem;
  }

  .logo-modal {
    width: 70px;
    height: 70px;
  }

  .modal-title {
    font-size: 1.4rem;
  }

  .info-item {
    padding: 0.75rem;
  }

  .modal-label {
    font-size: 0.75rem;
  }

  .modal-value {
    font-size: 0.9rem;
  }

  .modal-value.precio {
    font-size: 1rem;
  }

  .ubicacion-section,
  .premiacion-section,
  .reglas-section,
  .cancha-section {
    margin: 1rem 0;
    padding: 0.75rem;
  }

  .btn-map {
    padding: 0.625rem 0.75rem;
    font-size: 0.75rem;
  }

  .premio-icon {
    font-size: 2rem;
  }

  .btn-cerrar {
    width: 40px;
    height: 40px;
    top: 1.5rem;
    right: 1.5rem;
  }

  .img-cancha {
    max-height: 200px;
  }
}

@media (max-width: 360px) {
  .titulo-principal {
    font-size: 1.6rem;
  }

  .card-inner {
    padding: 0.875rem;
  }

  .logo-circle {
    width: 50px;
    height: 50px;
  }

  .nombre-torneo {
    font-size: 1rem;
  }

  .btn-info,
  .btn-action {
    padding: 0.625rem 0.375rem;
    font-size: 0.7rem;
  }

  /* MODAL EXTRA SMALL SCREENS */
  .modal-overlay {
    padding: 0;
    align-items: stretch;
    justify-content: stretch;
  }

  .modal-contenido {
    border-radius: 0;
    height: 100vh;
    width: 100vw;
    max-height: 100vh;
    max-width: 100vw;
    border: none;
  }

  .modal-header {
    padding: 1.25rem 1.25rem 0.75rem 1.25rem;
  }

  .modal-body {
    padding: 0.75rem 1.25rem 1.25rem 1.25rem;
  }

  .logo-modal {
    width: 60px;
    height: 60px;
  }

  .modal-title {
    font-size: 1.2rem;
  }

  .info-item {
    padding: 0.625rem;
  }

  .modal-value {
    font-size: 0.85rem;
  }

  .ubicacion-section,
  .premiacion-section,
  .reglas-section,
  .cancha-section {
    padding: 0.625rem;
  }

  .btn-cerrar {
    width: 38px;
    height: 38px;
    top: 1.25rem;
    right: 1.25rem;
  }
}

/* ANIMATION KEYFRAMES */
@keyframes fadeIn {
  from {
    opacity: 0;
    transform: scale(0.9);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

@keyframes slideInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.card {
  animation: slideInUp 0.6s ease-out;
}

.modal-overlay {
  animation: fadeIn 0.3s ease-out;
}

.modal-contenido {
  animation: slideInUp 0.4s ease-out;
}

/* FOCUS STATES FOR ACCESSIBILITY */
.btn-volver:focus,
.tab-button:focus,
.btn-info:focus,
.btn-action:focus,
.btn-map:focus,
.btn-cerrar:focus {
  outline: 2px solid #D4AF37;
  outline-offset: 2px;
}

.buscador:focus {
  outline: none;
}

/* HIGH CONTRAST MODE SUPPORT */
@media (prefers-contrast: high) {
  .card {
    border-width: 2px;
  }

  .modal-contenido {
    border-width: 2px;
  }

  .btn-action {
    background: #D4AF37;
  }
}

/* REDUCED MOTION SUPPORT */
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }

  .card:hover {
    transform: none;
  }

  .btn-action:hover,
  .btn-info:hover {
    transform: none;
  }
}
</style>