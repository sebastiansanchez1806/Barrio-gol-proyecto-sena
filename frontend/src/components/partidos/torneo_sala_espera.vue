<template>
  <div class="torneo-container">
    <router-link to="/torneo_creados" class="btn-volver">
      <i class="fas fa-arrow-left"></i> Volver
    </router-link>
    <div v-if="accesoPermitido" class="main-view">
      <div class="torneo-header">
        <div class="logo-container">
          <img :src="getImagenUrl(torneo.torneo_logo)" alt="Logo Torneo" class="torneo-logo" />
        </div>
        <div class="tournament-info">
          <h1 class="tournament-title">{{ torneo.nombre }}</h1>
          <div class="tournament-status" :class="torneo.estado.replace(' ', '-')">
            <span class="status-dot"></span>
            {{ torneo.estado === 'en juego' ? 'En Juego' : 'Preparando' }}
          </div>
          <div v-if="esCreador" class="progress-indicator">
            <div class="progress-step" :class="{ 'completed': equiposAceptados.length >= 3, 'active': equiposAceptados.length < 3 }">
              <span class="step-number">1</span>
              <span class="step-label">Equipos ({{ equiposAceptados.length }}/{{ torneo.numero_participantes || '∞' }})</span>
            </div>
          </div>
        </div>
      </div>
      <div v-if="esCreador" class="dashboard-container">
        <div class="dashboard-header">
          <h2 class="dashboard-title">
            <i class="fas fa-crown"></i>
            Panel de Administración
          </h2>
          <div class="admin-badge">Organizador</div>
        </div>
        
        <div class="dashboard-cards">
          <div class="stat-card confirmed">
            <div class="stat-icon">
              <i class="fas fa-users"></i>
            </div>
            <div class="stat-info">
              <h3>{{ equiposAceptados.length }}</h3>
              <p>Equipos Confirmados</p>
            </div>
          </div>
          
          <div class="stat-card pending">
            <div class="stat-icon">
              <i class="fas fa-clock"></i>
            </div>
            <div class="stat-info">
              <h3>{{ solicitudes.length }}</h3>
              <p>Solicitudes Pendientes</p>
            </div>
          </div>
          
          <div class="stat-card rejected">
            <div class="stat-icon">
              <i class="fas fa-times-circle"></i>
            </div>
            <div class="stat-info">
              <h3>{{ solicitudes_rechazadas.length }}</h3>
              <p>Rechazadas</p>
            </div>
          </div>
          
          <div class="stat-card" :class="torneo.estado === 'en juego' ? 'active' : 'preparing'">
            <div class="stat-icon">
              <i class="fas fa-flag-checkered"></i>
            </div>
            <div class="stat-info">
              <h3>{{ torneo.estado === 'en juego' ? 'Activo' : 'Preparando' }}</h3>
              <p>Estado del Torneo</p>
            </div>
          </div>
        </div>
      </div>
      <div class="creador-card">
        <div class="creador-info">
          <img
            :src="getImagenUrl(torneo.creador.imagen)"
            alt="Logo Creador"
            class="creador-avatar"
          />
          <div class="creador-details">
            <span class="creador-label">Organizador</span>
            <p class="creador-nombre">
              {{ torneo.creador.nombre }}
              <span v-if="esCreador" class="label-tu">(Tú)</span>
            </p>
          </div>
        </div>
        <button class="btn-profile" @click="verCreador">
          <i class="fas fa-user"></i>
          Ver perfil
        </button>
      </div>
      <div v-if="esMiembroAceptado" class="welcome-card-enhanced">
        <div class="welcome-content">
          <div class="welcome-icon">
            <i class="fas fa-trophy"></i>
          </div>
          <div class="welcome-team-info">
            <img :src="getLogoEquipoUrl(equipoDelUsuario.logo_equipo)" alt="Logo Equipo" class="welcome-team-logo" />
            <div class="welcome-text">
              <h3>¡Bienvenido al Torneo!</h3>
              <p>Tu equipo <strong>{{ equipoDelUsuario.nombre_equipo }}</strong> ha sido aceptado exitosamente</p>
              <div class="welcome-status">
                <span class="status-badge confirmed">Confirmado</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <main class="main-content">
        <div v-if="torneo.estado === 'en juego'" class="tournament-started-view">
          <div class="started-container">
            <div class="started-icon">🏆</div>
            <h2 class="started-title">¡Torneo en Juego!</h2>
            <p class="started-description">El torneo "{{ torneo.nombre }}" ha comenzado. ¡Mucha suerte a los equipos!</p>
            <button @click="goToTournamentManagement" class="btn-management">
              <i class="fas fa-cogs"></i> Ir a Gestión del Torneo
            </button>
          </div>
        </div>
        <template v-else>
          <div v-if="esCreador && solicitudes.length > 0" class="quick-actions-panel">
            <div class="quick-actions-header">
              <h3>
                <i class="fas fa-bolt"></i>
                Acciones Rápidas
              </h3>
              <div class="bulk-actions">
                <button 
                  v-if="solicitudesSeleccionadas.length > 0"
                  @click="gestionarSolicitudesMasivo('aceptado')" 
                  class="btn-bulk-accept"
                >
                  <i class="fas fa-check-double"></i> Aceptar ({{ solicitudesSeleccionadas.length }})
                </button>
                <button 
                  v-if="solicitudesSeleccionadas.length > 0"
                  @click="gestionarSolicitudesMasivo('rechazado')" 
                  class="btn-bulk-reject"
                >
                  <i class="fas fa-times-circle"></i> Rechazar ({{ solicitudesSeleccionadas.length }})
                </button>
                <button @click="seleccionarTodasSolicitudes" class="btn-select-all">
                  <i class="fas fa-check-square"></i> Seleccionar Todas
                </button>
                <button v-if="solicitudesSeleccionadas.length > 0" @click="limpiarSeleccion" class="btn-clear-selection">
                  <i class="fas fa-square"></i> Limpiar
                </button>
              </div>
            </div>
          </div>
          <div class="section-card">
            <div class="section-header">
              <h2 class="section-title">
                <i class="fas fa-users"></i>
                Equipos Confirmados
                <span class="count-badge">{{ equiposAceptados.length }}</span>
              </h2>
            </div>
            
            <div class="section-content">
              <div class="equipos-grid">
                <div
                  v-for="equipo in equiposMostrados"
                  :key="equipo.id_equipo"
                  class="equipo-card"
                  :class="{ 'equipo-card-mi-equipo': equipo.id_equipo === movistore.usuario.equipo_tiene }"
                  @click="verEquipo(equipo.id_equipo)"
                >
                  <div class="equipo-logo-container">
                    <img :src="getLogoEquipoUrl(equipo.logo_equipo)" class="equipo-logo" alt="Logo del equipo" />
                  </div>
                  <p class="equipo-nombre">{{ equipo.nombre_equipo }}</p>
                  <div class="equipo-status">Confirmado</div>
                </div>
              </div>
              
              <div v-if="equiposAceptados.length > 5" class="show-more-container">
                <button @click="toggleMostrarTodosEquipos" class="btn-show-more">
                  <i :class="mostrarTodosEquipos ? 'fas fa-chevron-up' : 'fas fa-chevron-down'"></i>
                  {{ mostrarTodosEquipos ? "Ver menos equipos" : `Ver más equipos (${equiposAceptados.length - 5})` }}
                </button>
              </div>
              <div v-if="esCreador" class="continue-section">
                <button
                  class="btn-continuar"
                  @click="iniciarTorneo"
                  :disabled="torneo.estado === 'en juego' || equiposAceptados.length < 3"
                  :class="{ 'disabled': torneo.estado === 'en juego' || equiposAceptados.length < 3 }"
                >
                  <i class="fas fa-play"></i>
                  {{ equiposAceptados.length < 3 ? `Necesitas ${3 - equiposAceptados.length} equipos más` : 'Iniciar Torneo' }}
                </button>
                <div v-if="cuposLlenos" class="cupos-mensaje">
                  <i class="fas fa-check-circle"></i> ¡Cupos del torneo completos!
                </div>
              </div>
            </div>
          </div>
          <div class="section-card info-section" :class="{ 'expanded': mostrarInfo }">
            <div class="section-header collapsible" @click="mostrarInfo = !mostrarInfo">
              <h2 class="section-title">
                <i class="fas fa-info-circle"></i>
                Información del Torneo
              </h2>
              <i :class="mostrarInfo ? 'fas fa-chevron-up' : 'fas fa-chevron-down'" class="collapse-icon"></i>
            </div>
            
            <div v-show="mostrarInfo" class="section-content">
              <div class="info-grid">
                <div class="info-group">
                  <h3>Detalles Generales</h3>
                  <div class="info-item">
                    <span class="info-label">ID del Torneo:</span>
                    <span class="info-value">{{ torneo.id_torneo }}</span>
                  </div>
                  <div class="info-item">
                    <span class="info-label">Tipo de Torneo:</span>
                    <span class="info-value">{{ torneo.tipo_torneo }}</span>
                  </div>
                  <div class="info-item">
                    <span class="info-label">Modalidad:</span>
                    <span class="info-value">{{ torneo.tp_futbol }}</span>
                  </div>
                  <div class="info-item">
                    <span class="info-label">Fecha de Inicio:</span>
                    <span class="info-value">{{ torneo.fecha_inicio }}</span>
                  </div>
                  <div class="info-item">
                    <span class="info-label">Categorías:</span>
                    <span class="info-value">{{ torneo.categorias }}</span>
                  </div>
                  <div class="info-item">
                    <span class="info-label">Participantes:</span>
                    <span class="info-value">{{ torneo.numero_participantes }}</span>
                  </div>
                </div>

                <div class="info-group">
                  <h3>Ubicación</h3>
                  <div class="info-item">
                    <span class="info-label">Dirección:</span>
                    <span class="info-value">{{ torneo.ubicacion }}</span>
                  </div>
                  <div class="info-item">
                    <span class="info-label">Cómo llegar:</span>
                    <span class="info-value">{{ torneo.como_llegar }}</span>
                  </div>
                  <a :href="mapsUrl" target="_blank" class="btn-maps">
                    <i class="fas fa-map-marker-alt"></i> Ver en Google Maps
                  </a>
                  <div class="cancha-image-container" v-if="torneo.imagen_cancha">
                    <img :src="getImagenUrl(torneo.imagen_cancha)" alt="Cancha" class="cancha-img" />
                  </div>
                </div>

                <div class="info-group">
                  <h3>Reglas y Premios</h3>
                  <div class="info-item">
                    <span class="info-label">Costo de Inscripción:</span>
                    <span class="info-value cost">{{ torneo.costo_inscripcion }}</span>
                  </div>
                  <div class="info-item">
                    <span class="info-label">Premiación:</span>
                    <span class="info-value">{{ torneo.premiacion }}</span>
                  </div>
                  <div class="info-item full-width">
                    <span class="info-label">Reglas:</span>
                    <div class="info-value rules">{{ torneo.reglas }}</div>
                  </div>
                </div>
              </div>
            </div>
          </div>
          <template v-if="esCreador">
            <div class="section-card">
              <div class="section-header collapsible" @click="mostrarSolicitudes = !mostrarSolicitudes">
                <h2 class="section-title">
                  <i class="fas fa-clock"></i>
                  Solicitudes Pendientes
                  <span class="count-badge pending">{{ solicitudes.length }}</span>
                </h2>
                <i :class="mostrarSolicitudes ? 'fas fa-chevron-up' : 'fas fa-chevron-down'" class="collapse-icon"></i>
              </div>
              
              <div v-show="mostrarSolicitudes" class="section-content">
                <div v-if="solicitudes.length === 0" class="empty-message">
                  <i class="fas fa-inbox"></i>
                  <p>No hay solicitudes pendientes</p>
                </div>
                <div v-else class="solicitudes-list">
                  <div v-for="solicitud in solicitudes" :key="solicitud.id" class="solicitud-card enhanced">
                    <div class="solicitud-checkbox">
                      <input 
                        type="checkbox" 
                        :value="solicitud.id_solicitud" 
                        v-model="solicitudesSeleccionadas"
                        class="checkbox-custom"
                      />
                    </div>
                    <div class="solicitud-info">
                      <div class="solicitud-logo-container">
                        <img :src="getLogoEquipoUrl(solicitud.logo_equipo)" class="solicitud-logo" alt="Logo del equipo" />
                      </div>
                      <div class="solicitud-details">
                        <p class="solicitud-nombre">{{ solicitud.nombre_equipo }}</p>
                        <span class="solicitud-status">Esperando aprobación</span>
                      </div>
                    </div>
                    <div class="solicitud-actions">
                      <button class="btn-action btn-view" @click="verEquipo(solicitud.id_equipo)">
                        <i class="fas fa-eye"></i> Ver
                      </button>
                      <button
                        class="btn-action btn-accept"
                        @click="gestionarSolicitud(solicitud.id_solicitud, 'aceptado')"
                      >
                        <i class="fas fa-check"></i> Aceptar
                      </button>
                      <button
                        class="btn-action btn-reject"
                        @click="gestionarSolicitud(solicitud.id_solicitud, 'rechazado')"
                      >
                        <i class="fas fa-times"></i> Rechazar
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            </div>
            <div class="section-card">
              <div class="section-header collapsible" @click="mostrarRechazadas = !mostrarRechazadas">
                <h2 class="section-title rejected">
                  <i class="fas fa-times-circle"></i>
                  Solicitudes Rechazadas
                  <span class="count-badge rejected">{{ solicitudes_rechazadas.length }}</span>
                </h2>
                <i :class="mostrarRechazadas ? 'fas fa-chevron-up' : 'fas fa-chevron-down'" class="collapse-icon"></i>
              </div>
              
              <div v-show="mostrarRechazadas" class="section-content">
                <div v-if="solicitudes_rechazadas.length === 0" class="empty-message">
                  <i class="fas fa-check"></i>
                  <p>No hay solicitudes rechazadas</p>
                </div>
                <div v-else class="solicitudes-list">
                  <div v-for="solicitud in solicitudes_rechazadas" :key="solicitud.id" class="solicitud-card rejected">
                    <div class="solicitud-info">
                      <div class="solicitud-logo-container">
                        <img :src="getLogoEquipoUrl(solicitud.logo_equipo)" class="solicitud-logo" alt="Logo del equipo" />
                      </div>
                      <div class="solicitud-details">
                        <p class="solicitud-nombre">{{ solicitud.nombre_equipo }}</p>
                        <span class="solicitud-status">Rechazado</span>
                      </div>
                    </div>
                    <div class="solicitud-actions">
                      <button class="btn-action btn-view" @click="verEquipo(solicitud.id_equipo)">
                        <i class="fas fa-eye"></i> Ver
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </template>
        </template>
      </main>
    </div>
    <div v-else class="access-denied-container">
      <div class="access-denied-card">
        <i class="fas fa-user-lock"></i>
        <h2 class="access-denied-title">Acceso Denegado</h2>
        <p class="access-denied-text">Solo el creador o un miembro de un equipo participante puede ver esta página.</p>
        <router-link to="/torneo_creados" class="btn-home">
          <i class="fas fa-arrow-left"></i> Volver
        </router-link>
      </div>
    </div>
  </div>
<<<<<<< HEAD:Frond-end/Barrio/src/components/torneo_sala_espera.vue
</template>
<script>
import axios from "axios";
import Headerapp from "./Headerapp.vue";
import headermobile from "./headermobile.vue";
import { useUsuarios } from "@/stores/usuario";
import Swal from "sweetalert2";
=======
  </div>
  </template>
  <script>
  import axios from 'axios';
  import Headerapp from '../layout/Headerapp.vue';
  import headermobile from '../layout/headermobile.vue';
  import { useUsuarios } from '@/stores/usuario';
  
  export default {
    components: {
      Headerapp,
      headermobile,
      
    
    },  
    data() {
      return {
        mostrarRechazadas: false,
        movistore: useUsuarios(),
        torneo: {
          creador: {}
        },
        equiposAceptados: [],
        solicitudes: [],
        solicitudes_rechazadas: [],
      };
    },
    mounted() {
      const idTorneo = this.$route.params.id_torneo;
  this.obtenerTorneo(idTorneo);
  this.cargarSolicitudes(idTorneo);
  this.aceptadas(idTorneo);
  this.rechazadas(idTorneo);
    },
    methods: {
      async obtenerTorneo(id) {
        try {
          const response = await axios.get(`http://localhost:8000/listar_torneo/${id}`);
          this.torneo = response.data;
        } catch (error) {
          console.error("Error al obtener el torneo:", error);
        }
      },
      async gestionarSolicitud(id, estado) {
    try {
      const response = await axios.put(`http://localhost:8000/gestionarSolicitud/${id}?estado=${estado}`);
      alert(response.data.mensaje);
      // Actualiza la lista local eliminando la solicitud procesada
      this.solicitudes = this.solicitudes.filter(s => s.id !== id);
    } catch (error) {
      console.error(error);
      alert("Error al gestionar la solicitud.");
    }
  }, 
      verCreador() {
  this.$router.push({ name: 'perfiles', params: { documento: this.torneo.creador.documento } });
},
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/partidos/torneo_sala_espera.vue

export default {
  components: {
    Headerapp,
    headermobile,
  },
  data() {
    return {
      mostrarRechazadas: false,
      mostrarSolicitudes: true,
      mostrarInfo: false,
      mostrarTodosEquipos: false,
      movistore: useUsuarios(),
      torneo: {
        creador: {},
        estado: '',
        nombre: '',
      },
      equiposAceptados: [],
      solicitudes: [],
      solicitudes_rechazadas: [],
      solicitudesSeleccionadas: [],
      accesoInfo: {
        estado: null,
        nombre_equipo: null,
        id_equipo: null,
        es_creador: false,
      },
    };
  },
  computed: {
    equiposMostrados() {
      return this.mostrarTodosEquipos
        ? this.equiposAceptados
        : this.equiposAceptados.slice(0, 5);
    },
    mapsUrl() {
      return `https://www.google.com/maps/search/?api=1&query=$${encodeURIComponent(
        this.torneo.ubicacion
      )}`;
    },
    cuposLlenos() {
      return (
        this.torneo.numero_participantes &&
        this.equiposAceptados.length >= this.torneo.numero_participantes
      );
    },
    esCreador() {
      return this.accesoInfo.es_creador;
    },
    esMiembroAceptado() {
      return this.accesoInfo.estado === 'aceptado';
    },
    accesoPermitido() {
      return this.accesoInfo.es_creador || this.accesoInfo.estado === 'aceptado';
    },
    equipoDelUsuario() {
      return this.equiposAceptados.find(equipo => equipo.id_equipo === this.movistore.usuario.equipo_tiene);
    }
  },
  async mounted() {
    const idTorneo = this.$route.params.id_torneo;
    const documentoUsuario = this.movistore.usuario.documento;
    if (documentoUsuario) {
      await this.verificarAcceso(idTorneo, documentoUsuario);
    }
    if (this.accesoPermitido) {
      await this.obtenerTorneo(idTorneo);
      await this.cargarSolicitudes(idTorneo);
      await this.aceptadas(idTorneo);
      await this.rechazadas(idTorneo);
    }
  },
  methods: {
    async verificarAcceso(idTorneo, documentoUsuario) {
      try {
        const url = `http://localhost:8000/torneo/${idTorneo}/estado_equipo/${documentoUsuario}`;
        const response = await axios.get(url);
        this.accesoInfo = response.data;
      } catch (error) {
        console.error("Error al verificar el acceso:", error);
        this.accesoInfo = {
          estado: 'error',
          nombre_equipo: null,
          id_equipo: null,
          es_creador: false,
        };
      }
    },
    async obtenerTorneo(id) {
      try {
        const response = await axios.get(`http://localhost:8000/listar_torneo/${id}`);
        this.torneo = response.data;
      } catch (error) {
        console.error("Error al obtener el torneo:", error);
        Swal.fire({
          title: 'Error',
          text: 'No se pudo cargar la información del torneo.',
          icon: 'error',
          background: '#000000',
          color: '#ffffff',
          confirmButtonColor: "#FFD700"
        });
      }
    },
    async gestionarSolicitudesMasivo(estado) {
      if (this.solicitudesSeleccionadas.length === 0) {
        Swal.fire({
          title: 'Sin selección',
          text: 'Debes seleccionar al menos una solicitud.',
          icon: 'warning',
          background: '#000000',
          color: '#ffffff',
          confirmButtonColor: "#FFD700"
        });
        return;
      }

      const titulo = estado === 'aceptado' ? 'Aceptar solicitudes' : 'Rechazar solicitudes';
      const texto = `¿Estás seguro de ${estado === 'aceptado' ? 'aceptar' : 'rechazar'} ${this.solicitudesSeleccionadas.length} solicitudes?`;
      
      Swal.fire({
        title: titulo,
        text: texto,
        icon: "warning",
        showCancelButton: true,
        confirmButtonColor: estado === 'aceptado' ? "#FFD700" : "#dc3545",
        cancelButtonColor: "#6c757d",
        confirmButtonText: `Sí, ${estado === 'aceptado' ? 'aceptar' : 'rechazar'}`,
        cancelButtonText: "Cancelar",
        background: '#000000',
        color: '#ffffff'
      }).then(async (result) => {
        if (result.isConfirmed) {
          try {
            const promesas = this.solicitudesSeleccionadas.map(idSolicitud =>
              axios.put(`http://localhost:8000/gestionarSolicitud/${idSolicitud}?estado=${estado}`)
            );
            
            await Promise.all(promesas);
            
            Swal.fire({
              title: "¡Completado!",
              text: `Se han ${estado === 'aceptado' ? 'aceptado' : 'rechazado'} ${this.solicitudesSeleccionadas.length} solicitudes.`,
              icon: "success",
              background: '#000000',
              color: '#ffffff',
              confirmButtonColor: "#FFD700"
            });
            this.solicitudesSeleccionadas = [];
            const idTorneo = this.$route.params.id_torneo;
            await this.cargarSolicitudes(idTorneo);
            await this.aceptadas(idTorneo);
            await this.rechazadas(idTorneo);
            await this.obtenerTorneo(idTorneo);
            
          } catch (error) {
            console.error(error);
            Swal.fire({
              title: "Error",
              text: "Ocurrió un error al procesar las solicitudes masivamente.",
              icon: "error",
              background: '#000000',
              color: '#ffffff',
              confirmButtonColor: "#FFD700"
            });
          }
        }
      });
    },
    seleccionarTodasSolicitudes() {
      this.solicitudesSeleccionadas = this.solicitudes.map(s => s.id_solicitud);
    },
    limpiarSeleccion() {
      this.solicitudesSeleccionadas = [];
    },
    async gestionarSolicitud(id, estado) {
      if (estado === "aceptado") {
        Swal.fire({
          title: "¿Estás seguro?",
          text: "Una vez aceptada, no habrá vuelta atrás para esta solicitud.",
          icon: "warning",
          showCancelButton: true,
          confirmButtonColor: "#FFD700",
          cancelButtonColor: "#dc3545",
          confirmButtonText: "Sí, aceptar",
          cancelButtonText: "Cancelar",
          background: '#000000',
          color: '#ffffff'
        }).then(async (result) => {
          if (result.isConfirmed) {
            try {
              const response = await axios.put(
                `http://localhost:8000/gestionarSolicitud/${id}?estado=${estado}`
              );
              Swal.fire({
                title: "¡Aceptado!",
                text: response.data.mensaje,
                icon: "success",
                background: '#000000',
                color: '#ffffff',
                confirmButtonColor: "#FFD700"
              });
              const idTorneo = this.$route.params.id_torneo;
              await this.cargarSolicitudes(idTorneo);
              await this.aceptadas(idTorneo);
              await this.rechazadas(idTorneo);
              await this.obtenerTorneo(idTorneo);
            } catch (error) {
              console.error(error);
              const errorMessage = error.response && error.response.data && error.response.data.detail
                               ? error.response.data.detail
                               : "Error al gestionar la solicitud.";
              Swal.fire({
                title: "Error",
                text: errorMessage,
                icon: "error",
                background: '#000000',
                color: '#ffffff',
                confirmButtonColor: "#FFD700"
              });
            }
          }
        });
      } else if (estado === "rechazado") {
        Swal.fire({
          title: "¿Estás seguro de rechazar esta solicitud?",
          text: "Esta acción marcará la solicitud como rechazada.",
          icon: "warning",
          showCancelButton: true,
          confirmButtonColor: "#dc3545",
          cancelButtonColor: "#FFD700",
          confirmButtonText: "Sí, rechazar",
          cancelButtonText: "Cancelar",
          background: '#000000',
          color: '#ffffff'
        }).then(async (result) => {
          if (result.isConfirmed) {
            try {
              const response = await axios.put(
                `http://localhost:8000/gestionarSolicitud/${id}?estado=${estado}`
              );
              Swal.fire({
                title: "¡Rechazado!",
                text: response.data.mensaje,
                icon: "info",
                background: '#000000',
                color: '#ffffff',
                confirmButtonColor: "#FFD700"
              });
              const idTorneo = this.$route.params.id_torneo;
              await this.cargarSolicitudes(idTorneo);
              await this.aceptadas(idTorneo);
              await this.rechazadas(idTorneo);
              await this.obtenerTorneo(idTorneo);
            } catch (error) {
              console.error(error);
              const errorMessage = error.response && error.response.data && error.response.data.detail
                               ? error.response.data.detail
                               : "Error al gestionar la solicitud.";
              Swal.fire({
                title: "Error",
                text: errorMessage,
                icon: "error",
                background: '#000000',
                color: '#ffffff',
                confirmButtonColor: "#FFD700"
              });
            }
          }
        });
      }
    },
    verCreador() {
      this.$router.push({
        name: "perfiles",
        params: { documento: this.torneo.creador.documento },
      });
    },
    getImagenUrl(path) {
      return path ? `http://127.0.0.1:8000/${path}` : "";
    },
    verEquipo(id) {
      this.$router.push({ name: "inspeccion_equipo", params: { id } });
    },
    async iniciarTorneo() {
      let confirmMessage = "";
      const minEquiposParaIniciar = 3;

      if (this.equiposAceptados.length < minEquiposParaIniciar) {
        confirmMessage = `¿Estás seguro de continuar el torneo sin cumplir el mínimo de ${minEquiposParaIniciar} equipos aceptados?`;
      } else {
        confirmMessage = "¿Estás seguro de continuar el torneo?";
      }

      Swal.fire({
        title: "¿Estás seguro?",
        text: confirmMessage,
        icon: "warning",
        showCancelButton: true,
        confirmButtonColor: "#FFD700",
        cancelButtonColor: "#dc3545",
        confirmButtonText: "Sí, continuar",
        cancelButtonText: "Cancelar",
        background: '#000000',
        color: '#ffffff'
      }).then(async (result) => {
        if (result.isConfirmed) {
          try {
            const response = await axios.put(
              `http://localhost:8000/torneos/${this.torneo.id_torneo}/estado?nuevo_estado=en juego`
            );
            Swal.fire({
              title: "¡Torneo Iniciado!",
              text: response.data.mensaje,
              icon: "success",
              background: '#000000',
              color: '#ffffff',
              confirmButtonColor: "#FFD700"
            });
            location.reload();
          } catch (error) {
            console.error("Error al iniciar el torneo:", error);
            const errorMessage = error.response && error.response.data && error.response.data.detail
                               ? error.response.data.detail
                               : "No se pudo iniciar el torneo.";
            Swal.fire({
              title: "Error",
              text: errorMessage,
              icon: "error",
              background: '#000000',
              color: '#ffffff',
              confirmButtonColor: "#FFD700"
            });
          }
        }
      });
    },
    async cargarSolicitudes(idTorneo) {
      try {
        const response = await fetch(
          `http://localhost:8000/solicitudes_pendientestorneo/${idTorneo}`
        );
        const data = await response.json();
        if (Array.isArray(data)) {
          this.solicitudes = data;
        } else {
          this.solicitudes = [];
          console.log(data.mensaje);
        }
      } catch (error) {
        console.error("Error al cargar solicitudes:", error);
      }
    },
    async aceptadas(idTorneo) {
      try {
        const response = await fetch(
          `http://localhost:8000/solicitudes_aceptadas/${idTorneo}`
        );
        const data = await response.json();
        if (Array.isArray(data)) {
          this.equiposAceptados = data;
        } else {
          this.equiposAceptados = [];
          console.log(data.mensaje);
        }
      } catch (error) {
        console.error("Error al cargar aceptadas:", error);
      }
    },
    async rechazadas(idTorneo) {
      try {
        const response = await fetch(
          `http://localhost:8000/solicitudes_rechazadas/${idTorneo}`
        );
        const data = await response.json();
        if (Array.isArray(data)) {
          this.solicitudes_rechazadas = data;
        } else {
          this.solicitudes_rechazadas = [];
          console.log(data.mensaje);
        }
      } catch (error) {
        console.error("Error al cargar rechazadas:", error);
      }
    },
    getLogoEquipoUrl(logoEquipo) {
      if (!logoEquipo) return "/placeholder-team.png";
      if (logoEquipo.startsWith("http")) return logoEquipo;
      return `http://localhost:8000/${logoEquipo}`;
    },
    toggleMostrarTodosEquipos() {
      this.mostrarTodosEquipos = !this.mostrarTodosEquipos;
    },
    goToTournamentManagement() {
      location.reload();
    },
    verEstadisticas() {
      console.log("Ver estadísticas del torneo");
    },
    exportarDatos() {
      console.log("Exportar datos del torneo");
    },
    configurarTorneo() {
      console.log("Configurar torneo");
    }
  },
};
</script>

<style scoped>
/* Estilos base mejorados con esquema de colores negro, dorado y blanco */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Playfair+Display:wght@400;500;600;700;800;900&family=Roboto:wght@300;400;500;700;900&display=swap');
@import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css');

* {
  box-sizing: border-box;
  font-family: 'Inter', sans-serif;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

body {
  font-family: 'Inter', sans-serif;
  background: linear-gradient(135deg, #000000 0%, #1a1a1a 50%, #000000 100%);
  color: #ffffff;
  margin: 0;
  padding: 0;
  min-height: 100vh;
}

h1, h2, h3 {
  font-family: 'Playfair Display', serif;
  color: #FFD700;
  margin-bottom: 1rem;
  font-weight: 700;
}

.torneo-container {
  max-width: 1400px;
  min-height: 100vh;
  margin: 0 auto;
  padding: 30px;
  background: linear-gradient(135deg, #000000, #1a1a1a, #000000);
  border-radius: 20px;
  box-shadow: 0 0 50px rgba(255, 215, 0, 0.3), inset 0 1px 0 rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 215, 0, 0.2);
}

.main-content {
  display: flex;
  flex-direction: column;
  gap: 30px;
}

/* Botón Volver Mejorado */
.btn-volver {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  padding: 15px 25px;
  background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
  color: #000000;
  text-decoration: none;
  border-radius: 15px;
  font-weight: 700;
  font-size: 16px;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 8px 30px rgba(255, 215, 0, 0.4);
  margin-bottom: 30px;
  border: 2px solid transparent;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.btn-volver:hover {
  transform: translateY(-3px) scale(1.02);
  box-shadow: 0 12px 40px rgba(255, 215, 0, 0.6);
  background: linear-gradient(135deg, #FFA500 0%, #FFD700 100%);
  border-color: #ffffff;
}

/* Header del Torneo Mejorado */
.torneo-header {
  display: flex;
  align-items: center;
  gap: 30px;
  background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 50%, #1a1a1a 100%);
  padding: 40px;
  border-radius: 20px;
  box-shadow: 0 8px 40px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.1);
  margin-bottom: 30px;
  border: 2px solid rgba(255, 215, 0, 0.3);
  position: relative;
  overflow: hidden;
}

.torneo-header::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 2px;
  background: linear-gradient(90deg, transparent, #FFD700, transparent);
}

.torneo-logo {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  object-fit: cover;
  border: 4px solid #FFD700;
  box-shadow: 0 8px 30px rgba(255, 215, 0, 0.5);
  transition: all 0.3s ease;
}

.torneo-logo:hover {
  transform: scale(1.05);
  box-shadow: 0 12px 40px rgba(255, 215, 0, 0.7);
}

.tournament-info {
  flex: 1;
}

.tournament-title {
  font-family: 'Playfair Display', serif;
  font-size: 3rem;
  font-weight: 800;
  color: #FFD700;
  margin: 0 0 15px 0;
  text-shadow: 2px 2px 8px rgba(0, 0, 0, 0.7);
  background: linear-gradient(135deg, #FFD700, #FFA500);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.tournament-status {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 12px 20px;
  border-radius: 25px;
  font-weight: 700;
  font-size: 16px;
  text-transform: uppercase;
  letter-spacing: 1px;
  border: 2px solid;
  backdrop-filter: blur(10px);
  color: white;
  border:  solid white;
}


.status-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: currentColor;
  animation: pulse 2s infinite;
  box-shadow: 0 0 10px currentColor;
}

/* Indicador de Progreso Mejorado */
.progress-indicator {
  display: flex;
  gap: 25px;
  margin-top: 20px;
}

.progress-step {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 20px;
  border-radius: 25px;
  font-size: 16px;
  font-weight: 700;
  transition: all 0.3s ease;
  backdrop-filter: blur(10px);
}

.progress-step.completed {
  background: rgba(40, 167, 69, 0.3);
  color: #ffffff;
  border: 2px solid #28a745;
  box-shadow: 0 4px 20px rgba(40, 167, 69, 0.4);
}

.progress-step.active {
  background: rgba(255, 215, 0, 0.3);
  color: #ffffff;
  border: 2px solid #FFD700;
  box-shadow: 0 4px 20px rgba(255, 215, 0, 0.4);
}

.step-number {
  width: 25px;
  height: 25px;
  border-radius: 50%;
  background: currentColor;
  color: #000000;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  font-weight: 900;
}

/* Dashboard del Creador Mejorado */
.dashboard-container {
  background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 50%, #1a1a1a 100%);
  border-radius: 20px;
  box-shadow: 0 8px 40px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.1);
  overflow: hidden;
  border: 2px solid rgba(255, 215, 0, 0.3);
  margin-bottom: 30px;
  position: relative;
}

.dashboard-container::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, transparent, #FFD700, transparent);
}

.dashboard-header {
  padding: 30px 40px;
  background: linear-gradient(135deg, #2d2d2d, #1a1a1a);
  border-bottom: 2px solid rgba(255, 215, 0, 0.3);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.dashboard-title {
  display: flex;
  align-items: center;
  gap: 15px;
  font-family: 'Playfair Display', serif;
  font-size: 2.2rem;
  font-weight: 800;
  color: #FFD700;
  margin: 0;
  text-shadow: 2px 2px 8px rgba(0, 0, 0, 0.7);
}

.dashboard-title i {
  color: #FFD700;
  font-size: 2rem;
  filter: drop-shadow(0 0 10px rgba(255, 215, 0, 0.5));
}

.admin-badge {
  padding: 8px 16px;
  background: linear-gradient(135deg, #FFD700, #FFA500);
  color: #000000;
  border-radius: 20px;
  font-weight: 700;
  font-size: 14px;
  text-transform: uppercase;
  letter-spacing: 1px;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.4);
}

.dashboard-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 25px;
  padding: 30px 40px;
}

.stat-card {
  background: linear-gradient(135deg, #2d2d2d, #404040);
  padding: 30px;
  border-radius: 18px;
  display: flex;
  align-items: center;
  gap: 25px;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  border: 2px solid transparent;
  position: relative;
  overflow: hidden;
}

.stat-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 2px;
  background: linear-gradient(90deg, transparent, #FFD700, transparent);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.stat-card:hover::before {
  opacity: 1;
}

.stat-card:hover {
  transform: translateY(-8px) scale(1.02);
  box-shadow: 0 15px 50px rgba(255, 215, 0, 0.4);
  border-color: #FFD700;
}

.stat-card.confirmed {
  border-left: 4px solid #28a745;
}

.stat-card.pending {
  border-left: 4px solid #FFD700;
}

.stat-card.rejected {
  border-left: 4px solid #dc3545;
}

.stat-card.active {
  border-left: 4px solid #28a745;
}

.stat-card.preparing {
  border-left: 4px solid #17a2b8;
}

.stat-icon {
  width: 70px;
  height: 70px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #FFD700, #FFA500);
  color: #000000;
  font-size: 1.8rem;
  font-weight: 900;
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.4);
}

.stat-info h3 {
  font-family: 'Inter', sans-serif;
  font-size: 2.5rem;
  font-weight: 900;
  color: #ffffff;
  margin: 0 0 8px 0;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.5);
}

.stat-info p {
  font-size: 1rem;
  color: #cccccc;
  margin: 0;
  font-weight: 600;
  letter-spacing: 0.5px;
}

/* Creador Card Mejorado */
.creador-card {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: linear-gradient(135deg, #1a1a1a, #2d2d2d);
  padding: 25px 30px;
  border-radius: 18px;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.3);
  margin-bottom: 30px;
  border: 2px solid rgba(255, 215, 0, 0.2);
  transition: all 0.3s ease;
}

.creador-card:hover {
  border-color: #FFD700;
  box-shadow: 0 12px 40px rgba(255, 215, 0, 0.2);
}

.creador-info {
  display: flex;
  align-items: center;
  gap: 20px;
}

.creador-avatar {
  width: 65px;
  height: 65px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #FFD700;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.3);
}

.creador-details {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.creador-label {
  font-size: 14px;
  color: #FFD700;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.creador-nombre {
  font-size: 18px;
  font-weight: 700;
  color: #ffffff;
  margin: 0;
}

.label-tu {
  background: linear-gradient(135deg, #FFD700, #FFA500);
  color: #000000;
  font-size: 0.8rem;
  padding: 4px 10px;
  border-radius: 12px;
  font-weight: 900;
  margin-left: 10px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.btn-profile {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 24px;
  background: transparent;
  color: #FFD700;
  border: 2px solid #FFD700;
  border-radius: 15px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  text-transform: uppercase;
  letter-spacing: 1px;
}

.btn-profile:hover {
  background: #FFD700;
  color: #000000;
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.4);
}

/* Mensaje de Bienvenida Mejorado */
.welcome-card-enhanced {
  background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 50%, #1a1a1a 100%);
  border-radius: 20px;
  padding: 30px;
  margin-bottom: 30px;
  border: 2px solid #FFD700;
  box-shadow: 0 8px 40px rgba(255, 215, 0, 0.3);
  position: relative;
  overflow: hidden;
}

.welcome-card-enhanced::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, #FFD700, #FFA500, #FFD700);
}

.welcome-content {
  display: flex;
  align-items: center;
  gap: 30px;
}

.welcome-icon {
  font-size: 3rem;
  color: #FFD700;
  animation: bounce 2s infinite;
  filter: drop-shadow(0 0 20px rgba(255, 215, 0, 0.5));
}

.welcome-team-info {
  display: flex;
  align-items: center;
  gap: 25px;
  flex: 1;
}

.welcome-team-logo {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  object-fit: cover;
  border: 4px solid #FFD700;
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.4);
}

.welcome-text h3 {
  font-family: 'Playfair Display', serif;
  font-size: 1.8rem;
  color: #FFD700;
  margin: 0 0 10px 0;
  font-weight: 700;
}

.welcome-text p {
  color: #ffffff;
  font-size: 1.1rem;
  margin: 0 0 15px 0;
  line-height: 1.6;
}

.welcome-status {
  display: flex;
  align-items: center;
  gap: 15px;
}

.status-badge.confirmed {
  background: linear-gradient(135deg, #28a745, #20c997);
  color: #ffffff;
  padding: 6px 12px;
  border-radius: 15px;
  font-weight: 700;
  font-size: 12px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  box-shadow: 0 4px 15px rgba(40, 167, 69, 0.3);
}

.participation-date {
  color: #cccccc;
  font-size: 0.9rem;
  font-weight: 500;
}

/* Panel de Acciones Rápidas Mejorado */
.quick-actions-panel {
  background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 50%, #1a1a1a 100%);
  border-radius: 20px;
  box-shadow: 0 8px 40px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.1);
  overflow: hidden;
  border: 2px solid rgba(255, 215, 0, 0.3);
  margin-bottom: 30px;
  position: relative;
}

.quick-actions-panel::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, transparent, #FFD700, transparent);
}

.quick-actions-header {
  padding: 30px 40px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 20px;
}

.quick-actions-header h3 {
  display: flex;
  align-items: center;
  gap: 15px;
  font-family: 'Playfair Display', serif;
  font-size: 1.8rem;
  color: #FFD700;
  margin: 0;
  font-weight: 700;
}

.bulk-actions {
  display: flex;
  gap: 15px;
  flex-wrap: wrap;
}

.btn-bulk-accept,
.btn-bulk-reject,
.btn-select-all,
.btn-clear-selection {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 12px 18px;
  border: 2px solid;
  border-radius: 15px;
  font-weight: 700;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  background: transparent;
}

.btn-bulk-accept {
  color: #28a745;
  border-color: #28a745;
}

.btn-bulk-accept:hover {
  background: #28a745;
  color: #ffffff;
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(40, 167, 69, 0.4);
}

.btn-bulk-reject {
  color: #dc3545;
  border-color: #dc3545;
}

.btn-bulk-reject:hover {
  background: #dc3545;
  color: #ffffff;
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(220, 53, 69, 0.4);
}

.btn-select-all {
  color: #17a2b8;
  border-color: #17a2b8;
}

.btn-select-all:hover {
  background: #17a2b8;
  color: #ffffff;
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(23, 162, 184, 0.4);
}

.btn-clear-selection {
  color: #6c757d;
  border-color: #6c757d;
}

.btn-clear-selection:hover {
  background: #6c757d;
  color: #ffffff;
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(108, 117, 125, 0.4);
}

/* Secciones Mejoradas */
.section-card {
  background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 50%, #1a1a1a 100%);
  border-radius: 20px;
  box-shadow: 0 8px 40px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.1);
  overflow: hidden;
  border: 2px solid rgba(255, 215, 0, 0.2);
  animation: fadeIn 0.6s ease-out;
  position: relative;
}

.section-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 2px;
  background: linear-gradient(90deg, transparent, #FFD700, transparent);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.section-card:hover::before {
  opacity: 1;
}

.info-section {
  min-height: auto;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}

.info-section.expanded {
  border-color: #FFD700;
}

.section-header {
  padding: 30px 40px;
  background: linear-gradient(135deg, #2d2d2d, #1a1a1a);
  border-bottom: 2px solid rgba(255, 215, 0, 0.2);
}

.section-header.collapsible {
  cursor: pointer;
  display: flex;
  justify-content: space-between;
  align-items: center;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.section-header.collapsible:hover {
  background: linear-gradient(135deg, #404040, #2d2d2d);
}

.section-title {
  display: flex;
  align-items: center;
  gap: 15px;
  font-family: 'Playfair Display', serif;
  font-size: 1.8rem;
  font-weight: 700;
  color: #ffffff;
  margin: 0;
}

.section-title i {
  color: #FFD700;
  font-size: 1.5rem;
  filter: drop-shadow(0 0 10px rgba(255, 215, 0, 0.3));
}

.section-title.rejected {
  color: #ff6b6b;
}

.section-title.rejected i {
  color: #ff6b6b;
  filter: drop-shadow(0 0 10px rgba(255, 107, 107, 0.3));
}

.collapse-icon {
  color: #FFD700;
  font-size: 1.3rem;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.count-badge {
  background: linear-gradient(135deg, #FFD700, #FFA500);
  color: #000000;
  font-size: 0.9rem;
  font-weight: 900;
  padding: 6px 12px;
  border-radius: 15px;
  min-width: 30px;
  text-align: center;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.3);
}

.count-badge.pending {
  background: linear-gradient(135deg, #ffc107, #fd7e14);
}

.count-badge.rejected {
  background: linear-gradient(135deg, #dc3545, #c82333);
  color: #ffffff;
}

.section-content {
  padding: 30px 40px;
}

/* Equipos Grid Mejorado */
.equipos-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 25px;
  margin-top: 20px;
  padding: 30px;
  min-height: 250px;
  border: 2px solid rgba(255, 215, 0, 0.3);
  border-radius: 18px;
  background: rgba(45, 45, 45, 0.3);
  backdrop-filter: blur(10px);
}

.equipo-card {
  background: linear-gradient(135deg, #2d2d2d, #404040);
  padding: 25px;
  border-radius: 18px;
  text-align: center;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  border: 2px solid transparent;
  position: relative;
  overflow: hidden;
}

.equipo-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 2px;
  background: linear-gradient(90deg, transparent, #FFD700, transparent);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.equipo-card:hover::before {
  opacity: 1;
}

.equipo-card:hover {
  transform: translateY(-8px) scale(1.02);
  background: linear-gradient(135deg, #404040, #505050);
  border-color: #FFD700;
  box-shadow: 0 15px 50px rgba(255, 215, 0, 0.4);
}

.equipo-card-mi-equipo {
  border: 3px solid #FFD700;
  background: linear-gradient(135deg, #2d2d2d, #3d3d3d);
  transform: scale(1.05);
  box-shadow: 0 8px 40px rgba(255, 215, 0, 0.5);
}

.equipo-card-mi-equipo::before {
  opacity: 1;
}

.equipo-logo {
  width: 70px;
  height: 70px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #FFD700;
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.3);
  margin-bottom: 15px;
  transition: all 0.3s ease;
}

.equipo-card:hover .equipo-logo {
  transform: scale(1.1);
  box-shadow: 0 12px 35px rgba(255, 215, 0, 0.5);
}

.equipo-nombre {
  font-weight: 700;
  color: #ffffff;
  margin: 0 0 12px 0;
  font-size: 16px;
  letter-spacing: 0.5px;
}

.equipo-status {
  background: rgba(40, 167, 69, 0.2);
  color: #28a745;
  padding: 6px 12px;
  border-radius: 15px;
  font-size: 12px;
  font-weight: 700;
  border: 1px solid #28a745;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.show-more-container {
  text-align: center;
  margin-top: 25px;
}

.btn-show-more {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 15px 30px;
  background: transparent;
  color: #FFD700;
  border: 2px solid #FFD700;
  border-radius: 15px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  text-transform: uppercase;
  letter-spacing: 1px;
}

.btn-show-more:hover {
  background: #FFD700;
  color: #000000;
  transform: translateY(-3px);
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.4);
}

/* Botón Continuar Mejorado */
.continue-section {
  text-align: center;
  padding: 40px;
  background: linear-gradient(135deg, #1a1a1a, #2d2d2d);
  border-radius: 20px;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.3);
  border: 2px solid rgba(255, 215, 0, 0.3);
  margin-top: 30px;
}

.btn-continuar {
  display: inline-flex;
  align-items: center;
  gap: 15px;
  padding: 20px 50px;
  background: linear-gradient(135deg, #FFD700, #FFA500);
  color: #000000;
  border: none;
  border-radius: 15px;
  font-weight: 900;
  font-size: 20px;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 8px 30px rgba(255, 215, 0, 0.4);
  text-transform: uppercase;
  letter-spacing: 1px;
  position: relative;
  overflow: hidden;
}

.btn-continuar::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
  transition: left 0.5s;
}

.btn-continuar:hover::before {
  left: 100%;
}

.btn-continuar:hover:not(.disabled) {
  transform: translateY(-4px) scale(1.05);
  box-shadow: 0 15px 50px rgba(255, 215, 0, 0.6);
}

.btn-continuar.disabled {
  background: #404040;
  color: #888888;
  cursor: not-allowed;
  box-shadow: none;
  transform: none;
}

.cupos-mensaje {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  margin-top: 20px;
  color: #28a745;
  font-weight: 700;
  font-size: 16px;
}

/* Mensajes Vacíos */
.empty-message {
  text-align: center;
  padding: 50px 30px;
  color: #888888;
}

.empty-message i {
  font-size: 4rem;
  margin-bottom: 20px;
  color: #FFD700;
  opacity: 0.5;
  filter: drop-shadow(0 0 20px rgba(255, 215, 0, 0.3));
}

.empty-message p {
  font-size: 1.2rem;
  margin: 0;
  font-weight: 600;
}

/* Solicitudes */
.solicitudes-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.solicitud-card {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: linear-gradient(135deg, #2d2d2d, #404040);
  padding: 25px 30px;
  border-radius: 18px;
  border: 2px solid transparent;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
}

.solicitud-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 2px;
  background: linear-gradient(90deg, transparent, #FFD700, transparent);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.solicitud-card:hover::before {
  opacity: 1;
}

.solicitud-card:hover {
  border-color: #FFD700;
  background: linear-gradient(135deg, #404040, #505050);
  transform: translateY(-2px);
  box-shadow: 0 8px 30px rgba(255, 215, 0, 0.3);
}

.solicitud-card.rejected {
  border-color: rgba(255, 107, 107, 0.3);
  background: rgba(255, 107, 107, 0.05);
}

.solicitud-card.enhanced {
  align-items: center;
}

.solicitud-checkbox {
  margin-right: 20px;
}

.checkbox-custom {
  width: 20px;
  height: 20px;
  accent-color: #FFD700;
  cursor: pointer;
  border-radius: 4px;
}

.solicitud-info {
  display: flex;
  align-items: center;
  gap: 20px;
  flex: 1;
}

.solicitud-logo {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #FFD700;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.3);
}

.solicitud-details {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.solicitud-nombre {
  font-weight: 700;
  color: #ffffff;
  margin: 0;
  font-size: 18px;
}

.solicitud-status {
  font-size: 14px;
  color: #FFD700;
  font-weight: 600;
}

.solicitud-actions {
  display: flex;
  gap: 12px;
}

.btn-action {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 10px 16px;
  border: 2px solid;
  border-radius: 12px;
  font-weight: 700;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  background: transparent;
}

.btn-view {
  color: #FFD700;
  border-color: #FFD700;
}

.btn-view:hover {
  background: #FFD700;
  color: #000000;
  transform: translateY(-1px);
}

.btn-accept {
  color: #28a745;
  border-color: #28a745;
}

.btn-accept:hover {
  background: #28a745;
  color: #ffffff;
  transform: translateY(-1px);
  box-shadow: 0 4px 15px rgba(40, 167, 69, 0.3);
}

.btn-reject {
  color: #dc3545;
  border-color: #dc3545;
}

.btn-reject:hover {
  background: #dc3545;
  color: #ffffff;
  transform: translateY(-1px);
  box-shadow: 0 4px 15px rgba(220, 53, 69, 0.3);
}

/* Información del Torneo */
.info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 30px;
}

.info-group {
  background: linear-gradient(135deg, #2d2d2d, #404040);
  padding: 30px;
  border-radius: 18px;
  border: 2px solid rgba(255, 215, 0, 0.2);
  transition: all 0.3s ease;
}

.info-group:hover {
  border-color: #FFD700;
  box-shadow: 0 8px 30px rgba(255, 215, 0, 0.2);
}

.info-group h3 {
  font-family: 'Playfair Display', serif;
  color: #FFD700;
  font-size: 1.5rem;
  margin: 0 0 25px 0;
  font-weight: 700;
  border-bottom: 3px solid #FFD700;
  padding-bottom: 12px;
}

.info-item {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 18px;
  gap: 20px;
}

.info-item.full-width {
  flex-direction: column;
  gap: 10px;
}

.info-label {
  font-weight: 700;
  color: #cccccc;
  min-width: 140px;
  font-size: 15px;
}

.info-value {
  color: #ffffff;
  text-align: right;
  font-weight: 600;
}

.info-value.cost {
  color: #FFD700;
  font-weight: 900;
  font-size: 18px;
}

.info-value.rules {
  background: #1a1a1a;
  padding: 20px;
  border-radius: 15px;
  text-align: left;
  line-height: 1.6;
  border-left: 4px solid #FFD700;
}

.btn-maps {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 15px 25px;
  background: linear-gradient(135deg, #FFD700, #FFA500);
  color: #000000;
  text-decoration: none;
  border-radius: 15px;
  font-weight: 700;
  margin: 20px 0;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.4);
  text-transform: uppercase;
  letter-spacing: 1px;
}

.btn-maps:hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 35px rgba(255, 215, 0, 0.6);
  color: #000000;
}

.cancha-image-container {
  margin-top: 25px;
  text-align: center;
}

.cancha-img {
  max-width: 100%;
  height: auto;
  border-radius: 15px;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.3);
  border: 3px solid #FFD700;
}

/* Tournament Started View */
.tournament-started-view {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 500px;
}

.started-container {
  text-align: center;
  background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 50%, #1a1a1a 100%);
  padding: 80px 60px;
  border-radius: 25px;
  box-shadow: 0 15px 60px rgba(0, 0, 0, 0.5);
  border: 3px solid #FFD700;
  position: relative;
  overflow: hidden;
}

.started-container::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: linear-gradient(90deg, #FFD700, #FFA500, #FFD700);
}

.started-icon {
  font-size: 5rem;
  margin-bottom: 30px;
  animation: bounce 2s infinite;
  filter: drop-shadow(0 0 30px rgba(255, 215, 0, 0.5));
}

.started-title {
  font-family: 'Playfair Display', serif;
  font-size: 3rem;
  color: #FFD700;
  margin-bottom: 20px;
  font-weight: 800;
  text-shadow: 2px 2px 8px rgba(0, 0, 0, 0.7);
}

.started-description {
  font-size: 1.3rem;
  color: #cccccc;
  margin-bottom: 40px;
  line-height: 1.8;
}

.btn-management {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  padding: 18px 40px;
  background: linear-gradient(135deg, #FFD700, #FFA500);
  color: #000000;
  border: none;
  border-radius: 15px;
  font-weight: 700;
  font-size: 18px;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 8px 30px rgba(255, 215, 0, 0.4);
  text-transform: uppercase;
  letter-spacing: 1px;
}

.btn-management:hover {
  transform: translateY(-3px) scale(1.02);
  box-shadow: 0 15px 50px rgba(255, 215, 0, 0.6);
}

/* Access Denied */
.access-denied-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 80vh;
}

.access-denied-card {
  text-align: center;
  background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 50%, #1a1a1a 100%);
  padding: 80px 60px;
  border-radius: 25px;
  box-shadow: 0 15px 60px rgba(0, 0, 0, 0.5);
  border: 3px solid #dc3545;
}

.access-denied-card i {
  font-size: 5rem;
  color: #dc3545;
  margin-bottom: 30px;
  filter: drop-shadow(0 0 30px rgba(220, 53, 69, 0.5));
}

.access-denied-title {
  font-family: 'Playfair Display', serif;
  font-size: 3rem;
  color: #dc3545;
  margin-bottom: 20px;
  font-weight: 800;
}

.access-denied-text {
  font-size: 1.3rem;
  color: #cccccc;
  margin-bottom: 40px;
  line-height: 1.8;
}

.btn-home {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  padding: 18px 40px;
  background: linear-gradient(135deg, #dc3545, #c82333);
  color: #ffffff;
  border: none;
  border-radius: 15px;
  font-weight: 700;
  font-size: 18px;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 8px 30px rgba(220, 53, 69, 0.4);
  text-decoration: none;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.btn-home:hover {
  transform: translateY(-3px) scale(1.02);
  box-shadow: 0 15px 50px rgba(220, 53, 69, 0.6);
}

/* Responsive Design */
@media (max-width: 1200px) {
  .torneo-container {
    padding: 25px;
  }
  
  .dashboard-cards {
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  }
}

@media (max-width: 768px) {
  .torneo-container {
    padding: 20px;
  }

  .tournament-title {
    font-size: 2.2rem;
  }

  .torneo-header {
    flex-direction: column;
    text-align: center;
    gap: 20px;
    padding: 30px;
  }

  .welcome-content {
    flex-direction: column;
    text-align: center;
  }

  .welcome-team-info {
    flex-direction: column;
    text-align: center;
  }

  .creador-card {
    flex-direction: column;
    gap: 20px;
    text-align: center;
  }

  .equipos-grid {
    grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
    gap: 20px;
    padding: 25px;
  }

  .solicitud-card {
    flex-direction: column;
    gap: 20px;
    text-align: center;
  }

  .solicitud-actions {
    justify-content: center;
  }

  .info-grid {
    grid-template-columns: 1fr;
    gap: 25px;
  }

  .info-item {
    flex-direction: column;
    gap: 8px;
  }

  .info-value {
    text-align: left;
  }

  .section-header,
  .section-content {
    padding: 25px 30px;
  }

  .dashboard-cards {
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 20px;
    padding: 25px 30px;
  }

  .quick-actions-header {
    flex-direction: column;
    align-items: stretch;
    padding: 25px 30px;
  }

  .bulk-actions {
    justify-content: center;
    flex-direction: column;
  }

  .progress-indicator {
    flex-direction: column;
    gap: 15px;
  }
}

@media (max-width: 480px) {
  .tournament-title {
    font-size: 1.8rem;
  }

  .btn-continuar {
    padding: 18px 30px;
    font-size: 18px;
  }

  .started-container {
    padding: 60px 30px;
  }

  .started-title {
    font-size: 2.5rem;
  }

  .dashboard-cards {
    grid-template-columns: 1fr;
  }

  .bulk-actions {
    flex-direction: column;
  }

  .btn-bulk-accept,
  .btn-bulk-reject,
  .btn-select-all,
  .btn-clear-selection {
    width: 100%;
    justify-content: center;
  }
  .welcome-content {
    gap: 20px;
  }

  .welcome-team-info {
    gap: 15px;
  }

  .torneo-header {
    padding: 25px 20px;
  }

  .section-header,
  .section-content {
    padding: 20px 25px;
  }

  .dashboard-header {
    padding: 25px 30px;
  }

  .dashboard-cards {
    padding: 20px 25px;
  }
}

/* Animaciones */
@keyframes pulse {
  0%, 100% {
    opacity: 1;
    transform: scale(1);
  }
  50% {
    opacity: 0.7;
    transform: scale(1.05);
  }
}

@keyframes bounce {
  0%, 20%, 50%, 80%, 100% {
    transform: translateY(0);
  }
  40% {
    transform: translateY(-15px);
  }
  60% {
    transform: translateY(-8px);
  }
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateX(-30px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

@keyframes glow {
  0%, 100% {
    box-shadow: 0 0 20px rgba(255, 215, 0, 0.3);
  }
  50% {
    box-shadow: 0 0 30px rgba(255, 215, 0, 0.6);
  }
}

/* Efectos de hover adicionales */
.torneo-logo:hover {
  animation: glow 2s infinite;
}

.stat-card:hover .stat-icon {
  transform: scale(1.1) rotate(5deg);
}

.equipo-card:hover .equipo-logo {
  animation: pulse 1s infinite;
}

.btn-continuar:hover {
  animation: glow 1.5s infinite;
}

/* Scrollbar personalizado */
::-webkit-scrollbar {
  width: 12px;
}

::-webkit-scrollbar-track {
  background: #1a1a1a;
  border-radius: 6px;
}

::-webkit-scrollbar-thumb {
  background: linear-gradient(135deg, #FFD700, #FFA500);
  border-radius: 6px;
  border: 2px solid #1a1a1a;
}

::-webkit-scrollbar-thumb:hover {
  background: linear-gradient(135deg, #FFA500, #FFD700);
}

/* Efectos de selección de texto */
::selection {
  background: rgba(255, 215, 0, 0.3);
  color: #ffffff;
}

::-moz-selection {
  background: rgba(255, 215, 0, 0.3);
  color: #ffffff;
}

/* Estilos para elementos focus */
button:focus,
input:focus,
.btn-volver:focus,
.btn-profile:focus,
.btn-maps:focus {
  outline: 2px solid #FFD700;
  outline-offset: 2px;
}

/* Mejoras en la accesibilidad */
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}

/* Estados de loading */
.loading {
  opacity: 0.6;
  pointer-events: none;
  position: relative;
}

.loading::after {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: 20px;
  height: 20px;
  margin: -10px 0 0 -10px;
  border: 2px solid #FFD700;
  border-radius: 50%;
  border-top: 2px solid transparent;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

/* Transiciones suaves para todos los elementos */
* {
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

/* Mejoras en los contrastes para mejor legibilidad */
.high-contrast {
  filter: contrast(1.2) brightness(1.1);
}

/* Efectos de partículas doradas */
.particle-container {
  position: relative;
  overflow: hidden;
}

.particle-container::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-image: radial-gradient(2px 2px at 20% 30%, #FFD700, transparent),
                    radial-gradient(2px 2px at 40% 70%, #FFA500, transparent),
                    radial-gradient(1px 1px at 90% 40%, #FFD700, transparent);
  background-repeat: repeat;
  background-size: 200px 200px;
  animation: sparkle 3s linear infinite;
  pointer-events: none;
  opacity: 0.1;
}

@keyframes sparkle {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-10px); }
}

/* Aplicar efectos de partículas a elementos específicos */
.torneo-header,
.dashboard-container,
.welcome-card-enhanced {
  position: relative;
}

.torneo-header::after,
.dashboard-container::after,
.welcome-card-enhanced::after {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-image: radial-gradient(1px 1px at 20% 30%, #FFD700, transparent),
                    radial-gradient(1px 1px at 40% 70%, #FFA500, transparent);
  background-repeat: repeat;
  background-size: 100px 100px;
  animation: sparkle 4s linear infinite;
  pointer-events: none;
  opacity: 0.05;
  z-index: 1;
}

/* Asegurar que el contenido esté por encima de las partículas */
.torneo-header > *,
.dashboard-container > *,
.welcome-card-enhanced > * {
  position: relative;
  z-index: 2;
}
</style>