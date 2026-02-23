<template>
  <div v-if="cargando" class="loading-overlay">
    <div class="spinner"></div>
    <p class="loading-text">Cargando partido...</p>
  </div>
  <div v-else-if="se_muestra_o_no && partido.estado !== 'finalizado'" class="container-principal">
    <div class="header-controls">
      <button class="btn-volver" @click="$router.go(-1)">← Volver</button>
    </div>
    <div v-if="mostrarImagen" class="modal-overlay" @click="mostrarImagen = false">
      <img :src="urlLogoPartido()" class="imagen-ampliada" />
    </div>

    <div class="sala-espera">
      <div class="seccion-partido">
        <div class="partido-header">
          <img :src="urlLogoPartido()" alt="Logo del Partido" class="logo-partido" @click="mostrarImagen = true" />
          <div class="partido-info">
            <h1 class="partido-nombre">{{ partido.nombre }}</h1>
            <button @click="mostrarModalInfo = true" class="btn-info">
              <span class="icon-info">ℹ️</span> Ver Información Completa
            </button>
          </div>
        </div>
        <div class="creador-card" @click="irPerfilCreador">
          <div class="creador-badge">{{ esCreador ? 'TÚ - Creador' : 'Creador' }}</div>
          <img :src="urlLogoCreador()" alt="Logo Creador" class="creador-avatar" />
          <p class="creador-nombre">{{creador.nombre }}</p>
        </div>
      </div>
      <div v-if="mostrarModalInfo" class="modal-overlay" @click="mostrarModalInfo = false">
        <div class="modal-info" @click.stop>
          <h2 class="modal-titulo">📋 Información del Partido</h2>
          
          <div class="info-grid">
            <div class="info-item">
              <span class="info-label">ID</span>
              <span class="info-value">{{ partido.id_partido }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">Lugar</span>
              <span class="info-value">{{ partido.lugar }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">Hora</span>
              <span class="info-value">{{ partido.hora }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">Día</span>
              <span class="info-value">{{ partido.dia }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">Apuesta</span>
              <span class="info-value">{{ partido.apuesta }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">Tipo de Fútbol</span>
              <span class="info-value">{{ partido.tipo }}</span>
            </div>
            <div class="info-item info-full">
              <span class="info-label">Reglas</span>
              <span class="info-value">{{ partido.reglas }}</span>
            </div>
            <div class="info-item info-full">
              <span class="info-label">Cómo llegar</span>
              <span class="info-value">{{ partido.comoLlegar }}</span>
            </div>
            <div class="info-item info-full">
              <span class="info-label">Ubicación</span>
              <a :href="'https://www.google.com/maps?q=' + partido.ubicacion" target="_blank" class="link-mapa">
                {{ partido.ubicacion }} 🗺️
              </a>
            </div>
          </div>

          <img v-if="partido.imagenCancha" :src="urlCancha()" alt="Cancha" class="cancha-imagen" @click="ampliarImagen = true" />
          
          <button @click="mostrarModalInfo = false" class="btn-cerrar">Cerrar</button>
        </div>
      </div>

      <div class="seccion-enfrentamiento">
        <h2 class="seccion-titulo">Enfrentamiento</h2>
        
        <div class="equipos-vs">
          <div class="equipo-card equipo-local" :class="{ 'equipo-propio': esMiEquipo(equipo1.id) }">
            <div class="equipo-badge">{{ esMiEquipo(equipo1.id) ? 'TÚ - Local' : 'Local' }}</div>
            <img :src="urlLogoequipo()" alt="Logo Equipo 1" class="equipo-logo" @click="irAInspeccionDesdeEquipo(equipo1.id)" />
            <h3 class="equipo-nombre">{{equipo1.nombre }}</h3>
          </div>
          <div class="vs-divider">
            <span class="vs-texto">VS</span>
          </div>
          <div v-if="equipo2.nombre" class="equipo-card equipo-visitante" :class="{ 'equipo-propio': esMiEquipo(equipo2.id) }">
            <div class="equipo-badge">{{ esMiEquipo(equipo2.id) ? 'TÚ - Visitante' : 'Visitante' }}</div>
            <img :src="urlLogoequipo2()" alt="Logo Equipo 2" class="equipo-logo" @click="irAInspeccionDesdeEquipo(equipo2.id)" />
            <h3 class="equipo-nombre">{{ esMiEquipo(equipo2.id) ? 'Tu Equipo' : equipo2.nombre }}</h3>
          </div>
          <div v-else class="equipo-card equipo-pendiente">
            <div class="equipo-badge">Pendiente</div>
            <img :src="'https://ih1.redbubble.net/image.3848000300.8770/flat,750x,075,f-pad,750x1000,f8f8f8.jpg'" alt="Esperando" class="equipo-logo equipo-logo-pending" />
            <h3 class="equipo-nombre-pending">Esperando rival...</h3>
            <p class="equipo-subtexto">Revisa el buzón de solicitudes</p>
          </div>
        </div>
        <div class="acciones-partido">
          <div v-if="equipo2 && equipo2.nombre">
            <button class="btn-iniciar" @click="iniciarPartido">⚽ Iniciar Partido</button>
            <button @click="mostrarModal = true" class="btn-cancelar-partido">🚫 Cancelar Enfrentamiento</button>
          </div>

          <div v-else class="acciones-sin-rival">
            <button @click="toggleBuzon" class="btn-buzon">
              📬 {{ mostrarBuzon ? 'Cerrar Buzón' : `Ver Solicitudes (${buzonEquipos.length})` }}
            </button>
            <button @click="chao" class="btn-eliminar-partido">🗑️ Cancelar Partido</button>
          </div>
        </div>
      </div>
      <div v-if="mostrarModal" class="modal-overlay">
        <div class="modal-confirmacion">
          <div class="modal-icono">⚠️</div>
          <h3 class="modal-titulo">Cancelar Enfrentamiento</h3>
          <p class="modal-texto">Si cancelas el enfrentamiento, se considerará derrota por inasistencia y tu equipo perderá 1-0.</p>
          <div class="modal-acciones">
            <button @click="confirmarCancelacion" class="btn-confirmar">Confirmar</button>
            <button @click="mostrarModal = false" class="btn-rechazar">Cancelar</button>
          </div>
        </div>
      </div>

      <div v-if="mostrarBuzon" class="seccion-buzon">
        <div class="buzon-header">
          <h2 class="buzon-titulo">📬 Buzón de Solicitudes</h2>
          <span class="buzon-contador">{{ buzonEquipos.length }} solicitud{{ buzonEquipos.length !== 1 ? 'es' : '' }}</span>
        </div>
        <p class="buzon-frase">"Solo tienes una oportunidad. Elige con inteligencia."</p>

        <div class="buzon-lista" v-if="buzonEquipos.length">
          <div v-for="(equipo, index) in buzonEquipos" :key="index" class="solicitud-card">
            <div class="solicitud-info">
              <img :src="urlLogoxx(equipo.logo)" alt="Logo" class="solicitud-logo" />
              <div class="solicitud-detalles">
                <h4 class="solicitud-nombre">{{ equipo.nombre.slice(0, 20) }}</h4>
                <button @click="irAInspeccion(equipo.id_equipooo)" class="btn-ver-detalles">👁️ Ver Detalles</button>
              </div>
            </div>
            <div class="solicitud-acciones">
              <button @click="aceptarEquipo(index)" class="btn-aceptar">✓ Aceptar</button>
              <button @click="rechazarEquipo(index)" class="btn-rechazar">✕ Rechazar</button>
            </div>
          </div>
        </div>

        <div v-else class="buzon-vacio">
          <p>📭 No hay solicitudes pendientes</p>
        </div>
      </div>
      <div v-if="ampliarImagen" class="modal-overlay" @click="ampliarImagen = false">
        <img :src="urlCancha()" alt="Cancha" class="imagen-ampliada" />
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import { useUsuarios } from '@/stores/usuario';
import Swal from 'sweetalert2';

export default {
  name: "SalaDeEspera",
  data() {
    return {
      cargando: true,
      ampliarImagen: false,
      mostrarModalCreador: false,
      mostrarModal: false,
      mostrarBuzon: false,
      mostrarImagen: false,
      mostrarModalInfo: false,
      partido: {
        nombre: '',
        logo: '',
        reglas: '',
        hora: '',
        dia: '',
        apuesta: '',
        ubicacion: '',
        imagenCancha: '',
        tipo: '',
        comoLlegar: '',
        lugar: '',
        estado: '',
        documento: ''
      },
      equipo1: {
        nombre: 'Furia Roja',
        logo: 'https://cdn-icons-png.flaticon.com/512/616/616408.png',
        id: null 
      },
      equipo2: {
        nombre: '',
        logo: '',
        id: null 
      },
      creador: {
        nombre: '',
        logo: '',
        documento: ''
      },
      buzonEquipos: []
    };
  },
  created() {
    const usuariosStore = useUsuarios();
    const idPartido = this.$route.params.id;
    
    axios.get(`http://localhost:8000/partido/${idPartido}`)
      .then(response => {
        const data = response.data;
        this.partido = {
          estado: data.estado_partido,
          documento: data.creador.documento,
          nombre: data.name,
          logo: data.logomatch,
          reglas: data.reglas,
          hora: data.hora,
          dia: data.dia,
          apuesta: data.apuesta,
          ubicacion: data.ubicacionpartido,
          imagenCancha: data.imagen_cancha,
          tipo: data.tipo_futbol,
          comoLlegar: data.como_llegar,
          lugar: data.lugar,
          id_partido: data.id_Partido,
        };

        const equipos = data.equipo_local;
        if (equipos) {
          axios.get(`http://localhost:8000/equipos_traer/${equipos}`)
            .then(res => {
              this.equipo1 = {
                nombre: res.data.nombreteam,
                logo: res.data.logoTeam || 'https://cdn-icons-png.flaticon.com/512/616/616408.png',
                id: res.data.Id_team
              };
            })
            .catch(err => {
              console.error("Error al cargar equipo1:", err);
            });
        }

        const equipoVisitante = data.equipo_visitante;
        if (equipoVisitante) {
          axios.get(`http://localhost:8000/equipos_traer/${equipoVisitante}`)
            .then(res => {
              this.equipo2 = {
                nombre: res.data.nombreteam,
                logo: res.data.logoTeam || 'https://cdn-icons-png.flaticon.com/512/616/616408.png',
                id: res.data.Id_team
              };
            })
            .catch(err => {
              console.error("Error al cargar equipo2:", err);
            });
        }

        const creadorId = data.creador.documento;
        if (creadorId) {
          axios.get(`http://localhost:8000/api/usuario/${creadorId}`)
            .then(res => {
              this.creador = {
                documento: data.Documento_Creador_P,
                nombre: res.data.nombre,
                logo: res.data.imagen || 'https://cdn-icons-png.flaticon.com/512/2202/2202112.png'
              };
            })
            .catch(error => {
              console.error("Error al cargar el creador del partido:", error);
            });
        }

        this.obtenerSolicitudesPendientes();
        this.cargando = false;
      })
      .catch(error => {
        console.error("Error al cargar datos del partido:", error);
        this.cargando = false;
      });
  },
  methods: {
    esMiEquipo(idEquipo) {
      const usuariosStore = useUsuarios();
      return usuariosStore.usuario.equipo_tiene === idEquipo;
    },

    irAInspeccionDesdeEquipo(id) {
      if (id) {
        this.$router.push(`/inspeccion_equipo/${id}`);
      } else {
        console.warn("No se pudo inspeccionar el equipo porque no se encontró su ID.");
      }
    },
    
    aceptarEquipo(index) {
      const idSolicitud = this.buzonEquipos[index].id_solicitud;
      
      Swal.fire({
        title: '¿Aceptar equipo?',
        text: `¿Estás seguro de aceptar al equipo "${this.buzonEquipos[index].nombre}"?`,
        icon: 'question',
        showCancelButton: true,
        confirmButtonText: 'Sí, aceptar',
        cancelButtonText: 'Cancelar',
        background: '#0a0a0a',
        color: '#fff',
        buttonsStyling: false,
        customClass: {
          confirmButton: 'swal-btn-confirmar',
          cancelButton: 'swal-btn-cancelar',
          popup: 'swal-popup'
        }
      }).then((result) => {
        if (result.isConfirmed) {
          axios.post(`http://localhost:8000/aceptar_solicitud/${idSolicitud}`)
            .then(response => {
              this.equipo2.nombre = this.buzonEquipos[index].nombre;
              this.equipo2.logo = this.buzonEquipos[index].logo;
              this.equipo2.id = this.buzonEquipos[index].id_equipooo;
              this.buzonEquipos.splice(index, 1);
              this.mostrarBuzon = false;
              
              Swal.fire({
                title: 'Aceptado',
                text: 'Equipo aceptado exitosamente',
                icon: 'success',
                background: '#0a0a0a',
                color: '#fff',
                buttonsStyling: false,
                customClass: {
                  popup: 'swal-popup'
                }
              });
            })
            .catch(error => {
              console.error("Error al aceptar la solicitud:", error);
              Swal.fire({
                title: 'Error',
                text: 'Hubo un error al aceptar la solicitud.',
                icon: 'error',
                background: '#0a0a0a',
                color: '#fff',
                buttonsStyling: false,
                customClass: {
                  popup: 'swal-popup'
                }
              });
            });
        }
      });
    },

    irAInspeccion(id) {
      this.$router.push(`/inspeccion_equipo/${id}`);
    },

    irPerfilCreador() {
      this.$router.push(`/perfiles/${this.partido.documento}`);
    },

    rechazarEquipo(index) {
      Swal.fire({
        title: '¿Rechazar equipo?',
        text: `¿Estás seguro de rechazar al equipo "${this.buzonEquipos[index].nombre}"?`,
        icon: 'warning',
        showCancelButton: true,
        confirmButtonText: 'Sí, rechazar',
        cancelButtonText: 'Cancelar',
        background: '#0a0a0a',
        color: '#fff',
        buttonsStyling: false,
        customClass: {
          confirmButton: 'swal-btn-rechazar',
          cancelButton: 'swal-btn-cancelar',
          popup: 'swal-popup'
        }
      }).then((result) => {
        if (result.isConfirmed) {
          this.buzonEquipos.splice(index, 1);
          Swal.fire({
            title: 'Rechazado',
            text: 'Equipo rechazado',
            icon: 'info',
            background: '#0a0a0a',
            color: '#fff',
            buttonsStyling: false,
            customClass: {
              popup: 'swal-popup'
            }
          });
        }
      });
    },

    toggleBuzon() {
      this.mostrarBuzon = !this.mostrarBuzon;
    },

    chao() {
      const idPartido = this.$route.params.id;

      Swal.fire({
        title: '¿Eliminar partido?',
        text: 'Actualmente no hay competidores registrados, por lo que no se perderá información importante.',
        icon: 'warning',
        showCancelButton: true,
        confirmButtonText: 'Sí, eliminar',
        cancelButtonText: 'Cancelar',
        reverseButtons: true,
        background: '#0a0a0a',
        color: '#FFFFFF',
        buttonsStyling: false,
        customClass: {
          confirmButton: 'swal-btn-eliminar',
          cancelButton: 'swal-btn-cancelar',
          popup: 'swal-popup'
        }
      }).then((result) => {
        if (result.isConfirmed) {
          axios.delete(`http://localhost:8000/partidos/${idPartido}`)
            .then((response) => {
              Swal.fire({
                title: 'Eliminado',
                text: response.data.mensaje,
                icon: 'success',
                background: '#0a0a0a',
                color: '#fff',
                buttonsStyling: false,
                customClass: {
                  popup: 'swal-popup'
                }
              });
              this.$router.push('/partidos_creados');
            })
            .catch((error) => {
              Swal.fire({
                title: 'Error',
                text: 'Ocurrió un error al intentar eliminar el partido.',
                icon: 'error',
                background: '#0a0a0a',
                color: '#fff',
                buttonsStyling: false,
                customClass: {
                  popup: 'swal-popup'
                }
              });
            });
        }
      });
    },

    obtenerSolicitudesPendientes() {
      const idPartido = this.$route.params.id;

      axios.get(`http://localhost:8000/solicitudes_pendientesPartidos/${idPartido}`)
        .then(response => {
          if (response.data && response.data.solicitudes_pendientes) {
            const promesas = response.data.solicitudes_pendientes.map(solicitud => {
              const idEquipo = solicitud.id_equipo;
              const idSolicitud = solicitud.id_solicitud;
              
              return axios.get(`http://localhost:8000/equipos/${idEquipo}/detalle`)
                .then(equipoResponse => {
                  return {
                    id_equipooo: idEquipo, 
                    id_solicitud: idSolicitud,
                    nombre: equipoResponse.data.equipo.nombre,
                    logo: equipoResponse.data.equipo.logo || 'https://default-logo-url.png'
                  };
                })
                .catch(error => {
                  console.error(`Error al obtener detalles del equipo ${idEquipo}:`, error);
                  return {
                    id_equipooo: idEquipo,
                    id_solicitud: idSolicitud,
                    nombre: 'Equipo desconocido',
                    logo: 'https://default-logo-url.png'
                  };
                });
            });

            Promise.all(promesas)
              .then(equipos => {
                this.buzonEquipos = equipos;
              })
              .catch(error => {
                console.error("Error al obtener los detalles de los equipos:", error);
              });
          } else {
            this.buzonEquipos = [];
          }
        })
        .catch(error => {
          console.error("Error al obtener solicitudes pendientes:", error);
        });
    },

    iniciarPartido() {
      const hoy = new Date();
      const [dia, mes, año] = this.partido.dia.split('/').map(Number);
      const fechaPartido = new Date(año, mes - 1, dia);
      
      if (hoy < fechaPartido) {
        Swal.fire({
          title: 'Espera',
          text: 'El partido aún no puede comenzar. Espera al día programado.',
          icon: 'warning',
          background: '#0a0a0a',
          color: '#fff',
          buttonsStyling: false,
          customClass: {
            popup: 'swal-popup'
          }
        });
      } else {
        const idPartido = this.$route.params.id;
        this.$router.push(`/resultados_partidos/${idPartido}`);
      }
    },

    confirmarCancelacion() {
      const usuariosStore = useUsuarios();
      const id_equipo = usuariosStore.usuario.equipo_tiene;
      const id_partido = this.$route.params.id;

      if (!id_equipo) {
        Swal.fire({
          title: 'Error',
          text: 'No tienes un equipo asignado para cancelar el partido.',
          icon: 'error',
          background: '#0a0a0a',
          color: '#fff',
          buttonsStyling: false,
          customClass: {
            popup: 'swal-popup'
          }
        });
        return;
      }

      axios.post(`http://localhost:8000/cancelar_partido/${id_partido}/${id_equipo}`)
        .then(response => {
          Swal.fire({
            title: 'Cancelado',
            text: response.data.mensaje || 'Partido cancelado correctamente.',
            icon: 'success',
            background: '#0a0a0a',
            color: '#fff',
            buttonsStyling: false,
            customClass: {
              popup: 'swal-popup'
            }
          });
          this.$router.push({ name: 'partidos_creados' });
        })
        .catch(error => {
          console.error("Error al cancelar el partido:", error);
          Swal.fire({
            title: 'Error',
            text: 'Hubo un error al cancelar el partido. Inténtalo de nuevo.',
            icon: 'error',
            background: '#0a0a0a',
            color: '#fff',
            buttonsStyling: false,
            customClass: {
              popup: 'swal-popup'
            }
          });
        });
    },

    urlLogoequipo() {
      return this.equipo1.logo ? `http://127.0.0.1:8000/${this.equipo1.logo}` : '';
    },
    
    urlLogoxx(rutaLogo) {
      return rutaLogo ? `http://127.0.0.1:8000/${rutaLogo}` : '';
    },
    
    urlLogoequipo2() {
      return this.equipo2.logo ? `http://127.0.0.1:8000/${this.equipo2.logo}` : '';
    },
    
    urlLogoPartido() {
      return this.partido.logo ? `http://127.0.0.1:8000/${this.partido.logo}` : '';
    },
    
    urlCancha() {
      return this.partido.imagenCancha ? `http://127.0.0.1:8000/${this.partido.imagenCancha}` : '';
    },
    
    urlLogoCreador() {
      return this.creador.logo ? `http://127.0.0.1:8000/${this.creador.logo}` : 'https://cdn-icons-png.flaticon.com/512/2202/2202112.png';
    }
  },
  
  computed: {
    esCreador() {
      const usuariosStore = useUsuarios();
      return usuariosStore.usuario.documento === this.partido.documento;
    },

    se_muestra_o_no() {
      if (!this.esCreador && !this.cargando) {
        Swal.fire({
          title: 'Acceso Denegado',
          text: 'No tienes permisos para ver esta sala. Solo el creador del partido puede acceder.',
          icon: 'error',
          background: '#0a0a0a',
          color: '#fff',
          confirmButtonText: 'Entendido',
          buttonsStyling: false,
          customClass: {
            confirmButton: 'swal-btn-cancelar',
            popup: 'swal-popup'
          }
        }).then(() => {
          this.$router.push('/partidos_creados');
        });
      }
      
      return this.esCreador;
    }
  }
};
</script>

<style scoped> 
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

.loading-overlay {
    position: fixed;
    inset: 0;
    background: #0a0a0a;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    z-index: 9999;
}

.spinner {
    width: 70px;
    height: 70px;
    border: 5px solid #1a1a1a;
    border-top: 5px solid #D4AF37;
    border-radius: 50%;
    animation: spin 1s linear infinite;
}

@keyframes spin {
    to { transform: rotate(360deg); }
}

.loading-text {
    color: #D4AF37;
    font-size: 1.25rem;
    margin-top: 20px;
    font-weight: 600;
    letter-spacing: 1px;
    animation: pulse 1.5s ease-in-out infinite;
}

@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.6; }
}

.container-principal {
    min-height: 100vh;
    background: linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%);
    padding: 20px;
}

.header-controls {
    max-width: 1400px;
    margin: 0 auto 20px;
}

.btn-volver {
    background: transparent;
    color: #D4AF37;
    border: 2px solid #D4AF37;
    padding: 12px 28px;
    border-radius: 8px;
    font-weight: 600;
    font-size: 1rem;
    cursor: pointer;
    transition: all 0.3s ease;
}

.btn-volver:hover {
    background: #D4AF37;
    color: #0a0a0a;
    transform: translateX(-4px);
}

.sala-espera {
    max-width: 1400px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 30px;
}

.seccion-partido {
    background: #1a1a1a;
    border: 2px solid #D4AF37;
    border-radius: 16px;
    padding: 30px;
    box-shadow: 0 8px 32px rgba(212, 175, 55, 0.1);
}

.partido-header {
    display: flex;
    align-items: center;
    gap: 30px;
    padding-bottom: 25px;
    border-bottom: 1px solid rgba(212, 175, 55, 0.2);
    margin-bottom: 25px;
}

.logo-partido {
    width: 100px;
    height: 100px;
    border-radius: 50%;
    border: 3px solid #D4AF37;
    object-fit: cover;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow:
    0 0 20px rgba(212, 175, 55, 0.3);
}

.logo-partido:hover {
    transform: scale(1.08);
    box-shadow: 0 0 30px rgba(212, 175, 55, 0.5);
}

.partido-info {
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 15px;
}

.partido-nombre {
    font-size: 2.5rem;
    font-weight: 700;
    color: #FFFFFF;
    margin: 0;
    letter-spacing: 1px;
    text-shadow: 0 2px 10px rgba(212, 175, 55, 0.3);
}

.btn-info {
    background: linear-gradient(135deg, #D4AF37, #F4D03F);
    color: #0a0a0a;
    padding: 12px 24px;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    font-size: 1rem;
    cursor: pointer;
    transition: all 0.3s ease;
    display: inline-flex;
    align-items: center;
    gap: 8px;
    align-self: flex-start;
    box-shadow: 0 4px 15px rgba(212, 175, 55, 0.3);
}

.btn-info:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(212, 175, 55, 0.5);
}

.icon-info {
    font-size: 1.1rem;
}

.creador-card {
    display: flex;
    align-items: center;
    gap: 20px;
    background: rgba(212, 175, 55, 0.05);
    border: 1px solid rgba(212, 175, 55, 0.3);
    border-radius: 12px;
    padding: 20px;
    cursor: pointer;
    transition: all 0.3s ease;
    position: relative;
}

.creador-card:hover {
    background: rgba(212, 175, 55, 0.1);
    border-color: #D4AF37;
    transform: translateX(5px);
}

.creador-badge {
    position: absolute;
    top: -12px;
    left: 20px;
    background: #D4AF37;
    color: #0a0a0a;
    padding: 4px 12px;
    border-radius: 12px;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.creador-avatar {
    width: 60px;
    height: 60px;
    border-radius: 50%;
    border: 2px solid #D4AF37;
    object-fit: cover;
    box-shadow: 0 0 15px rgba(212, 175, 55, 0.3);
}

.creador-nombre {
    font-size: 1.25rem;
    font-weight: 600;
    color: #FFFFFF;
    margin: 0;
}

.modal-overlay {
    position: fixed;
    inset: 0;
    background: rgba(0, 0, 0, 0.9);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 1000;
    backdrop-filter: blur(8px);
    padding: 20px;
}

.modal-info {
    background: #1a1a1a;
    border: 2px solid #D4AF37;
    border-radius: 20px;
    padding: 40px;
    max-width: 700px;
    width: 100%;
    max-height: 90vh;
    overflow-y: auto;
    box-shadow: 0 0 50px rgba(212, 175, 55, 0.4);
}

.modal-titulo {
    color: #D4AF37;
    font-size: 2rem;
    text-align: center;
    margin-bottom: 30px;
    font-weight: 700;
    letter-spacing: 1px;
}

.info-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 15px;
    margin-bottom: 25px;
}

.info-item {
    background: rgba(212, 175, 55, 0.05);
    padding: 15px;
    border-radius: 10px;
    border: 1px solid rgba(212, 175, 55, 0.2);
}

.info-item.info-full {
    grid-column: 1 / -1;
}

.info-label {
    color: #D4AF37;
    font-weight: 600;
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 1px;
    display: block;
    margin-bottom: 8px;
}

.info-value {
    color: #FFFFFF;
    font-size: 1rem;
    line-height: 1.5;
}

.link-mapa {
    color: #4da6ff;
    text-decoration: none;
    transition: all 0.3s ease;
}

.link-mapa:hover {
    color: #80c1ff;
    text-decoration: underline;
}

.cancha-imagen {
    width: 100%;
    max-height: 300px;
    object-fit: cover;
    border-radius: 12px;
    border: 2px solid #D4AF37;
    margin: 20px 0;
    cursor: pointer;
    transition: all 0.3s ease;
}

.cancha-imagen:hover {
    transform: scale(1.02);
    box-shadow: 0 0 30px rgba(212, 175, 55, 0.4);
}

.btn-cerrar {
    background: #666666;
    color: #FFFFFF;
    padding: 12px 24px;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    cursor: pointer;
    width: 100%;
    transition: all 0.3s ease;
}

.btn-cerrar:hover {
    background: #999999;
}

.seccion-enfrentamiento {
    background: #1a1a1a;
    border: 2px solid #D4AF37;
    border-radius: 16px;
    padding: 30px;
    box-shadow: 0 8px 32px rgba(212, 175, 55, 0.1);
}

.seccion-titulo {
    color: #D4AF37;
    font-size: 2rem;
    font-weight: 700;
    text-align: center;
    margin-bottom: 30px;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.equipos-vs {
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    gap: 40px;
    align-items: center;
    margin-bottom: 30px;
    padding: 30px;
    background: linear-gradient(135deg, rgba(10, 10, 10, 0.5), rgba(26, 26, 26, 0.5));
    border-radius: 12px;
    border: 1px solid rgba(212, 175, 55, 0.1);
}

.equipo-card {
    background: #0a0a0a;
    border: 2px solid #D4AF37;
    border-radius: 16px;
    padding: 25px;
    text-align: center;
    position: relative;
    transition: all 0.3s ease;
}

.equipo-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 40px rgba(212, 175, 55, 0.3);
}

.equipo-propio {
    border-color: #00ff88;
    box-shadow: 0 0 25px rgba(0, 255, 136, 0.3);
}

.equipo-propio:hover {
    box-shadow: 0 15px 40px rgba(0, 255, 136, 0.5);
}

.equipo-badge {
    position: absolute;
    top: -12px;
    left: 50%;
    transform: translateX(-50%);
    background: #D4AF37;
    color: #0a0a0a;
    padding: 5px 15px;
    border-radius: 12px;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.equipo-propio .equipo-badge {
    background: #00ff88;
}

.equipo-logo {
    width: 140px;
    height: 140px;
    border-radius: 50%;
    border: 4px solid #D4AF37;
    object-fit: cover;
    margin: 20px auto;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 0 25px rgba(212, 175, 55, 0.4);
}

.equipo-logo:hover {
    transform: scale(1.1) rotate(5deg);
    box-shadow: 0 0 35px rgba(212, 175, 55, 0.6);
}

.equipo-propio .equipo-logo {
    border-color: #00ff88;
    box-shadow: 0 0 25px rgba(0, 255, 136, 0.4);
}

.equipo-propio .equipo-logo:hover {
    box-shadow: 0 0 35px rgba(0, 255, 136, 0.6);
}

.equipo-logo-pending {
    opacity: 0.4;
    filter: grayscale(100%);
}

.equipo-nombre {
    font-size: 1.5rem;
    font-weight: 700;
    color: #FFFFFF;
    margin: 15px 0 0;
    letter-spacing: 1px;
}

.equipo-nombre-pending {
    font-size: 1.25rem;
    font-weight: 600;
    color: #999999;
    margin: 15px 0 5px;
}

.equipo-subtexto {
    font-size: 0.9rem;
    color: #666666;
    margin: 5px 0 0;
}

.equipo-pendiente {
    border-color: #666666;
    border-style: dashed;
}

.vs-divider {
    display: flex;
    align-items: center;
    justify-content: center;
}

.vs-texto {
    font-size: 3rem;
    font-weight: 900;
    color: #D4AF37;
    text-shadow: 0 0 20px rgba(212, 175, 55, 0.6);
    letter-spacing: 8px;
    animation: pulseVs 2s infinite;
}

@keyframes pulseVs {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.1); }
}

.acciones-partido {
    display: flex;
    justify-content: center;
    gap: 20px;
    flex-wrap: wrap;
}

.acciones-sin-rival {
    display: flex;
    gap: 15px;
    justify-content: center;
    flex-wrap: wrap;
}

.btn-iniciar {
    background: linear-gradient(135deg, #D4AF37, #F4D03F);
    color: #0a0a0a;
    padding: 16px 40px;
    border: none;
    border-radius: 12px;
    font-weight: 700;
    font-size: 1.25rem;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 8px 25px rgba(212, 175, 55, 0.4);
}

.btn-iniciar:hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 35px rgba(212, 175, 55, 0.6);
}

.btn-cancelar-partido {
    background: transparent;
    color: #dc3545;
    border: 2px solid #dc3545;
    padding: 14px 32px;
    border-radius: 12px;
    font-weight: 600;
    font-size: 1rem;
    cursor: pointer;
    transition: all 0.3s ease;
}

.btn-cancelar-partido:hover {
    background: #dc3545;
    color: #FFFFFF;
    transform: translateY(-3px);
}

.btn-buzon {
    background: #D4AF37;
    color: #0a0a0a;
    padding: 14px 32px;
    border: none;
    border-radius: 12px;
    font-weight: 600;
    font-size: 1rem;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(212, 175, 55, 0.3);
}

.btn-buzon:hover {
    transform: translateY(-3px);
    box-shadow: 0 6px 20px rgba(212, 175, 55, 0.5);
}

.btn-eliminar-partido {
    background: transparent;
    color: #dc3545;
    border: 2px solid #dc3545;
    padding: 14px 32px;
    border-radius: 12px;
    font-weight: 600;
    font-size: 1rem;
    cursor: pointer;
    transition: all 0.3s ease;
}

.btn-eliminar-partido:hover {
    background: #dc3545;
    color: #FFFFFF;
    transform: translateY(-3px);
}

.modal-confirmacion {
    background: #1a1a1a;
    border: 2px solid #D4AF37;
    border-radius: 20px;
    padding: 40px;
    max-width: 500px;
    text-align: center;
}

.modal-icono {
    font-size: 4rem;
    margin-bottom: 20px;
}

.modal-texto {
    color: #FFFFFF;
    font-size: 1.1rem;
    line-height: 1.6;
    margin: 20px 0;
}

.modal-acciones {
    display: flex;
    gap: 15px;
    justify-content: center;
    margin-top: 30px;
}

.btn-confirmar,
.btn-rechazar {
    padding: 12px 30px;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    font-size: 1rem;
    cursor: pointer;
    transition: all 0.3s ease;
}

.btn-confirmar {
    background: #D4AF37;
    color: #0a0a0a;
}

.btn-confirmar:hover {
    background: #F4D03F;
    transform: translateY(-2px);
}

.btn-rechazar {
    background: #666666;
    color: #FFFFFF;
}

.btn-rechazar:hover {
    background: #999999;
    transform: translateY(-2px);
}

.seccion-buzon {
    background: #1a1a1a;
    border: 2px solid #D4AF37;
    border-radius: 16px;
    padding: 30px;
    box-shadow: 0 8px 32px rgba(212, 175, 55, 0.1);
}

.buzon-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 15px;
    flex-wrap: wrap;
    gap: 15px;
}

.buzon-titulo {
    color: #D4AF37;
    font-size: 1.75rem;
    font-weight: 700;
    margin: 0;
}

.buzon-contador {
    background: #D4AF37;
    color: #0a0a0a;
    padding: 6px 16px;
    border-radius: 20px;
    font-weight: 600;
    font-size: 0.9rem;
}

.buzon-frase {
    color: #999999;
    font-style: italic;
    text-align: center;
    margin-bottom: 25px;
    font-size: 1rem;
}

.buzon-lista {
    display: flex;
    flex-direction: column;
    gap: 15px;
}

.solicitud-card {
    background: rgba(212, 175, 55, 0.05);
    border-left: 4px solid #D4AF37;
    border-radius: 12px;
    padding: 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    transition: all 0.3s ease;
}

.solicitud-card:hover {
    background: rgba(212, 175, 55, 0.1);
    transform: translateX(5px);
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
    border: 2px solid #D4AF37;
    object-fit: cover;
    box-shadow: 0 0 15px rgba(212, 175, 55, 0.3);
}

.solicitud-detalles {
    display: flex;
    flex-direction: column;
    gap: 10px;
}

.solicitud-nombre {
    font-size: 1.25rem;
    font-weight: 600;
    color: #FFFFFF;
    margin: 0;
}

.btn-ver-detalles {
    background: transparent;
    color: #D4AF37;
    border: 1px solid #D4AF37;
    padding: 6px 16px;
    border-radius: 6px;
    font-weight: 600;
    font-size: 0.85rem;
    cursor: pointer;
    transition: all 0.3s ease;
    align-self: flex-start;
}

.btn-ver-detalles:hover {
    background: #D4AF37;
    color: #0a0a0a;
}

.solicitud-acciones {
    display: flex;
    gap: 10px;
}

.btn-aceptar,
.btn-rechazar {
    padding: 10px 20px;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    font-size: 0.9rem;
    cursor: pointer;
    transition: all 0.3s ease;
}

.btn-aceptar {
    background: #D4AF37;
    color: #0a0a0a;
}

.btn-aceptar:hover {
    background: #F4D03F;
    transform: translateY(-2px);
}

.buzon-vacio {
    text-align: center;
    padding: 40px;
    color: #999999;
    font-size: 1.1rem;
}

.imagen-ampliada {
    max-width: 85%;
    max-height: 85vh;
    border: 4px solid #D4AF37;
    border-radius: 16px;
    box-shadow: 0 0 50px rgba(212, 175, 55, 0.6);
    object-fit: contain;
}

.swal-popup {
    border: 2px solid #D4AF37 !important;
    border-radius: 16px !important;
}

.swal-btn-confirmar,
.swal-btn-rechazar,
.swal-btn-eliminar {
    background: #D4AF37 !important;
    color: #0a0a0a !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 12px 28px !important;
    font-weight: 600 !important;
    margin: 0 8px !important;
    transition: all 0.3s ease !important;
}

.swal-btn-confirmar:hover,
.swal-btn-rechazar:hover,
.swal-btn-eliminar:hover {
    background: #F4D03F !important;
    transform: translateY(-2px) !important;
}

.swal-btn-cancelar {
    background: transparent !important;
    color: #999999 !important;
    border: 2px solid #666666 !important;
    border-radius: 8px !important;
    padding: 12px 28px !important;
    font-weight: 600 !important;
    margin: 0 8px !important;
    transition: all 0.3s ease !important;
}

.swal-btn-cancelar:hover {
    background: #666666 !important;
    color: #FFFFFF !important;
}

@media (max-width: 1024px) {
    .equipos-vs {
        grid-template-columns: 1fr auto 1fr;
        gap: 20px;
        padding: 20px;
    }
    
    .vs-texto {
        font-size: 2.5rem;
        letter-spacing: 5px;
    }
}

@media (max-width: 768px) {
    .seccion-partido, .seccion-enfrentamiento, .seccion-buzon {
        padding: 20px 15px;
    }

    .partido-header {
        flex-direction: column;
        text-align: center;
        gap: 20px;
    }
    
    .partido-nombre {
        font-size: 1.8rem;
    }
    
    .btn-info {
        padding: 10px 20px;
        font-size: 0.9rem;
        align-self: center;
    }

    .info-grid {
        grid-template-columns: 1fr;
    }
    
    .modal-info {
        padding: 25px;
    }

    .creador-card {
        padding: 15px;
    }
    .creador-avatar {
        width: 50px;
        height: 50px;
    }
    .creador-nombre {
        font-size: 1.1rem;
    }
    
    .buzon-titulo {
        font-size: 1.5rem;
    }
    
    .solicitud-card {
        flex-direction: column;
        align-items: flex-start;
    }
    
    .solicitud-info {
        width: 100%;
        margin-bottom: 10px;
    }

    .solicitud-acciones {
        width: 100%;
        gap: 15px;
    }
    
    .btn-aceptar,
    .btn-rechazar {
        flex: 1;
        font-size: 0.85rem;
    }
    .btn-ver-detalles {
        font-size: 0.8rem;
    }
}

@media (max-width: 600px) {
    .container-principal {
        padding: 10px;
    }

    .logo-partido {
        width: 70px;
        height: 70px;
        border-width: 2px;
    }

    .partido-nombre {
        font-size: 1.5rem;
    }

    .btn-info {
        padding: 8px 15px;
        font-size: 0.8rem;
        gap: 5px;
    }
    .icon-info {
        font-size: 0.9rem;
    }

    .equipos-vs {
        grid-template-columns: 1fr auto 1fr;
        gap: 10px;
        padding: 15px 10px;
    }

    .equipo-card {
        padding: 10px;
    }

    .equipo-logo {
        width: 80px;
        height: 80px;
        border-width: 2px;
        margin: 10px auto;
    }

    .equipo-nombre {
        font-size: 1rem;
    }

    .vs-texto {
        font-size: 2rem;
        letter-spacing: 2px;
        transform: none;
    }
    
    .equipo-subtexto {
        font-size: 0.8rem;
    }

    .acciones-sin-rival {
        flex-direction: row;
        gap: 10px;
        width: 100%;
    }

    .btn-buzon,
    .btn-eliminar-partido {
        flex: 1;
        padding: 10px 15px;
        font-size: 0.85rem;
    }

    .acciones-partido {
        flex-direction: column;
        gap: 10px;
    }
    
    .btn-iniciar,
    .btn-cancelar-partido {
        padding: 12px 20px;
        font-size: 0.95rem;
    }
    
    .btn-iniciar {
        font-size: 1.1rem;
    }

    .modal-confirmacion {
        padding: 25px;
        width: 95%;
    }
    .modal-texto {
        font-size: 1rem;
    }
    .buzon-header {
        flex-direction: column;
        align-items: center;
        text-align: center;
    }
    .buzon-titulo {
        font-size: 1.5rem;
    }

    .solicitud-card {
        padding: 15px;
    }
    .solicitud-nombre {
        font-size: 1.1rem;
    }
}
</style>