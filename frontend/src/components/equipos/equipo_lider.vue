<template>
  <div class="padre">
    <div v-if="isLoading" class="loading-overlay">
      <div class="spinner"></div>
      <p class="loading-text">Cargando...</p>
    </div>
    <div v-if="mostrarImagen" class="modal-overlay" @click.self="mostrarImagen = false">
      <img :src="team.logo" alt="Logo ampliado" class="logo-modal" />
    </div>

    <div v-if="showDeleteModal" class="delete-modal-overlay" @click.self="showDeleteModal = false">
      <div class="delete-modal expulsion-modal">
        <button class="modal-close-btn" @click="showDeleteModal = false">✕</button>
        <div class="delete-modal-content">
          <div class="tarjeta-roja">
            <span class="tarjeta-text">EXPULSIÓN</span>
          </div>
          <img :src="getImagenUrl(memberToDelete.profilePicture)" alt="Foto de perfil" class="delete-modal-image expulsion-image" />
          <h2 class="expulsion-player-name">{{ memberToDelete.name }}</h2>
          <p class="expulsion-confirmation-text">SERÁ EXPULSADO DEL EQUIPO</p>
          <p class="expulsion-warning">Esta acción no se puede deshacer</p>
          <div class="delete-modal-actions expulsion-actions">
            <button class="btn-cancel btn-cancel-expulsion" @click="showDeleteModal = false">Cancelar</button>
            <button class="btn-confirm-delete btn-confirm-expulsion" @click="confirmExpelAction">Expulsar del Equipo</button>
          </div>
        </div>
      </div>
    </div>

    <div class="team-leader">
      <header class="header">
        <div class="header-top">
          <div class="logo-container" @click="mostrarImagen = true">
            <img :src="team.logo" alt="Logo del equipo" class="logo" v-if="team.logo" />
          </div>

          <div class="epic-banner">
            <h1 class="epic-name">{{ team.name }}</h1>
            <p class="description">{{ team.description }}</p>
            <strong>{{ usuarioStore.usuario.nombreUsuario }}</strong>, eres 
              <span :class="usuarioStore.usuario.esLider ? 'role-leader' : 'role-member'">
                {{ usuarioStore.usuario.esLider ? 'Capitán' : 'Jugador' }}
              </span> 
            
          </div>
        </div>

        <div class="header-controls">
          <div class="miembros-info">
            <span class="miembros-label">Jugadores</span>
            <span class="miembros-count">{{ team.numeropeople }}</span>
          </div>

          <div class="header-icons">
            <button v-if="usuarioStore.usuario.esLider" class="btn-buzon" @click="openBuzon" :class="{ 'has-requests': team.requests.length > 0 }">
              <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path>
              </svg>
              <span class="btn-label">Buzón</span>
              <span v-if="team.requests.length > 0" class="badge-buzon">{{ team.requests.length }}</span>
            </button>

            <router-link :to="{ name: 'galeria' }" class="btn-galeria" title="Ver galería">
              <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                <circle cx="8.5" cy="8.5" r="1.5"></circle>
                <polyline points="21 15 16 10 5 21"></polyline>
              </svg>
            </router-link>

            <div class="btn-notifications">
              <notificaciones_equipo></notificaciones_equipo>
            </div>
          </div>
        </div>
      </header>

      <div class="nivel-container">
        <h2 class="nivel-titulo">Nivel {{ nivel }}</h2>
        <div class="barra-progreso">
          <div class="progreso" :style="{ width: progreso + '%' }"></div>
        </div>
        <p class="nivel-detalle">
          {{ team.puntos }} / {{ siguienteNivel || '∞' }} puntos
        </p>
      </div>

      <section class="members-section">
        <h2 class="section-title">Plantilla</h2>

        <div class="leader-section">
          <h3 class="subsection-title">⚽ Capitán</h3>
          <ul class="members-list-leader">
            <li class="member-item-leader" v-if="team.leader && team.leader.name" @click="verUsuario(team.leader.document)">
              <img :src="getImagenUrl(team.leader.profilePicture)" alt="Foto de perfil" class="profile-picture" />
              <div class="member-details">
                <span class="member-name">
                  {{ team.leader.name }}
                  <span v-if="team.leader.document === usuarioStore.usuario.documento" class="badge-tu">(Tú)</span>
                </span>
                <span class="member-role">Capitán del Equipo</span>
              </div>
            </li>
          </ul>
        </div>

        <div class="members-list-section">
          <h3 class="subsection-title">⚽ Jugadores</h3>
          <ul class="members-list">
            <li v-for="(member, index) in jugadoresVisibles" :key="index" class="member-item" @click="handleMemberClick(member, $event)">
              <img :src="getImagenUrl(member.profilePicture)" alt="Foto de perfil" class="profile-picture" />
              <div class="member-details">
                <span class="member-name">
                  {{ member.name }}
                  <span v-if="member.documento === usuarioStore.usuario.documento" class="badge-tu">(Tú)</span>
                </span>
                <span class="member-role">Jugador</span>
              </div>
              <button v-if="usuarioStore.usuario.esLider" class="btn-expulsar" @click.stop="showDeleteModalForMember(member)" title="Expulsar jugador">
                ✕
              </button>
            </li>
          </ul>

          <div v-if="miembrosOrdenados.length > 3" class="ver-mas-section">
            <button v-if="!mostrarTodos" class="btn-ver-mas" @click="mostrarTodos = true">
              Ver más ({{ miembrosOrdenados.length - 3 }} más)
            </button>
            <button v-else class="btn-ver-menos" @click="mostrarTodos = false">
              Ver menos
            </button>
          </div>
        </div>
      </section>

      <section class="submenu-section">
        <button v-if="usuarioStore.usuario.equipo_tiene" class="btn-principal btn-config" @click="goToConfiguracionEquipo">
          <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="1"></circle>
            <path d="M12 1v6m0 6v6M4.22 4.22l4.24 4.24m0 5.08l4.24 4.24M1 12h6m6 0h6M4.22 19.78l4.24-4.24m5.08 0l4.24-4.24"></path>
          </svg>
          Configuración
        </button>

        <button class="btn-principal btn-torneos" @click="openlistado">
          <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <polygon points="12 2 15.09 10.26 24 12.52 17.77 18.91 19.16 28 12 23.77 4.84 28 6.23 18.91 0 12.52 8.91 10.26 12 2"></polygon>
          </svg>
          Ver Eventos
        </button>

        <button class="btn-principal btn-convocatorias" @click="goToConvocatorias">
          <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path>
            <polyline points="22,6 12,13 2,6"></polyline>
          </svg>
          Convocatorias
        </button>
      </section>

      <div v-if="showBuzon" class="modal buzón-modal">
        <div class="modal-content buzón-content">
          <div class="modal-header">
            <h3>Buzón de Solicitudes</h3>
            <button class="btn-modal-close" @click="closeBuzon">✕</button>
          </div>
          
          <p v-if="team.requests.length === 0" class="sin-solicitudes">
            <svg class="icon-empty" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-2h2v2zm0-4h-2V7h2v6z"></path>
            </svg>
            Equipo sin solicitudes pendientes
          </p>

          <ul v-else class="request-list">
            <li v-for="(solicitud, index) in team.requests" :key="index" class="request-item" @click="verUsuario(solicitud.documento)">
              <div class="request-user">
                <img :src="getImagenUrl(solicitud.picture)" alt="Foto de perfil" class="profile-pic" />
                <span class="user-name">{{ solicitud.name.split(' ')[0] }}</span>
              </div>
              <div class="request-actions">
                <button @click.stop="confirmAccept(solicitud)" class="btn-accept">Aceptar</button>
                <button @click.stop="confirmReject(solicitud)" class="btn-reject">Rechazar</button>
              </div>
            </li>
          </ul>

          <button class="btn-modal-close-bottom" @click="closeBuzon">Cerrar</button>
        </div>
      </div>

      <div v-if="mostrarOpciones" class="opciones-modal">
        <div class="opciones-content">
          <button class="cerrar" @click="cerrar">✕</button>
          <h3>Selecciona una opción</h3>
          <button class="opcion-btn btn-torneos-modal" @click="verTorneos">
            <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <polygon points="12 2 15.09 10.26 24 12.52 17.77 18.91 19.16 28 12 23.77 4.84 28 6.23 18.91 0 12.52 8.91 10.26 12 2"></polygon>
            </svg>
            Torneos
          </button>
          <button class="opcion-btn btn-partidos-modal" @click="verPartidos">
            <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
              <line x1="9" y1="9" x2="15" y2="9"></line>
              <line x1="9" y1="15" x2="15" y2="15"></line>
            </svg>
            Partidos
          </button>
          <button class="opcion-btn btn-finalizados-modal" @click="verFinalizados">
            <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <polyline points="22 12 18 12 15 20 9 4 6 12 2 12"></polyline>
            </svg>
            Finalizados
          </button>
        </div>
      </div>

      <chat_equipo :team-id="team.id" />
    </div>
  </div>
</template>

<script>
import notificaciones_equipo from './notificaciones_equipo.vue';
import { useUsuarios } from '@/stores/usuario';
import axios from 'axios';
import Swal from 'sweetalert2';
import { io } from "socket.io-client";
import Chat_equipo from './chat_equipo.vue';

export default {
  components: {
    notificaciones_equipo,
    Chat_equipo
  },
  data() {
    return {
      solicitudes: [],
      mostrarOpciones: false,
      mostrarTodos: false,
      pollingInterval: null,
      team: {
        id: 0,
        logo: "",
        name: "",
        description: "",
        numero_integrantes: 0,
        integrantes_actuales: 0,
        members: [],
        leader: {},
        requests: [],
        tournaments: [],
        puntos: 300,
        nivel: 1,
        numeropeople: 0,
      },
      showBuzon: false,
      mostrarImagen: false,
      showDeleteModal: false,
      memberToDelete: {},
      socket: null,
      usuarioStore: useUsuarios(),
      isLoading: false, 
    };
  },

  computed: {
    nivel() {
      if (!this.team.puntos || this.team.puntos < 500) return 1;
      if (this.team.puntos < 2000) return 2;
      if (this.team.puntos < 5000) return 3;
      return 4;
    },
    siguienteNivel() {
      if (this.nivel === 1) return 500;
      if (this.nivel === 2) return 2000;
      if (this.nivel === 3) return 5000;
      return null;
    },
    progreso() {
      if (!this.siguienteNivel) return 100;
      const niveles = [0, 500, 2000, 5000];
      const inicio = niveles[this.nivel - 1];
      const fin = this.siguienteNivel;
      const porcentaje = ((this.team.puntos - inicio) / (fin - inicio)) * 100;
      return Math.min(100, Math.max(0, porcentaje.toFixed(2)));
    },
    miembrosOrdenados() {
      const miembros = [...this.team.members]; 
      const miDocumento = this.usuarioStore.usuario.documento;
      const esLider = this.usuarioStore.usuario.esLider;

      if (esLider) {
        return miembros;
      }
      
      const indiceUsuario = miembros.findIndex(m => m.documento === miDocumento);

      if (indiceUsuario !== -1) {
        const usuarioActual = miembros.splice(indiceUsuario, 1)[0];
        miembros.unshift(usuarioActual);
      }
      
      return miembros;
    },
    jugadoresVisibles() {
      if (this.mostrarTodos) {
        return this.miembrosOrdenados;
      }
      return this.miembrosOrdenados.slice(0, 3);
    }
  },

  async mounted() {
    await this.obtenerLiderEquipo();
    await this.obtenerDatosEquipo();
    await this.obtenerCantidadIntegrantes();
    await this.requests();
    this.conectarSocketExpulsion();
    this.pollingInterval = setInterval(this.fetchSolicitudesPendientes, 3000);
  },

  unmounted() {
    clearInterval(this.pollingInterval);
    if (this.socket) {
      this.socket.disconnect();
    }
  },

  methods: {
    goToConfiguracionEquipo() {
      this.$router.push({ name: 'configuracion_equipo' });
    },

    goToConvocatorias() {
      this.$router.push('/videos');
    },
    
    async fetchSolicitudesPendientes() {
      const movistore = useUsuarios();
      const idEquipo = movistore.usuario.equipo_tiene;
      if (!idEquipo) return; 
      try {
        const response = await axios.get(`http://localhost:8000/equipos/${idEquipo}/solicitudes_pendientes`);
        this.team.requests = response.data.solicitudes.map(solicitud => ({
          id_solicitud: solicitud.id_solicitud,
          documento: solicitud.documento_usuario,
          name: solicitud.nombre_usuario,
          picture: solicitud.logo_usuario || 'default.png',
          fecha: solicitud.fecha_solicitud,
        }));
      } catch (error) {
        console.error("Error al obtener las solicitudes pendientes:", error.response?.data || error.message);
      }
    },

    openlistado() {
      this.mostrarOpciones = !this.mostrarOpciones;
    },

    verPartidos() {
      this.$router.push('/partidos_guardado');
    },

    verTorneos() {
      this.$router.push('/torneo_guardado');
    },

    verFinalizados() {
      this.$router.push('/eventos_guardado');
    },

    cerrar() {
      this.mostrarOpciones = false;
    },

    conectarSocketExpulsion() {
      this.socket = io("http://localhost:8000", {
        path: "/socket.io/",
        transports: ["websocket", "polling"],
      });

      this.socket.on("connect", () => {
        console.log("🔗 Conectado al WebSocket con ID:", this.socket.id);
      });

      this.socket.on("connect_error", (err) => {
        console.error("❌ Error de conexión:", err.message);
      });
    }, 

    getImagenUrl(path) {
      return path ? `http://127.0.0.1:8000/${path}` : '';
    },

    async obtenerLiderEquipo() {
      try {
        const movistore = useUsuarios();
        if (!movistore.usuario.equipo_tiene) return;
        const response = await axios.get(`http://127.0.0.1:8000/equipos/${movistore.usuario.equipo_tiene}/lider`);
        this.team.leader = {
          name: response.data.lider.nombre,
          document: response.data.lider.documento,
          email: response.data.lider.correo,
          phone: response.data.lider.telefono,
          profilePicture: response.data.lider.imagen,
          fecha_nacimiento: response.data.lider.fecha_nacimiento,
          role: "Líder",
        };
      } catch (error) {
        console.error("Error al obtener datos del líder del equipo:", error);
      }
    },

    async obtenerCantidadIntegrantes() {
      try {
        const movistore = useUsuarios();
        if (!movistore.usuario.equipo_tiene) return;
        const response = await axios.get(`http://127.0.0.1:8000/equipos/${movistore.usuario.equipo_tiene}/integrantes`);
        this.team.integrantes_actuales = response.data;
      } catch (error) {
        console.error("Error al obtener cantidad de integrantes:", error);
        this.team.integrantes_actuales = 0;
      }
    },

    async obtenerDatosEquipo() {
      try {
        const movistore = useUsuarios();
        if (!movistore.usuario.equipo_tiene) return;
        const response = await axios.get(`http://127.0.0.1:8000/equipos/${movistore.usuario.equipo_tiene}/detalle/`);
        const liderDocumento = response.data.equipo.lider_documento;
        this.team = {
          ...this.team,
          id: movistore.usuario.equipo_tiene,
          logo: `http://127.0.0.1:8000/${response.data.equipo.logo}`,
          name: response.data.equipo.nombre,
          description: response.data.equipo.descripcion,
          numero_integrantes: response.data.equipo.numero_integrantes,
          integrantes_actuales: 0,
          numeropeople: response.data.equipo.numeropeople,
          puntos: response.data.equipo.puntos,
          nivel: response.data.equipo.nivel,
          members: response.data.miembros
            .filter(m => m.documento !== liderDocumento)
            .map(m => ({
              documento: m.documento,
              name: m.nombre,
              role: "Miembro",
              profilePicture: m.imagen,
              fecha_nacimiento: m.fecha_nacimiento,
            })),
          tournaments: ["Torneo A", "Torneo B"], 
        };
      } catch (error) {
        console.error("Error al obtener datos del equipo:", error);
      }
    },

    handleMemberClick(member, event) {
      if (event.target.closest('.btn-expulsar')) {
        return;
      }
      this.verUsuario(member.documento);
    },

    showDeleteModalForMember(member) {
      if (member.documento === this.usuarioStore.usuario.documento) {
        Swal.fire({
          icon: 'warning',
          title: 'Atención',
          text: 'Para abandonar el equipo, usa la opción en Configuración.',
          background: '#1c1c1c',
          color: '#fff',
          confirmButtonColor: '#ffd700'
        });
        return;
      }
      this.memberToDelete = member;
      this.showDeleteModal = true;
    },

    async confirmExpelAction() {
      const movistore = useUsuarios();
      if (!movistore.usuario.equipo_tiene) {
        Swal.fire({
          icon: 'error',
          title: 'Error',
          text: 'No tienes un equipo asignado',
          background: '#1c1c1c',
          color: '#fff',
          confirmButtonColor: '#ffd700'
        });
        return;
      }
      if (!this.memberToDelete.documento) {
        Swal.fire({
          icon: 'error',
          title: 'Error',
          text: 'El documento del miembro es inválido',
          background: '#1c1c1c',
          color: '#fff',
          confirmButtonColor: '#ffd700'
        });
        return;
      }
      
      // 🆕 Iniciamos la carga
      this.isLoading = true;
      this.showDeleteModal = false; // Cerramos el modal de confirmación
      
      try {
        const id_team = movistore.usuario.equipo_tiene;
        const documento = this.memberToDelete.documento;
        const nombre = this.memberToDelete.name;
        
        const response = await axios.post(`http://127.0.0.1:8000/equipos/${id_team}/expulsar/${documento}`);
        const data = response.data; 
        
        // Actualizamos la lista de miembros y el conteo del equipo en la UI del líder
        this.team.members = this.team.members.filter(m => m.documento !== documento);
        this.team.numeropeople = data.nuevo_numero_miembros; 
        
        Swal.fire({
          icon: 'success',
          title: '¡Éxito!',
          text: `${nombre} ha sido expulsado del equipo`,
          background: '#1c1c1c',
          color: '#fff',
          confirmButtonColor: '#ffd700'
        });
      } catch (error) {
        Swal.fire({
          icon: 'error',
          title: 'Error',
          text: error.response?.data?.detail || 'Hubo un error al expulsar al miembro',
          background: '#1c1c1c',
          color: '#fff',
          confirmButtonColor: '#ffd700'
        });
      } finally {
        // 🆕 Ocultamos la carga
        this.isLoading = false;
      }
    },

    confirmAccept(solicitud) {
      Swal.fire({
        title: '¿Aceptar solicitud?',
        text: `¿Deseas aceptar a ${solicitud.name}?`,
        icon: 'question',
        background: '#1c1c1c',
        color: '#fff',
        showCancelButton: true,
        confirmButtonColor: '#ffd700',
        cancelButtonColor: '#666',
        confirmButtonText: 'Sí, aceptar',
        cancelButtonText: 'Cancelar',
        iconColor: '#ffd700'
      }).then((result) => {
        if (result.isConfirmed) {
          this.acceptRequest(solicitud);
        }
      });
    },

    confirmReject(solicitud) {
      Swal.fire({
        title: '¿Rechazar solicitud?',
        text: `¿Deseas rechazar a ${solicitud.name}?`,
        icon: 'warning',
        background: '#1c1c1c',
        color: '#fff',
        showCancelButton: true,
        confirmButtonColor: '#ff6b6b',
        cancelButtonColor: '#666',
        confirmButtonText: 'Sí, rechazar',
        cancelButtonText: 'Cancelar',
        iconColor: '#ff6b6b'
      }).then((result) => {
        if (result.isConfirmed) {
          this.rejectRequest(solicitud);
        }
      });
    },

    async acceptRequest(solicitud) {
      // 🆕 Iniciamos la carga
      this.isLoading = true;
      try {
        const response = await fetch(`http://localhost:8000/solicitudes_ingreso/${solicitud.id_solicitud}/aceptar`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({})
        });
        if (!response.ok) {
          const errorData = await response.json();
          console.error("Error en la solicitud:", errorData.detail);
          Swal.fire({
            icon: 'error',
            title: 'Error',
            text: errorData.detail || 'No se pudo aceptar la solicitud',
            background: '#1c1c1c',
            color: '#fff',
            confirmButtonColor: '#ffd700'
          });
          return;
        }
        const data = await response.json();
        console.log("Respuesta del servidor:", data);
        Swal.fire({
          icon: 'success',
          title: '¡Éxito!',
          text: 'Solicitud aceptada con éxito',
          background: '#1c1c1c',
          color: '#fff',
          confirmButtonColor: '#ffd700'
        });
        
        // Mantienes las llamadas de recarga
        await this.obtenerDatosEquipo();
        await this.obtenerLiderEquipo();
        await this.obtenerCantidadIntegrantes();
        await this.fetchSolicitudesPendientes();
        
        this.team.requests = this.team.requests.filter(req => req.id_solicitud !== solicitud.id_solicitud);
      } catch (error) {
        console.error("Error en fetch:", error);
        Swal.fire({
          icon: 'error',
          title: 'Error',
          text: 'Ocurrió un error al aceptar la solicitud',
          background: '#1c1c1c',
          color: '#fff',
          confirmButtonColor: '#ffd700'
        });
      } finally {
        // 🆕 Ocultamos la carga
        this.isLoading = false;
      }
    },

    async rejectRequest(solicitud) {
      console.log("Solicitud recibida para rechazar:", solicitud);
      // 🆕 Iniciamos la carga
      this.isLoading = true;
      try {
        const response = await fetch(`http://localhost:8000/rechazar_solicitud/${solicitud.id_solicitud}`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({})
        });
        if (!response.ok) {
          const errorData = await response.json();
          Swal.fire({
            icon: 'error',
            title: 'Error',
            text: errorData.detail || 'Error desconocido al rechazar la solicitud',
            background: '#1c1c1c',
            color: '#fff',
            confirmButtonColor: '#ffd700'
          });
          return;
        }
        Swal.fire({
          icon: 'success',
          title: '¡Éxito!',
          text: 'Solicitud rechazada con éxito',
          background: '#1c1c1c',
          color: '#fff',
          confirmButtonColor: '#ffd700'
        });
        await this.fetchSolicitudesPendientes();
        this.team.requests = this.team.requests.filter(req => req.id_solicitud !== solicitud.id_solicitud);
      } catch (error) {
        console.error("Error al rechazar la solicitud:", error);
        Swal.fire({
          icon: 'error',
          title: 'Error',
          text: 'Ocurrió un error al rechazar la solicitud',
          background: '#1c1c1c',
          color: '#fff',
          confirmButtonColor: '#ffd700'
        });
      } finally {
        // 🆕 Ocultamos la carga
        this.isLoading = false;
      }
    },

    openBuzon() {
      this.showBuzon = true;
    },

    closeBuzon() {
      this.showBuzon = false;
    },

    async requests() {
      const usuarioStore = useUsuarios();
      const idEquipo = usuarioStore.usuario.equipo_tiene;
      if (!idEquipo) return;
      try {
        const res = await axios.get(`http://127.0.0.1:8000/equipos/${idEquipo}/solicitudes_pendientes`, {
          headers: { Accept: 'application/json' },
        });
        this.team.requests = res.data.solicitudes.map(solicitud => ({
          id_solicitud: solicitud.id_solicitud,
          documento: solicitud.documento_usuario,
          name: solicitud.nombre_usuario,
          picture: solicitud.logo_usuario || 'default.png',
          fecha: solicitud.fecha_solicitud,
        }));
      } catch (error) {
        console.error("Error al obtener solicitudes:", error);
      }
    },

    verUsuario(documento) {
      this.$router.push({ name: 'perfiles', params: { documento } });
    },
  },
};
</script>

<style scoped>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}
/* Estilos necesarios para el overlay de carga */
.loading-overlay {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-color: rgba(0, 0, 0, 0.75); /* Fondo semitransparente oscuro */
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    z-index: 1000; /* Asegura que esté por encima de todo */
    color: #fff;
    font-size: 1.2em;
}

.loading-text {
    margin-top: 15px;
    font-weight: bold;
    color: #ffd700; /* Color de tu tema */
}

/* Estilos del Spinner (ejemplo con un spinner simple) */
.spinner {
    border: 4px solid rgba(255, 255, 255, 0.3);
    border-radius: 50%;
    border-top: 4px solid #ffd700; /* Color que gire */
    width: 40px;
    height: 40px;
    animation: spin 1s linear infinite;
}

@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}
.padre {
  margin-top: 25%;
  padding: 20px;
}

.team-leader {
  max-width: 900px;
  margin: 0 auto;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  background: linear-gradient(135deg, rgba(20, 20, 20, 0.95), rgba(30, 30, 30, 0.95));
  border-radius: 15px;
  border: 2px solid rgba(255, 215, 0, 0.3);
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5), 0 0 40px rgba(255, 215, 0, 0.1);
  overflow: hidden;
  color: #ffffff;
}

.header {
  background: linear-gradient(135deg, rgba(0, 0, 0, 0.8), rgba(20, 20, 20, 0.9));
  padding: 30px;
  border-bottom: 2px solid rgba(255, 215, 0, 0.2);
}

.header-top {
  display: flex;
  align-items: center;
  gap: 30px;
  margin-bottom: 25px;
}

.logo-container {
  flex-shrink: 0;
  cursor: pointer;
  transition: all 0.3s ease;
}

.logo {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  border: 3px solid #ffd700;
  object-fit: cover;
  background-color: #ffffff;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3), 0 0 20px #ffd700;
  transition: all 0.3s ease;
}

.logo:hover {
  transform: scale(1.08);
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.4), 0 0 30px #ffd700;
}

.epic-banner {
  flex: 1;
}

.epic-name {
  font-size: 2.2rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 2px;
  color: #ffffff;
  text-shadow: 2px 2px 8px rgba(0, 0, 0, 0.5), 0 0 20px rgba(255, 215, 0, 0.2);
  margin-bottom: 10px;
}

.description {
  font-size: 0.95rem;
  color: #bbb;
  font-style: italic;
  line-height: 1.5;
  padding: 10px 15px;
  background: rgba(255, 215, 0, 0.05);
  border-left: 3px solid #ffd700;
  border-radius: 4px;
  margin-bottom: 12px;
}

.user-role-message {
  font-size: 0.9rem;
  color: #ccc;
  padding: 8px 15px;
  background: rgba(0, 0, 0, 0.3);
  border-radius: 6px;
  border: 1px solid rgba(255, 215, 0, 0.2);
  margin-top: 10px;
}

.user-role-message strong {
  color: #ffd700;
  font-weight: 700;
}

.role-leader {
  color: #ffd700;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.role-member {
  color: #4a90e2;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.badge-tu {
  display: inline-block;
  margin-left: 8px;
  padding: 2px 8px;
  background: linear-gradient(135deg, #ffd700, #ffa500);
  color: #1c1c1c;
  font-size: 0.7rem;
  font-weight: 700;
  border-radius: 4px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  box-shadow: 0 2px 6px rgba(255, 215, 0, 0.3);
}

.header-controls {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
}

.miembros-info {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  padding: 12px 18px;
  background: rgba(255, 215, 0, 0.1);
  border: 2px solid rgba(255, 215, 0, 0.3);
  border-radius: 10px;
}

.miembros-label {
  font-size: 0.85rem;
  color: #aaa;
  text-transform: uppercase;
  letter-spacing: 1px;
  font-weight: 600;
}

.miembros-count {
  font-size: 1.8rem;
  font-weight: 900;
  background: linear-gradient(135deg, #ffd700, #ffa500);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.header-icons {
  display: flex;
  align-items: center;
  gap: 12px;
}

.btn-buzon {
  position: relative;
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 20px;
  background: linear-gradient(135deg, rgba(50, 50, 50, 0.9), rgba(30, 30, 30, 0.9));
  border: 2px solid rgba(255, 215, 0, 0.3);
  border-radius: 10px;
  color: #ffffff;
  cursor: pointer;
  font-weight: 600;
  font-size: 0.9rem;
  transition: all 0.3s ease;
}

.btn-buzon:hover {
  border-color: #ffd700;
  box-shadow: 0 0 15px rgba(255, 215, 0, 0.3);
  transform: translateY(-2px);
}

.btn-buzon.has-requests {
  border-color: #ffd700;
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.4);
}

.btn-buzon .icon {
  width: 18px;
  height: 18px;
}

.badge-buzon {
  position: absolute;
  top: -8px;
  right: -8px;
  width: 28px;
  height: 28px;
  background: linear-gradient(135deg, #ffd700, #ffa500);
  border: 2px solid #ffffff;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.85rem;
  font-weight: 900;
  color: #1c1c1c;
  box-shadow: 0 4px 12px rgba(255, 215, 0, 0.4);
}

.btn-galeria {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 45px;
  height: 45px;
  background: linear-gradient(135deg, rgba(255, 215, 0, 0.2), rgba(255, 165, 0, 0.2));
  border: 2px solid rgba(255, 215, 0, 0.3);
  border-radius: 10px;
  color: #ffd700;
  cursor: pointer;
  transition: all 0.3s ease;
  text-decoration: none;
}

.btn-galeria:hover {
  background: linear-gradient(135deg, #ffd700, #ffa500);
  color: #1c1c1c;
  border-color: #ffd700;
  transform: scale(1.1) rotate(-5deg);
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.4);
}

.btn-galeria .icon {
  width: 22px;
  height: 22px;
}

.btn-notifications {
  display: flex;
}

.nivel-container {
  max-width: 500px;
  margin: 0 auto;
  padding: 20px;
  background: linear-gradient(135deg, rgba(0, 0, 0, 0.4), rgba(20, 20, 20, 0.4));
  border-radius: 12px;
  border: 1px solid rgba(255, 215, 0, 0.2);
}

.nivel-titulo {
  font-size: 1.6rem;
  font-weight: 700;
  color: #ffd700;
  margin-bottom: 15px;
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.3);
}

.barra-progreso {
  width: 100%;
  height: 28px;
  background-color: #333;
  border: 2px solid #ffd700;
  border-radius: 14px;
  overflow: hidden;
  box-shadow: inset 0 0 10px rgba(0, 0, 0, 0.5);
  margin-bottom: 12px;
}

.progreso {
  height: 100%;
  background: linear-gradient(90deg, #ffd700, #fff3b0, #ffd700);
  background-size: 200% 100%;
  animation: shineProgress 2s linear infinite;
  border-radius: 12px 0 0 12px;
  transition: width 0.6s ease-in-out;
  box-shadow: 0 0 15px rgba(255, 215, 0, 0.6);
}

@keyframes shineProgress {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}

.nivel-detalle {
  font-size: 0.9rem;
  color: #ccc;
  text-align: center;
  letter-spacing: 0.5px;
}

.members-section {
  padding: 30px;
}

.section-title {
  font-size: 1.8rem;
  color: #ffd700;
  margin-bottom: 25px;
  padding-bottom: 15px;
  border-bottom: 2px solid rgba(255, 215, 0, 0.2);
  text-shadow: 0 0 8px rgba(255, 215, 0, 0.2);
}

.subsection-title {
  font-size: 1.1rem;
  color: #ffffff;
  margin-bottom: 15px;
  padding: 10px 0;
  border-left: 4px solid #ffd700;
  padding-left: 12px;
}

.members-list-leader {
  list-style: none;
  margin-bottom: 30px;
}

.member-item-leader {
  display: flex;
  align-items: center;
  gap: 18px;
  padding: 18px 20px;
  background: linear-gradient(135deg, rgba(255, 215, 0, 0.1), rgba(255, 165, 0, 0.05));
  border: 2px solid #ffd700;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(255, 215, 0, 0.15);
}

.member-item-leader:hover {
  transform: translateX(8px);
  box-shadow: 0 8px 24px rgba(255, 215, 0, 0.25);
  border-color: #ffa500;
}

.members-list {
  list-style: none;
}

.member-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 15px;
  padding: 16px 20px;
  background: linear-gradient(135deg, rgba(50, 50, 50, 0.8), rgba(30, 30, 30, 0.8));
  border: 1px solid rgba(255, 215, 0, 0.2);
  border-radius: 10px;
  margin-bottom: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
}

.member-item::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 215, 0, 0.1), transparent);
  transition: left 0.6s ease;
}

.member-item:hover {
  background: linear-gradient(135deg, rgba(60, 60, 60, 0.9), rgba(40, 40, 40, 0.9));
  border-color: #ffd700;
  transform: translateX(5px);
  box-shadow: 0 6px 18px rgba(255, 215, 0, 0.2);
}

.member-item:hover::before {
  left: 100%;
}

.profile-picture {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  border: 2px solid #ffd700;
  object-fit: cover;
  box-shadow: 0 0 10px rgba(255, 215, 0, 0.2);
  flex-shrink: 0;
}

.member-details {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.member-name {
  font-size: 1.05rem;
  font-weight: 600;
  color: #ffffff;
  display: flex;
  align-items: center;
  gap: 8px;
}

.member-role {
  font-size: 0.85rem;
  color: #ffd700;
  font-weight: 500;
}

.member-birth {
  font-size: 0.8rem;
  color: #888;
  margin: 0;
}

.btn-expulsar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  border: none;
  background: #ff6b6b;
  color: #ffffff;
  font-size: 20px;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  box-shadow: 0 2px 8px rgba(255, 107, 107, 0.3);
}

.btn-expulsar:hover {
  background: #ff4444;
  transform: scale(1.15);
  box-shadow: 0 4px 16px rgba(255, 107, 107, 0.5);
}

.ver-mas-section {
  display: flex;
  justify-content: center;
  margin-top: 20px;
  padding-top: 15px;
  border-top: 2px solid rgba(255, 215, 0, 0.2);
}

.btn-ver-mas,
.btn-ver-menos {
  padding: 12px 30px;
  background: linear-gradient(135deg, #ffd700, #ffa500);
  color: #1c1c1c;
  border: none;
  border-radius: 8px;
  font-weight: 700;
  font-size: 0.95rem;
  cursor: pointer;
  transition: all 0.3s ease;
  text-transform: uppercase;
  letter-spacing: 1px;
  box-shadow: 0 4px 12px rgba(255, 215, 0, 0.3);
}

.btn-ver-mas:hover,
.btn-ver-menos:hover {
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 8px 20px rgba(255, 215, 0, 0.5);
}

.btn-ver-mas:active,
.btn-ver-menos:active {
  transform: translateY(-1px);
}

.submenu-section {
  display: flex;
  gap: 15px;
  justify-content: center;
  flex-wrap: wrap;
  padding: 30px;
  border-top: 2px solid rgba(255, 215, 0, 0.2);
}

.btn-principal {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 14px 28px;
  border: none;
  border-radius: 10px;
  font-weight: 600;
  font-size: 0.95rem;
  cursor: pointer;
  transition: all 0.3s ease;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.btn-principal .icon {
  width: 20px;
  height: 20px;
}

.btn-config {
  background: linear-gradient(135deg, #ffd700 0%, #ffd700 100%);
  color: #1c1c1c;
  border: 3px solid #ffffff;
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.4), inset 0 0 10px rgba(255, 255, 255, 0.2);
  position: relative;
  overflow: hidden;
}

.btn-config::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
  transition: left 0.6s ease;
}

.btn-config:hover {
  transform: translateY(-4px) scale(1.05);
  box-shadow: 0 12px 35px rgba(255, 215, 0, 0.6), inset 0 0 15px rgba(255, 255, 255, 0.3);
  border-color: #1c1c1c;
}

.btn-config:hover::before {
  left: 100%;
}

.btn-torneos {
  background: linear-gradient(135deg, #1c1c1c 0%, #333333 100%);
  color: #ffd700;
  border: 3px solid #ffd700;
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.3), inset 0 0 10px rgba(0, 0, 0, 0.4);
  position: relative;
  overflow: hidden;
  font-weight: 700;
}

.btn-torneos::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 215, 0, 0.2), transparent);
  transition: left 0.6s ease;
}

.btn-torneos:hover {
  transform: translateY(-4px) scale(1.05);
  box-shadow: 0 12px 35px rgba(255, 215, 0, 0.6), inset 0 0 15px rgba(255, 215, 0, 0.2);
  border-color: #ffffff;
  background: linear-gradient(135deg, #262626 0%, #3a3a3a 100%);
}

.btn-torneos:hover::before {
  left: 100%;
}

.btn-convocatorias {
  background: linear-gradient(135deg, #ffcc00 0%, #cc9900 100%);
  color: #4b3600;
  border: 3px solid #fff3c9;
  box-shadow: 0 4px 15px rgba(204, 153, 0, 0.6), inset 0 0 10px rgba(255, 255, 255, 0.5), inset 0 0 20px #cc9900;
  position: relative;
  overflow: hidden;
  font-weight: 700;
  padding: 12px 25px;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-convocatorias::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.7), transparent);
  transform: skewX(-20deg);
  transition: left 0.4s ease;
}

.btn-convocatorias:hover {
  transform: translateY(-5px) scale(1.03);
  box-shadow: 0 15px 40px rgba(204, 153, 0, 0.6), inset 0 0 20px rgba(255, 255, 255, 0.7);
  border-color: #ffdd44;
  background: linear-gradient(135deg, #ffdd44 0%, #ffcc00 100%);
}

.btn-convocatorias:hover::before {
  left: 100%;
}

.btn-convocatorias:active {
  transform: translateY(-1px);
  box-shadow: 0 4px 10px rgba(204, 153, 0, 0.6);
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.85);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 9999;
  cursor: pointer;
  backdrop-filter: blur(4px);
}

.logo-modal {
  width: 350px;
  height: 350px;
  object-fit: cover;
  border-radius: 15px;
  border: 3px solid #ffd700;
  background: #ffffff;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.6), 0 0 40px rgba(255, 215, 0, 0.3);
  animation: modalZoom 0.3s ease-out;
}

@keyframes modalZoom {
  from {
    opacity: 0;
    transform: scale(0.8);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

.logo-modal:hover {
  transform: scale(1.05);
}

.delete-modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.85);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 9998;
  backdrop-filter: blur(4px);
}

.delete-modal {
  position: relative;
  background: linear-gradient(135deg, #1c1c1c, #2a2a2a);
  border-radius: 15px;
  padding: 40px 30px;
  max-width: 400px;
  width: 90%;
  border: 2px solid rgba(255, 215, 0, 0.3);
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.6), 0 0 0 1px rgba(255, 215, 0, 0.2);
  animation: slideUpModal 0.4s ease-out;
}

.expulsion-modal {
  background: linear-gradient(135deg, #2a1a1a, #3a2a2a) !important;
  border: 3px solid #cc0000 !important;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.7), 0 0 0 1px rgba(204, 0, 0, 0.4), inset 0 0 20px rgba(204, 0, 0, 0.1) !important;
}

.tarjeta-roja {
  width: 80px;
  height: 120px;
  background: linear-gradient(135deg, #cc0000, #990000);
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 20px;
  box-shadow: 0 8px 20px rgba(204, 0, 0, 0.5), inset 0 0 10px rgba(255, 255, 255, 0.1);
  border: 2px solid #ff0000;
  animation: tarjetaShake 0.6s ease-in-out;
}

@keyframes tarjetaShake {
  0%, 100% { transform: rotate(-5deg); }
  25% { transform: rotate(5deg); }
  50% { transform: rotate(-5deg); }
  75% { transform: rotate(5deg); }
}

.tarjeta-text {
  color: #ffffff;
  font-weight: 900;
  font-size: 0.75rem;
  text-align: center;
  letter-spacing: 2px;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.8);
}

.expulsion-image {
  width: 110px !important;
  height: 110px !important;
  border: 4px solid #cc0000 !important;
  box-shadow: 0 8px 25px rgba(204, 0, 0, 0.4), 0 0 20px rgba(204, 0, 0, 0.3) !important;
}

.expulsion-player-name {
  font-size: 1.6rem !important;
  color: #ff6666 !important;
  margin-bottom: 8px !important;
  text-shadow: 0 0 8px rgba(204, 0, 0, 0.4) !important;
  font-weight: 900 !important;
}

.expulsion-confirmation-text {
  font-size: 1.05rem !important;
  color: #cc0000 !important;
  margin-bottom: 8px !important;
  font-weight: 700 !important;
  letter-spacing: 1px !important;
}

.expulsion-warning {
  font-size: 0.85rem !important;
  color: #ff8888 !important;
  margin-bottom: 20px !important;
  font-style: italic !important;
  border-top: 2px solid rgba(204, 0, 0, 0.3) !important;
  border-bottom: 2px solid rgba(204, 0, 0, 0.3) !important;
  padding: 10px 0 !important;
}

.expulsion-actions {
  display: flex;
  gap: 12px;
}

.btn-cancel-expulsion {
  background: linear-gradient(135deg, #444, #555) !important;
  color: #ffffff !important;
  border: 2px solid #666 !important;
}

.btn-cancel-expulsion:hover {
  background: linear-gradient(135deg, #555, #666) !important;
  border-color: #888 !important;
  box-shadow: 0 0 15px rgba(100, 100, 100, 0.4) !important;
}

.btn-confirm-expulsion {
  background: linear-gradient(135deg, #cc0000, #990000) !important;
  color: #ffffff !important;
  border: 2px solid #ff3333 !important;
  box-shadow: 0 4px 12px rgba(204, 0, 0, 0.5) !important;
  font-weight: 700 !important;
  letter-spacing: 1px !important;
  position: relative;
  overflow: hidden;
}

.btn-confirm-expulsion::before {
  content: '⚽ ';
}

.btn-confirm-expulsion::after {
  content: ' ⚽';
}

.btn-confirm-expulsion:hover {
  background: linear-gradient(135deg, #ff0000, #cc0000) !important;
  transform: translateY(-2px) !important;
  box-shadow: 0 8px 25px rgba(204, 0, 0, 0.7), 0 0 20px rgba(204, 0, 0, 0.5) !important;
  border-color: #ffffff !important;
}

.delete-modal-image {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  border: 3px solid #ffd700;
  object-fit: cover;
  margin-bottom: 20px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3), 0 0 15px rgba(255, 215, 0, 0.2);
}

@keyframes slideUpModal {
  from {
    opacity: 0;
    transform: translateY(40px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.modal-close-btn {
  position: absolute;
  top: 15px;
  right: 15px;
  background: none;
  border: none;
  font-size: 28px;
  color: #888;
  cursor: pointer;
  transition: all 0.3s ease;
  width: 35px;
  height: 35px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-close-btn:hover {
  color: #ffd700;
  transform: rotate(90deg) scale(1.2);
}

.delete-modal-content {
  text-align: center;
}

.delete-modal-image {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  border: 3px solid #ffd700;
  object-fit: cover;
  margin-bottom: 20px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3), 0 0 15px rgba(255, 215, 0, 0.2);
}

.delete-modal h2 {
  font-size: 1.5rem;
  color: #ffffff;
  margin-bottom: 12px;
}

.delete-confirmation-text {
  font-size: 1rem;
  color: #bbb;
  margin-bottom: 25px;
}

.delete-modal-actions {
  display: flex;
  gap: 12px;
}

.btn-cancel {
  flex: 1;
  padding: 12px;
  background: linear-gradient(135deg, #444, #555);
  color: #ffffff;
  border: 2px solid #666;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.btn-cancel:hover {
  background: linear-gradient(135deg, #555, #666);
  border-color: #888;
  transform: translateY(-2px);
}

.btn-confirm-delete {
  flex: 1;
  padding: 12px;
  background: linear-gradient(135deg, #ff4444, #cc0000);
  color: #ffffff;
  border: 2px solid transparent;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  box-shadow: 0 4px 12px rgba(255, 68, 68, 0.3);
}

.btn-confirm-delete:hover {
  background: linear-gradient(135deg, #ff6b6b, #ff0000);
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(255, 68, 68, 0.5);
}

.modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.85);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  padding: 20px;
  backdrop-filter: blur(4px);
}

.modal-content {
  background: linear-gradient(135deg, #1c1c1c, #2a2a2a);
  border-radius: 15px;
  padding: 0;
  max-width: 600px;
  width: 100%;
  max-height: 80vh;
  overflow-y: auto;
  border: 2px solid rgba(255, 215, 0, 0.3);
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.6), 0 0 0 1px rgba(255, 215, 0, 0.2);
  animation: slideUpModal 0.4s ease-out;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 25px;
  border-bottom: 2px solid rgba(255, 215, 0, 0.2);
  background: rgba(0, 0, 0, 0.3);
  position: sticky;
  top: 0;
  z-index: 10;
}

.modal-header h3 {
  font-size: 1.5rem;
  color: #ffd700;
  margin: 0;
  text-shadow: 0 0 8px rgba(255, 215, 0, 0.2);
}

.btn-modal-close {
  background: none;
  border: none;
  font-size: 24px;
  color: #888;
  cursor: pointer;
  transition: all 0.3s ease;
  width: 35px;
  height: 35px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.btn-modal-close:hover {
  color: #ffd700;
  transform: rotate(90deg) scale(1.15);
}

.sin-solicitudes {
  text-align: center;
  color: #888;
  font-size: 1rem;
  padding: 50px 30px;
  margin: 20px;
  background: rgba(68, 68, 68, 0.2);
  border-radius: 12px;
  border: 2px dashed rgba(255, 215, 0, 0.2);
}

.icon-empty {
  width: 48px;
  height: 48px;
  margin-bottom: 12px;
  opacity: 0.5;
}

.request-list {
  list-style: none;
  padding: 20px;
}

.request-list::-webkit-scrollbar {
  width: 8px;
}

.request-list::-webkit-scrollbar-track {
  background: rgba(100, 100, 100, 0.1);
  border-radius: 4px;
}

.request-list::-webkit-scrollbar-thumb {
  background: linear-gradient(180deg, #ffd700, #ffa500);
  border-radius: 4px;
}

.request-list::-webkit-scrollbar-thumb:hover {
  background: linear-gradient(180deg, #ffa500, #ff8c00);
}

.request-item {
  background: linear-gradient(135deg, rgba(50, 50, 50, 0.8), rgba(30, 30, 30, 0.8));
  border-radius: 10px;
  padding: 16px;
  margin-bottom: 12px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  transition: all 0.3s ease;
  border: 1px solid rgba(255, 215, 0, 0.2);
  position: relative;
  overflow: hidden;
  cursor: pointer;
}

.request-item::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 215, 0, 0.1), transparent);
  transition: left 0.6s ease;
}

.request-item:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(255, 215, 0, 0.25);
  border-color: rgba(255, 215, 0, 0.4);
  background: linear-gradient(135deg, rgba(60, 60, 60, 0.9), rgba(40, 40, 40, 0.9));
}

.request-item:hover::before {
  left: 100%;
}

.request-user {
  display: flex;
  align-items: center;
  gap: 12px;
  flex: 1;
}

.profile-pic {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  border: 2px solid #ffd700;
  object-fit: cover;
  box-shadow: 0 0 8px rgba(255, 215, 0, 0.2);
}

.user-name {
  font-weight: 600;
  color: #ffffff;
}

.request-actions {
  display: flex;
  gap: 8px;
}

.btn-accept {
  padding: 8px 14px;
  background: linear-gradient(135deg, #ffd700, #ffa500);
  color: #1c1c1c;
  border: none;
  border-radius: 6px;
  font-size: 0.8rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  box-shadow: 0 2px 8px rgba(255, 215, 0, 0.2);
}

.btn-accept:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(255, 215, 0, 0.4);
}

.btn-reject {
  padding: 8px 14px;
  background: linear-gradient(135deg, #ff4444, #cc0000);
  color: #ffffff;
  border: none;
  border-radius: 6px;
  font-size: 0.8rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  box-shadow: 0 2px 8px rgba(255, 107, 107, 0.2);
}

.btn-reject:hover {
  background: linear-gradient(135deg, #ff6b6b, #ff0000);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(255, 107, 107, 0.4);
}

.btn-modal-close-bottom {
  width: 100%;
  padding: 14px;
  background: linear-gradient(135deg, #444, #555);
  color: #ffffff;
  border: 2px solid rgba(255, 215, 0, 0.3);
  border-radius: 0 0 15px 15px;
  font-size: 0.95rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.btn-modal-close-bottom:hover {
  background: linear-gradient(135deg, #ffd700, #ffa500);
  color: #1c1c1c;
  border-color: #ffd700;
}
.opciones-modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background: rgba(0, 0, 0, 0.85);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 9999;
  backdrop-filter: blur(4px);
}

.opciones-content {
  position: relative;
  background: linear-gradient(135deg, #1c1c1c, #2a2a2a);
  border: 2px solid #ffd700;
  padding: 40px 35px;
  border-radius: 15px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.6), 0 0 30px rgba(255, 215, 0, 0.3);
  text-align: center;
  max-width: 350px;
  animation: slideUpModal 0.4s ease-out;
}

.opciones-content h3 {
  font-size: 1.5rem;
  color: #ffd700;
  margin-bottom: 25px;
  margin-top: 0;
  text-shadow: 0 0 8px rgba(255, 215, 0, 0.2);
}

.cerrar {
  position: absolute;
  top: 12px;
  right: 12px;
  background: none;
  border: none;
  font-size: 28px;
  color: #888;
  cursor: pointer;
  transition: all 0.3s ease;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.cerrar:hover {
  transform: scale(1.2) rotate(90deg);
  color: #ffd700;
}

.opcion-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  padding: 14px 20px;
  border: 2px solid transparent;
  border-radius: 10px;
  margin: 12px 0;
  font-weight: 600;
  font-size: 0.95rem;
  cursor: pointer;
  width: 100%;
  transition: all 0.3s ease;
  text-transform: uppercase;
  letter-spacing: 1px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.opcion-btn .icon {
  width: 20px;
  height: 20px;
}

.btn-torneos-modal {
  background: linear-gradient(135deg, #ffd700 0%, #ffed4e 50%, #ffd700 100%);
  color: #1c1c1c;
  border: 3px solid #ffffff;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.25), inset 0 0 8px rgba(255, 255, 255, 0.15);
  position: relative;
  overflow: hidden;
  font-weight: 700;
  letter-spacing: 1.5px;
}

.btn-torneos-modal::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle, rgba(255, 255, 255, 0.2), transparent);
  opacity: 0;
  transition: opacity 0.5s ease;
}

.btn-torneos-modal:hover {
  background: linear-gradient(135deg, #ffed4e 0%, #ffd700 50%, #ffed4e 100%);
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.35), inset 0 0 12px rgba(255, 255, 255, 0.2);
  transform: scale(1.12) translateY(-5px);
  border-color: #1c1c1c;
}

.btn-torneos-modal:hover::before {
  opacity: 1;
}
.btn-partidos-modal {
  background: linear-gradient(135deg, #0052cc 0%, #4a90e2 50%, #0052cc 100%);
  color: #ffffff;
  border: 3px solid #ffffff;
  box-shadow: 0 4px 15px rgba(0, 82, 204, 0.25), inset 0 0 8px rgba(255, 255, 255, 0.15);
  position: relative;
  overflow: hidden;
  font-weight: 700;
  letter-spacing: 1.5px;
}

.btn-partidos-modal::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle, rgba(255, 255, 255, 0.2), transparent);
  opacity: 0;
  transition: opacity 0.5s ease;
}

.btn-partidos-modal:hover {
  background: linear-gradient(135deg, #4a90e2 0%, #0052cc 50%, #4a90e2 100%);
  box-shadow: 0 8px 25px rgba(0, 82, 204, 0.35), inset 0 0 12px rgba(255, 255, 255, 0.2);
  transform: scale(1.12) translateY(-5px);
  border-color: #ffffff;
}

.btn-partidos-modal:hover::before {
  opacity: 1;
}
.btn-finalizados-modal {
  background: linear-gradient(135deg, #c70000 0%, #ff3333 50%, #c70000 100%);
  color: #ffffff;
  border: 3px solid #ffffff;
  box-shadow: 0 4px 15px rgba(199, 0, 0, 0.25), inset 0 0 8px rgba(255, 255, 255, 0.15);
  position: relative;
  overflow: hidden;
  font-weight: 700;
  letter-spacing: 1.5px;
}

.btn-finalizados-modal::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle, rgba(255, 255, 255, 0.2), transparent);
  opacity: 0;
  transition: opacity 0.5s ease;
}

.btn-finalizados-modal:hover {
  background: linear-gradient(135deg, #ff3333 0%, #c70000 50%, #ff3333 100%);
  box-shadow: 0 8px 25px rgba(199, 0, 0, 0.35), inset 0 0 12px rgba(255, 255, 255, 0.2);
  transform: scale(1.12) translateY(-5px);
  border-color: #ffffff;
}

.btn-finalizados-modal:hover::before {
  opacity: 1;
}

/* Responsive */
@media (max-width: 768px) {
  .header-top {
    flex-direction: column;
    text-align: center;
    gap: 20px;
  }

  .logo-container {
    display: flex;
    justify-content: center;
  }

  .logo {
    width: 100px;
    height: 100px;
  }

  .epic-name {
    font-size: 1.8rem;
  }

  .header-controls {
    flex-direction: column;
    width: 100%;
  }

  .header-icons {
    width: 100%;
    justify-content: center;
  }

  .btn-buzon .btn-label {
    display: none;
  }

  .btn-buzon {
    width: 50px;
    justify-content: center;
  }

  .submenu-section {
    flex-direction: column;
  }

  .btn-principal {
    width: 100%;
    justify-content: center;
  }

  .member-item {
    flex-wrap: wrap;
  }

  .request-item {
    flex-wrap: wrap;
  }

  .request-actions {
    width: 100%;
    justify-content: space-between;
  }

  .modal-content {
    max-height: 90vh;
  }

  .delete-modal {
    width: 85%;
    padding: 30px 20px;
  }
}

@media (max-width: 480px) {
  .padre {
    margin-top: 40%;
    padding: 10px;
  }

  .team-leader {
    border-radius: 10px;
  }

  .header {
    padding: 20px;
  }

  .epic-name {
    font-size: 1.4rem;
    letter-spacing: 1px;
  }

  .members-section {
    padding: 20px;
  }

  .section-title {
    font-size: 1.4rem;
  }

  .modal-header h3 {
    font-size: 1.2rem;
  }

  .btn-principal {
    padding: 12px 20px;
    font-size: 0.85rem;
  }
}
</style>