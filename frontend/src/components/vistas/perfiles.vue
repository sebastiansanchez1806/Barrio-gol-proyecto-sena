<template>

  <button class="back-button" @click="goBack">
    <i class="fas fa-arrow-left"></i> Volver
  </button>
  <div class="profile-container">
    <div class="reportar-container">
      <button @click="abrirModal" class="reportar-btn" title="Reportar usuario">
        <img class="reportar-img" src="../assets/imagenes/denunciante.png" alt="Reportar usuario" />
      </button>
    </div>
    <transition name="modal">
      <div v-if="modalAbierto" class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-50 backdrop-blur-md z-50 modal-overlay-custom">
        <div class="bg-white p-6 rounded-2xl shadow-2xl w-[400px] flex flex-col border border-gray-200 scale-in modal-peligroso-mejorado">
          <h2 class="txt modal-title-custom">
            <span class="text-red-600 text-3xl">⚠</span> Reportar Usuario
          </h2>
          <label class="text-gray-700 font-medium mb-2 label-custom">Motivo del reporte:</label>
          <select v-model="motivoSeleccionado" class="p-2 border rounded-xl focus:ring-4 focus:ring-red-500 transition-all duration-300 outline-none select-peligroso-mejorado">
            <option value="">Seleccione un motivo...</option>
            <option v-for="(opcion, index) in opcionesReporte" :key="index" :value="opcion">
              {{ opcion }}
            </option>
          </select>
          <transition name="fade">
            <div v-if="motivoSeleccionado" class="mt-4">
              <label class="label-custom">Motivo:</label>
              <textarea v-model="descripcion" placeholder="Explica qué sucedió..." class="w-full p-2 border rounded-xl resize-none h-24 focus:ring-4 focus:ring-red-500 transition-all duration-300 outline-none textarea-peligroso-mejorado"></textarea>
            </div>
          </transition>
          <div class="flex justify-between items-center mt-6">
            <button @click="cerrarModal" class="px-4 py-2 bg-gray-300 text-gray-800 rounded-full hover:bg-gray-400 hover:scale-105 transition-all duration-300 boton-cancelar-custom">
              Cancelar
            </button>
            <button @click="enviarReporteConfirmar" class="px-6 py-2 bg-red-600 text-white rounded-full shadow-md hover:bg-red-700 hover:scale-105 transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed boton-peligroso-mejorado" :disabled="!motivoSeleccionado || !descripcion">
              Enviar Reporte
            </button>
          </div>
        </div>
      </div>
    </transition>
    <div class="usuario">
      <div class="team-info" v-if="team.name" @click="verEquipo(team.id)" title="Ver equipo">
        <img class="team-logo" :src="teamLogoUrl" alt="Logo del equipo" />
        <div class="team-details">
          <p class="team-name">Equipo: {{ team.name }}</p>
          <p class="team-city">{{ team.city || 'N/A' }}</p>
          <p class="team-description">{{ team.teamDescriptionFormatted }}</p>
        </div>
      </div>
      <div v-else class="no-team-info">
        <p><span class="sin-equipo-triste"> Jugador sin equipo </span></p>
      </div>
      <div class="profile-info">
        <div class="profile-header">
          <img class="profile-picture" :src="profilePictureUrl" alt="Foto de perfil" @click="showImage = true" />
          <div class="user-details">
            <h2>{{ userProfile.name }}</h2>
            <p class="inc">
              <strong class="valup">Ciudad: </strong>{{ userProfile.city }}
            </p>
            <p class="inc">
              <strong class="valup">Edad: </strong>{{ userProfile.Edad }}
            </p>
            <p class="inc">
              <strong class="valup">Posición: </strong> {{ userProfile.position }}
            </p>
            <div class="inc description-container">
              <strong class="valup">Descripción: </strong>
              <div v-html="userDescriptionFormatted"></div>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div v-if="showImage" class="image-modal" @click="showImage = false">
      <img class="large-image" :src="profilePictureUrl" alt="Foto de perfil" @click.stop />
    </div>
    <div class="videos-section">
      <h3>Videos del Usuario</h3>
      <div class="search-container">
        <input type="text" v-model="searchQuery" placeholder="Buscar video por nombre..." class="video-search" />
        <i v-if="searchQuery" @click="clearSearch" class="fas fa-times-circle clear-search-icon"></i>
      </div>
      <div class="videos-grid">
        <div v-if="currentVideos.length === 0 && !isLoading && initialLoadComplete" class="no-videos-message">
          <p class="no_hay">No hay videos disponibles.</p>
        </div>
        <div class="video-card" v-for="video in currentVideos" :key="video.url" @click="irAVideo(video.id, userProfile.documento)">
          <div class="video-content">
            <div class="video-container">
              <video :src="video.url" class="video-preview" @mouseover="playVideo($event)" @mouseleave="pauseVideo($event)" muted loop>
                Tu navegador no soporta el video.
              </video>
              <div class="play-overlay">
                <i class="fas fa-play-circle play-icon"></i>
              </div>
              <div class="likes-overlay-visible">
                <span class="likes-count">🔥 {{ video.likes }}</span>
              </div>
            </div>
            <br />
            <p class="video-description">{{ video.description }}</p>
          </div>
        </div>
      </div>
      <div ref="sentinel" class="sentinel">
        <p v-if="isLoading">Cargando más videos...</p>
        <p v-if="!hasMoreVideos && currentVideos.length > 0 && initialLoadComplete">No hay más videos para mostrar.</p>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
<<<<<<< HEAD:Frond-end/Barrio/src/components/perfiles.vue
import Headerapp from './Headerapp.vue';
import headermobile from './headermobile.vue';
import { useUsuarios } from '@/stores/usuario';
import Swal from 'sweetalert2';
=======
import Headerapp from '../layout/Headerapp.vue';
import headermobile from '../layout/headermobile.vue';
import ReportarUsuario from './ReportarUsuario.vue';
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/perfiles.vue

export default {
  components: {
    Headerapp,
    headermobile,
  },
  data() {
    return {
      isTeamInfoVisible: false,
      isTeamInfoClicked: false,
      showImage: false,
      searchQuery: '',
      currentPage: 1,
      videosPerPage: 5,
      isLoading: false,
      hasMoreVideos: true,
      initialLoadComplete: false, // Nueva variable para controlar la carga inicial
      observer: null, // Referencia al observer
      userProfile: {
        documento: '',
        picture: '',
        name: '',
        city: '',
        Edad: '',
        position: '',
        correo: '',
        description: '',
        equipos_tiene: '',
        videos: [],
      },
      team: {
        logo: '',
        name: '',
        city: '',
        description: '',
      },
      modalAbierto: false,
      motivoSeleccionado: '',
      descripcion: '',
      opcionesReporte: ['Nombre inapropiado', 'Foto de perfil inapropiada', 'Descripción inapropiada', 'Comportamiento tóxico', 'Spam o publicidad no deseada', 'Acoso o intimidación', 'Contenido ofensivo o violento', 'Suplantación de identidad', 'Otro'],
    };
  },
  computed: {
    profilePictureUrl() {
      return this.userProfile.picture ? `http://127.0.0.1:8000/${this.userProfile.picture}` : 'default.png';
    },
    teamLogoUrl() {
      return this.team && this.team.logo ? `http://127.0.0.1:8000/${this.team.logo}` : 'default-team.png';
    },
    currentVideos() {
      if (!this.searchQuery) {
        return this.userProfile.videos.map(video => ({
          ...video,
          description: this.truncateDescription(video.description)
        }));
      }
      return this.userProfile.videos.filter(video => video.description.toLowerCase().includes(this.searchQuery.toLowerCase())).map(video => ({
        ...video,
        description: this.truncateDescription(video.description)
      }));
    },
    userDescriptionFormatted() {
      return this.formatDescription(this.userProfile.description);
    },
    teamDescriptionFormatted() {
      return this.formatDescription(this.team.description);
    }
  },
  methods: {
    truncateDescription(text) {
      if (!text) return '';
      const maxLength = 35;
      return text.length > maxLength ? text.substring(0, maxLength) + '...' : text;
    },
    formatDescription(text) {
      if (!text) return 'N/A';
      const maxCharsPerLine = 60;
      const words = text.split(' ');
      let formattedText = '';
      let currentLine = '';

      words.forEach(word => {
        if ((currentLine + ' ' + word).length <= maxCharsPerLine) {
          currentLine += (currentLine === '' ? '' : ' ') + word;
        } else {
          formattedText += currentLine + '<br>';
          currentLine = word;
        }
      });
      formattedText += currentLine;
      if (formattedText.length > maxCharsPerLine && words.length === 1) {
        let longWord = formattedText;
        formattedText = '';
        for (let i = 0; i < longWord.length; i += maxCharsPerLine) {
          formattedText += longWord.substring(i, i + maxCharsPerLine) + '<br>';
        }
      }

      return formattedText;
    },
    abrirModal() {
      this.modalAbierto = true;
    },
    cerrarModal() {
      this.modalAbierto = false;
      this.motivoSeleccionado = '';
      this.descripcion = '';
    },
    async enviarReporteConfirmar() {
      if (!this.motivoSeleccionado || !this.descripcion) {
        Swal.fire({
          icon: 'warning',
          title: '⚠️ Faltan datos',
          text: 'Por favor, selecciona un motivo y escribe una descripción.',
          confirmButtonText: 'Entendido',
          confirmButtonColor: '#ff4d4d',
        });
        return;
      }
      const result = await Swal.fire({
        title: '¿Estás seguro?',
        text: 'Tu cuenta puede ser suspendida si envías muchos reportes a la vez (spam).',
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#d33',
        cancelButtonColor: '#3085d6',
        confirmButtonText: 'Sí, enviar reporte',
        cancelButtonText: 'Cancelar',
        customClass: {
          container: 'swal-container-custom',
          popup: 'swal-popup-custom',
          title: 'swal-title-custom',
          content: 'swal-text-custom'
        }
      });
      if (result.isConfirmed) {
        this.enviarReporte();
      }
    },
    async enviarReporte() {
      try {
        const usuariosStore = useUsuarios();
        const documentoReportante = usuariosStore.usuario.documento;
        const documentoReportado = this.userProfile.documento;
        const formData = new FormData();
        formData.append('documento_reportante', documentoReportante);
        formData.append('documento_reportado', documentoReportado);
        formData.append('motivo', this.motivoSeleccionado);
        formData.append('comentario', this.descripcion);
        const response = await axios.post('http://127.0.0.1:8000/reportar_usuario/', formData);
        console.log('Reporte registrado con ID:', response.data.reporte_id);
        Swal.fire({
          icon: 'success',
          title: 'Reporte enviado exitosamente',
          text: '✅ Tu reporte ha sido enviado correctamente y será revisado.',
          showConfirmButton: false,
          timer: 2000,
        });
        this.cerrarModal();
      } catch (error) {
        console.error('❌ Error al enviar reporte:', error);
        Swal.fire({
          icon: 'error',
          title: 'Oops...',
          text: '❌ Ocurrió un error al enviar el reporte. Inténtalo de nuevo más tarde.',
          confirmButtonText: 'Cerrar',
          confirmButtonColor: '#ff4d4d',
        });
      }
    },
    verEquipo(id) {
      this.$router.push({ name: 'inspeccion_equipo', params: { id } });
    },
    closeTeamInfo(event) {
      event.stopPropagation();
      this.isTeamInfoVisible = false;
      this.isTeamInfoClicked = false;
    },
    irAVideo(id, documento) {
    this.$router.push({
      name: 'reproduccion',
      params: { id },
      query: { usuarioDocumento: documento }
    });
  },
    clearSearch() {
      this.searchQuery = '';
    },
    async fetchUserData() {
      const documento = this.$route.params.documento;
      this.isLoading = true;
      this.initialLoadComplete = false;
      
      try {
        const userResponse = await axios.get(`http://localhost:8000/api/usuario/${documento}`);
        this.userProfile = {
          documento: documento,
          picture: userResponse.data.imagen || '',
          name: userResponse.data.nombre,
          city: userResponse.data.ciudad || 'N/A',
          Edad: userResponse.data.Edad || 'N/A',
          position: userResponse.data.posicion || 'N/A',
          correo: userResponse.data.correo,
          description: userResponse.data.descripcion || 'N/A',
          equipos_tiene: userResponse.data.equipos_tiene || 0,
          videos: [],
        };
        
        if (userResponse.data.equipos_tiene > 0) {
          const teamResponse = await axios.get(`http://localhost:8000/equipos_traer/${userResponse.data.equipos_tiene}`);
          this.team = {
            id: teamResponse.data.Id_team,
            logo: teamResponse.data.logoTeam || '',
            name: teamResponse.data.nombreteam || '',
            city: teamResponse.data.location || '',
            description: teamResponse.data.Descripcion || '',
          };
        } else {
          this.team = {
            logo: '',
            name: '',
            city: '',
            description: ''
          };
        }
        
        // Resetear variables para la carga de videos
        this.currentPage = 1;
        this.hasMoreVideos = true;
        this.userProfile.videos = [];
        
        // Cargar los primeros videos inmediatamente
        await this.fetchMoreVideos();
        
        // Marcar que la carga inicial está completa
        this.initialLoadComplete = true;
        
      } catch (error) {
        console.error('Error cargando datos del usuario:', error);
        this.initialLoadComplete = true; // Marcar como completo incluso si hay error
      } finally {
        this.isLoading = false;
      }
    },
    async fetchMoreVideos() {
      if (this.isLoading || !this.hasMoreVideos) return;
      
      this.isLoading = true;
      const documento = this.$route.params.documento;
      
      try {
        const response = await axios.get(`http://localhost:8000/listarvideosdef/${documento}`, {
          params: {
            skip: (this.currentPage - 1) * this.videosPerPage,
            limit: this.videosPerPage,
          },
        });
        
        const newVideos = response.data.map(video => ({
          id: video.id,
          url: `http://127.0.0.1:8000/${video.url}`,
          description: video.description,
          likes: video.likes,
        }));
        
        this.userProfile.videos.push(...newVideos);
        
        if (newVideos.length < this.videosPerPage) {
          this.hasMoreVideos = false;
        } else {
          this.currentPage++;
        }
      } catch (error) {
        console.error('Error cargando más videos:', error);
        this.hasMoreVideos = false;
      } finally {
        this.isLoading = false;
      }
    },
    setupIntersectionObserver() {
      // Limpiar observer existente si existe
      if (this.observer) {
        this.observer.disconnect();
      }
      
      const options = {
        root: null,
        rootMargin: '100px', // Aumentar el margen para cargar antes
        threshold: 0.1,
      };
      
      this.observer = new IntersectionObserver(entries => {
        entries.forEach(entry => {
          if (entry.isIntersecting && !this.isLoading && this.hasMoreVideos && this.initialLoadComplete) {
            this.fetchMoreVideos();
          }
        });
      }, options);
      
      const sentinel = this.$refs.sentinel;
      if (sentinel) {
        this.observer.observe(sentinel);
      }
    },
    playVideo(event) {
      event.target.play();
    },
    pauseVideo(event) {
      event.target.pause();
    },
    toggleTeamInfo() {
      this.isTeamInfoClicked = !this.isTeamInfoClicked;
    },
    goBack() {
      this.$router.go(-1);
    },
  },
  async mounted() {
    await this.fetchUserData();
    this.$nextTick(() => {
      this.setupIntersectionObserver();
    });
  },
  beforeUnmount() {
    // Limpiar el observer cuando el componente se desmonte
    if (this.observer) {
      this.observer.disconnect();
    }
  },
};
</script>
<style scoped>
.description-container {
  border-top: solid rgba(255, 255, 255, 0.64);
  width: 85%;
  max-width: 100%;
  margin: 1% auto;
  font-family: Cambria, Cochin, Georgia, Times, 'Times New Roman', serif;
  font-size: 100%;
  font-weight: 500;
  color: #fcd340c3;
  text-shadow: 1px 1px 1px #00000050, 0 0 2px #fff4c170, 0 0 2px #ffffff;
  line-height: 1.4em;
  text-align: center;
  word-break: break-word;
}

.team-description {
  font-size: 0.8rem;
  color: #ccc;
  margin: 5px 0 0 0;
  word-wrap: break-word;
  max-width: 250px;
}
body, html {
  height: 100%;
  margin: 0;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  color: white;
  background-color: #000;
}
.profile-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 1rem;
  min-width: 60vw;
  margin: 20vh auto 0;
  max-width: 1100px;
  border: 2px solid white;
  box-shadow: 0 0 30px rgba(0, 0, 0, 0.7);
  border-radius: 16px;
  background: linear-gradient(rgba(0, 0, 0, 0.7), rgba(0, 0, 0, 0.7)), url('../assets/imagenes/fondo_perfil.jpeg');
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
}

.back-button {
  position: fixed;
  top: 100px;
  z-index: 9998;
  transition: all 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
}
.reportar-container {
 position: fixed;
  top: 100px;
  z-index: 900;
  transition: all 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
}

.back-button {
  left: 30px;
  background-color: transparent;
  color: #FFD700;
  padding: 12px 24px;
  border: 2px solid #FFD700;
  border-radius: 50px;
  font-weight: bold;
  font-size: 1.1rem;
  cursor: pointer;
  box-shadow: 0 0 10px rgba(255, 215, 0, 0.5);
  display: flex;
  align-items: center;
  gap: 8px;
}

.back-button:hover {
  background-color: #FFD700;
  color: black;
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.8);
}

.back-button i {
  font-size: 1.2em;
}

.reportar-container {
  right: 30px;
}

.reportar-btn {
  background-color: transparent;
  border: none;
  width: 70px;
  height: 70px;
  cursor: pointer;
  display: flex;
  justify-content: center;
  align-items: center;
  transition: transform 0.3s ease-in-out, filter 0.3s ease-in-out;
  border-radius: 50%;
  padding: 5px;
}

.reportar-btn:hover {
  transform: scale(1.1);
  filter: drop-shadow(0 0 10px rgba(255, 0, 0, 0.7));
}

.reportar-img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  transition: transform 0.3s ease;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: rgba(0, 0, 0, 0.7);
  backdrop-filter: blur(10px) brightness(0.5);
  z-index: 9999;
  animation: fadeIn 0.3s ease-out;
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

.modal-content {
  background: linear-gradient(145deg, #1e1e1e, #2a2a2a);
  border: 1px solid #444;
  padding: 1.5rem;
  border-radius: 1.5rem;
  box-shadow: 0 25px 50px rgba(0, 0, 0, 0.8);
  width: 90%;
  max-width: 450px;
  animation: scaleIn 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
  color: white;
}

@keyframes scaleIn {
  from {
    transform: scale(0.7);
    opacity: 0;
  }
  to {
    transform: scale(1);
    opacity: 1;
  }
}

.txt {
  font-size: 2rem;
  font-weight: bold;
  color: #fff;
  text-shadow: 2px 2px 5px rgba(0, 0, 0, 0.3);
  text-align: center;
  margin-bottom: 1.5rem;
}

.text-red-600 {
  color: #ef4444;
}

.text-gray-700 {
  color: #d1d5db;
}

.p-2 {
  padding: 0.75rem;
}

.border {
  border: 1px solid #4b5563;
}

.rounded-xl {
  border-radius: 0.75rem;
}

.focus\:ring-4:focus {
  outline: none;
  box-shadow: 0 0 0 4px rgba(239, 68, 68, 0.5);
}

.focus\:ring-red-500:focus {
  border-color: #ef4444;
}

.transition-all {
  transition-property: all;
  transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
  transition-duration: 0.3s;
}

.w-full {
  width: 100%;
}

.resize-none {
  resize: none;
}

.bg-gray-300 {
  background: #4b5563;
  color: #fff;
  font-weight: bold;
}

.hover\:bg-gray-400:hover {
  background: #6b7280;
}

.px-4 {
  padding-left: 1rem;
  padding-right: 1rem;
}

.py-2 {
  padding-top: 0.5rem;
  padding-bottom: 0.5rem;
}

.rounded-full {
  border-radius: 9999px;
}

.hover\:scale-105:hover {
  transform: scale(1.05);
}

.bg-red-600 {
  background: linear-gradient(90deg, #ef4444, #dc2626);
  color: white;
  font-weight: bold;
}

.hover\:bg-red-700:hover {
  background: linear-gradient(90deg, #dc2626, #b91c1c);
}

.disabled\:opacity-50:disabled {
  opacity: 0.5;
}

.disabled\:cursor-not-allowed:disabled {
  cursor: not-allowed;
}

.modal-overlay-custom {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(180deg, rgba(0, 0, 0, 0.9) 0%, rgba(0, 0, 0, 0.8) 100%);
  backdrop-filter: blur(12px);
  z-index: 1000;
}

.modal-peligroso-mejorado {
  background: linear-gradient(135deg, #140101, #210303);
  border: 2px solid #ff4d4d;
  box-shadow:
    0 0 30px rgba(255, 77, 77, 0.6),
    inset 0 0 15px rgba(255, 77, 77, 0.3);
  color: #f7f7f7;
  transition: all 0.5s cubic-bezier(0.25, 0.8, 0.25, 1);
  padding: 2.5rem;
  border-radius: 2rem;
  animation: float-in 0.6s ease-out forwards;
}

@keyframes float-in {
  from {
    transform: translateY(20px) scale(0.9);
    opacity: 0;
  }
  to {
    transform: translateY(0) scale(1);
    opacity: 1;
  }
}

.modal-title-custom {
  font-size: 2.2rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 1px;
  color: #ffcccc;
  text-shadow:
    0 0 10px rgba(255, 0, 0, 0.8),
    0 0 20px rgba(255, 0, 0, 0.6);
  margin-bottom: 2rem;
  position: relative;
  text-align: center;
}

.modal-title-custom::after {
  content: '';
  display: block;
  width: 50%;
  height: 2px;
  background: linear-gradient(90deg, transparent, #ff4d4d, transparent);
  margin: 10px auto 0;
}

.modal-title-custom span {
  animation: pulse-glow 2s infinite ease-in-out;
  display: inline-block;
}

@keyframes pulse-glow {
  0%, 100% {
    transform: scale(1);
    color: #ff0000;
    text-shadow: 0 0 10px #ff0000;
  }
  50% {
    transform: scale(1.2);
    color: #ff6666;
    text-shadow: 0 0 20px #ff6666, 0 0 30px #ff3333;
  }
}

.label-custom {
  font-size: 1rem;
  color: #e0e0e0;
  font-weight: 600;
  margin-bottom: 0.5rem;
  letter-spacing: 0.5px;
}

.select-peligroso-mejorado, .textarea-peligroso-mejorado {
  background-color: #331a1a;
  border: 1px solid #ff6666;
  color: #fff;
  border-radius: 0.75rem;
  padding: 0.75rem 1rem;
  font-size: 1rem;
  transition: all 0.4s ease-in-out;
  appearance: none;
}

.select-peligroso-mejorado:focus, .textarea-peligroso-mejorado:focus {
  border-color: #ff0000;
  box-shadow: 0 0 15px rgba(255, 0, 0, 0.8), inset 0 0 5px rgba(255, 0, 0, 0.5);
  background-color: #402020;
}

.textarea-peligroso-mejorado {
  height: 100px;
  resize: vertical;
}

.boton-peligroso-mejorado {
  background: linear-gradient(90deg, #dc2626, #991b1b);
  border: 2px solid #ff4d4d;
  box-shadow: 0 6px 20px rgba(220, 38, 38, 0.6);
  transition: all 0.3s cubic-bezier(0.68, -0.55, 0.27, 1.55);
  font-weight: 700;
  letter-spacing: 1px;
}

.boton-peligroso-mejorado:hover {
  background: linear-gradient(90deg, #b91c1c, #7f1d1d);
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 10px 30px rgba(220, 38, 38, 0.8);
}

.boton-peligroso-mejorado:disabled {
  background: #331a1a;
  border-color: #666;
  box-shadow: none;
  cursor: not-allowed;
  transform: none;
}

.boton-cancelar-custom {
  background: transparent;
  border: 1px solid #6b7280;
  color: #d1d5db;
  font-weight: 600;
  transition: all 0.3s ease-in-out;
}

.boton-cancelar-custom:hover {
  background: rgba(107, 114, 128, 0.2);
  border-color: #9ca3af;
  color: #e5e7eb;
  transform: scale(1.05);
}

.modal-peligroso {
  background: linear-gradient(45deg, #1f0101, #3f0202);
  border: 2px solid #ff4d4d;
  box-shadow: 0 0 20px rgba(255, 77, 77, 0.5), inset 0 0 10px rgba(255, 77, 77, 0.2);
  color: #f7f7f7;
}

.txt span {
  animation: pulse-warn 1.5s infinite;
}

@keyframes pulse-warn {
  0% {
    transform: scale(1);
  }
  50% {
    transform: scale(1.2);
    color: #ff0000;
  }
  100% {
    transform: scale(1);
  }
}

.select-peligroso, .textarea-peligroso {
  background-color: #331a1a;
  border: 1px solid #ff6666;
  color: #fff;
}

.select-peligroso:focus, .textarea-peligroso:focus {
  border-color: #ff0000;
  box-shadow: 0 0 8px rgba(255, 0, 0, 0.6);
}

.boton-peligroso {
  background: linear-gradient(90deg, #dc2626, #991b1b);
  box-shadow: 0 4px 15px rgba(220, 38, 38, 0.4);
}

.boton-peligroso:hover {
  background: linear-gradient(90deg, #991b1b, #7f1d1d);
  transform: translateY(-2px) scale(1.05);
  box-shadow: 0 6px 20px rgba(220, 38, 38, 0.6);
}

.inc {
  width: 85%;
  max-width: 100%;
  font-family: Cambria, Cochin, Georgia, Times, 'Times New Roman', serif;
  font-size: 100%;
  font-weight: 500;
  color: #fcd340c3;
  text-shadow: 1px 1px 1px #00000050, 0 0 2px #fff4c170, 0 0 2px #ffffff;
  line-height: 1.4em;
  text-align: center;
  margin: 1% auto;
}

.valup {
  color: white;
}

.no_hay {
  width: 90%;
  max-width: 600px;
  margin: 5vh auto;
  text-align: center;
  font-size: 1.6vw;
  color: #666;
}

.profile-header {
  display: flex;
  flex-direction: row;
  align-items: center;
  justify-content: center;
  flex-wrap: wrap;
  text-align: center;
  gap: 1.5rem;
}

.profile-picture {
  width: 150px;
  height: 150px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #ffd700;
  box-shadow: 0 0 10px white;
  transition: all 0.3s ease;
}

.profile-picture:hover {
  transform: scale(1.1);
  box-shadow: 0 0 20px #ffd700;
}

.user-details h2 {
  font-size: 1.8rem;
  color: #ffd700;
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.8);
  padding: 10px 15px;
  border-radius: 8px;
  margin-bottom: 1rem;
  font-family: Georgia, 'Times New Roman', Times, serif;
  transition: all 0.3s ease;
}

.user-details h2:hover {
  transform: scale(1.1);
  text-shadow: 0 0 15px white;
}

.user-details p {
  font-size: 1rem;
  margin: 5px 0;
}

.team-info {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 10px 20px;
  background: linear-gradient(45deg, #1a1a1a, #2d2d2d);
  border: 2px solid #ffd700;
  border-radius: 30px;
  cursor: pointer;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.2);
  transition: all 0.3s ease;
  width: fit-content;
  margin: 1.5rem auto;
}

.team-info:hover {
  transform: translateY(-5px) scale(1.05);
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.4);
}

.team-logo {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid #fff;
  transition: transform 0.3s ease;
}

.team-info:hover .team-logo {
  transform: rotate(10deg);
}

.team-details {
  text-align: left;
}

.team-name {
  font-weight: bold;
  color: #ffd700;
  margin: 0;
  font-size: 1.1rem;
}

.team-city {
  font-size: 0.9rem;
  color: #ccc;
  margin: 0;
}
.no-team-info {
  display: flex;
  justify-content: center;
  align-items: center;
  margin: 1.5rem 0;
  padding: 1rem;
  border-radius: 12px;
}
.sin-equipo-triste {
  font-family: 'Segoe UI', Arial, sans-serif;
  font-size: 0.9rem;
  font-weight: 500;
  color: #b0b0b0;
  padding: 8px 15px;
  border-radius: 25px;
  background: linear-gradient(135deg, #333333, #222222, #333333);
  border: 1px solid #555555;
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.5);
  text-shadow: 0 1px 1px rgba(0, 0, 0, 0.7);
  transition: all 0.3s ease-in-out;
  display: inline-block;
  animation: fade-pulse 2s infinite ease-in-out;
}
.sin-equipo-triste:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.7);
  cursor: default;
}
@keyframes fade-pulse {
  0% {
    opacity: 0.7;
    transform: scale(1);
  }
  50% {
    opacity: 1;
    transform: scale(1.02);
  }
  100% {
    opacity: 0.7;
    transform: scale(1);
  }
}
.video-search {
  width: 80%;
  max-width: 500px;
  padding: 1.5vh 2vw;
  margin: 4vh auto;
  display: block;
  font-size: 1.2em;
  color: #fff;
  background-color: #1a1a1a;
  border: 2px solid #333;
  border-radius: 0.8em;
  outline: none;
  transition: border-color 0.3s ease, box-shadow 0.3s ease;
}
.video-search::placeholder {
  color: #aaa;
}
.video-search:focus {
  border-color: #d4af37;
  box-shadow: 0 0 8px rgba(212, 175, 55, 0.5);
}
.search-container {
  position: relative;
  width: 100%;
  max-width: 500px;
  margin: 4vh auto;
}
.video-search {
  width: 100%;
  padding-right: 2.5rem;
}
.clear-search-icon {
  position: absolute;
  right: 1.5rem;
  top: 50%;
  transform: translateY(-50%);
  color: #aaa;
  cursor: pointer;
  font-size: 1.2em;
  transition: color 0.3s ease;
}
.clear-search-icon:hover {
  color: #fff;
}
.videos-section {
  margin-top: 2rem;
  padding: 1.5rem;
  width: 100%;
  background: linear-gradient(90deg, rgba(212, 212, 212, 0.2), rgba(255, 215, 0, 0));
  border: 2px solid #7e7e7e;
  border-radius: 10px;
  color: #ffd700;
  text-align: center;
}
.videos-section h3 {
  font-size: 2rem;
  margin-bottom: 1rem;
  color: white;
  text-shadow: 0 0 10px white;
  border: 2px solid white;
  padding: 0.5rem;
  border-radius: 8px;
  background: linear-gradient(90deg, rgba(224, 197, 108, 0.2), rgba(255, 215, 0, 0));
}
.videos-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1rem;
  width: 100%;
}
.video-card {
  background: #111;
  border-radius: 20px;
  padding: 16px;
  margin: 20px auto;
  max-width: 400px;
  box-shadow: 0 8px 20px rgba(255, 221, 0, 0.2);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  display: flex;
  flex-direction: column;
  align-items: center;
  cursor: pointer;
}
.video-card:hover {
  transform: scale(1.03);
  box-shadow: 0 12px 25px rgba(255, 221, 0, 0.35);
}
.video-content {
  width: 100%;
  text-align: center;
}
.video-container {
  width: 230px;
  height: 290px;
  border-radius: 15px;
  overflow: hidden;
  position: relative;
  border: solid white 1px;
}
.video-preview {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}
.image-modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background: rgba(0, 0, 0, 0.8);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 9999;
}
.large-image {
  max-width: 350px;
  max-height: 350px;
  width: auto;
  height: auto;
  border-radius: 12px;
  box-shadow: 0 0 30px #ffd700;
  border: 3px solid #fff;
  background: #222;
  object-fit: contain;
}

.likes-overlay-visible {
  position: absolute;
  top: 10px;
  right: 10px;
  background: rgba(0, 0, 0, 0.6);
  backdrop-filter: blur(5px);
  border-radius: 15px;
  padding: 5px 10px;
  animation: fadeIn 0.5s ease-in-out;
}
.likes-count {
  font-size: 1.1em;
  font-weight: bold;
  color: #ff6f00;
  text-shadow: 0 0 5px #ff6f00, 0 0 10px rgba(255, 111, 0, 0.5);
  animation: pulse 1.5s infinite;
}
@keyframes pulse {
  0% {
    transform: scale(1);
  }
  50% {
    transform: scale(1.1);
  }
  100% {
    transform: scale(1);
  }
}
.video-description {
  font-size: 0.9em;
  color: rgba(255, 255, 255, 0.755);
  word-wrap: break-word;
  font-family: 'Times New Roman', Times, serif;
}
@media (max-width: 768px) {
  .profile-container {
    margin-top: 10vh;
    padding: 1rem 0.5rem;
    min-width: 95vw;
    border-radius: 12px;
  }
  .back-button {
    top: 90px;
    left: 20px;
    right: auto;
    padding: 10px 18px;
    font-size: 0.9rem;
  }
  .reportar-container {
    top: 90px;
    right: 20px;
    left: auto;
  }
  .reportar-btn {
    width: 50px;
    height: 50px;
  }
  .modal-peligroso-mejorado {
    width: 95%;
    max-width: none;
    padding: 1.5rem;
  }
  .modal-title-custom {
    font-size: 1.8rem;
    margin-bottom: 1.5rem;
  }
  .modal-title-custom span {
    font-size: 2rem !important;
  }
  .select-peligroso-mejorado, .textarea-peligroso-mejorado {
    font-size: 14px;
  }
  .flex.justify-between.items-center.mt-6 {
    flex-direction: column;
    gap: 15px;
  }
  .boton-cancelar-custom, .boton-peligroso-mejorado {
    width: 100%;
    padding: 12px;
    font-size: 1rem;
  }
  .profile-header {
    flex-direction: column;
    gap: 1rem;
  }
  .profile-picture {
    width: 120px;
    height: 120px;
  }
  .user-details h2 {
    font-size: 1.6rem;
    margin: 0;
  }
  .user-details p {
    font-size: 0.9rem;
    margin: 3px 0;
    text-align: center;
  }
  .inc {
    font-size: 0.8em;
    width: 95%;
  }
  .team-info {
    flex-direction: column;
    align-items: center;
    text-align: center;
    padding: 10px 15px;
  }
  .team-logo {
    width: 40px;
    height: 40px;
  }
  .team-name {
    font-size: 1rem;
  }
  .team-city, .team-description {
    font-size: 0.8rem;
    max-width: none;
    text-align: center;
  }
  .no-team-info p {
    font-size: 0.9rem;
  }
  .videos-section {
    padding: 1rem;
  }
  .videos-section h3 {
    font-size: 1.5rem;
  }
  .videos-grid {
    grid-template-columns: 1fr;
  }
}
@media (max-width: 480px) {
  .profile-picture {
    width: 100px;
    height: 100px;
  }
  .large-image {
    max-width: 90vw;
    max-height: 60vw;
  }
  .user-details h2 {
    font-size: 1.3rem;
  }
  .team-info {
    flex-direction: column;
    text-align: center;
    padding: 15px;
    border-radius: 20px;
  }
  .juador_sin {
    font-size: 0.8rem;
  }
  .inc {
    font-size: 0.9em;
  }

  .video-description {
    font-size: 0.9em;
  }

  .video-card {
    max-width: 90vw;
  }

  .video-container {
    width: 200px;
    height: 250px;
  }
}
</style>