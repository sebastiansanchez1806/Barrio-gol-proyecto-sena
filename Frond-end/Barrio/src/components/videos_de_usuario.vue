<template>
  <div class="global">
    <div class="contenedor-titulo">
      <h1 class="titulo">Mis Videos</h1>
    </div>

    <div v-if="videos.length > 0" class="video-container">
      <div 
        v-for="video in videos" 
        :key="video.id" 
        class="video-card"
        @mouseenter="handleMouseEnter(video)"
        @mouseleave="handleMouseLeave(video)"
      >
        <div class="video-wrapper" @click="openVideoModal(video)">
          <video 
            :src="video.url" 
            :muted="true"
            :loop="true"
            class="video-preview"
            @loadedmetadata="onVideoLoaded(video, $event)"
          />
          <div class="video-overlay">
            <div class="play-icon">
              <svg width="60" height="60" viewBox="0 0 24 24" fill="none">
                <path d="M8 5v14l11-7z" fill="currentColor"/>
              </svg>
            </div>
            <div class="video-duration" v-if="video.duration">
              {{ formatDuration(video.duration) }}
            </div>
          </div>
        </div>

        <div class="video-info">
          <div class="video-description">
            <p 
              class="description-text" 
              @click="toggleDescripcion(video)"
            >
              {{ video.expandido ? video.descripcion : obtenerResumen(video.descripcion, 80) }}
              <span
                v-if="video.descripcion && video.descripcion.length > 80"
                class="toggle-text"
              >
                {{ video.expandido ? ' Ver menos' : ' Ver más' }}
              </span>
            </p>
          </div>
          <div class="video-stats">
            <div class="likes-container">
              <div class="likes">
                <span class="likes-count">🔥 {{ formatNumber(video.likes) }}</span>
                <span class="likes-label">LIKES</span>
              </div>
            </div>
            
            <div class="video-metadata">
              <div class="fecha-container">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" class="date-icon">
                  <rect x="3" y="4" width="18" height="18" rx="2" ry="2" stroke="currentColor" stroke-width="2"/>
                  <line x1="16" y1="2" x2="16" y2="6" stroke="currentColor" stroke-width="2"/>
                  <line x1="8" y1="2" x2="8" y2="6" stroke="currentColor" stroke-width="2"/>
                  <line x1="3" y1="10" x2="21" y2="10" stroke="currentColor" stroke-width="2"/>
                </svg>
                <span class="fecha">{{ formatearFechaColombia(video.fecha) }}</span>
              </div>
              
              <div class="video-duration-info" v-if="video.duration">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" class="duration-icon">
                  <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="2"/>
                  <polyline points="12,6 12,12 16,14" stroke="currentColor" stroke-width="2"/>
                </svg>
                <span class="duration">{{ formatDuration(video.duration) }}</span>
              </div>
            </div>
          </div>
        </div>

        <div class="video-actions">
          <button class="delete-btn" @click="confirmDelete(video.id)">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none">
              <path d="M3 6h18M19 6v14a2 2 0 01-2 2H7a2 2 0 01-2-2V6m3 0V4a2 2 0 012-2h4a2 2 0 012 2v2" stroke="currentColor" stroke-width="2"/>
            </svg>
            ELIMINAR VIDEO
          </button>
        </div>
      </div>
      <div v-if="isLoading" class="loading-indicator">
        Cargando más videos...
      </div>
    </div>

    <div v-else class="no-videos">
      <div class="no-videos-icon">
        <svg width="80" height="80" viewBox="0 0 24 24" fill="none">
          <path d="M23 7l-7 5 7 5V7z" stroke="currentColor" stroke-width="2"/>
          <rect x="1" y="5" width="15" height="14" rx="2" stroke="currentColor" stroke-width="2"/>
        </svg>
      </div>
      <p>No hay videos disponibles</p>
      <span>Sube tu primer video para comenzar</span>
    </div>

    <div v-if="showConfirm" class="confirm-overlay" @click="closeConfirmModal">
      <div class="confirm-box" @click.stop>
        <div class="confirm-header">
          <h3>Confirmar eliminación</h3>
        </div>
        <div class="confirm-content">
          <p>¿Estás seguro de que deseas eliminar este video?</p>
          <div class="video-preview-small">
            <strong>{{ videos.find(v => v.id === videoIdToDelete)?.descripcion || 'Sin descripción' }}</strong>
          </div>
        </div>
        <div class="confirm-buttons">
          <button class="cancel-btn" @click="closeConfirmModal">Cancelar</button>
          <button class="delete-confirm-btn" @click="deleteVideo">Eliminar</button>
        </div>
      </div>
    </div>

    <div v-if="showVideoModal" class="video-modal-overlay" @click="closeVideoModal">
      <div class="video-modal" @click.stop>
        <div class="close-btn-fixed-container">
          <button class="close-btn-fixed" @click="closeVideoModal">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
              <path d="M18 6L6 18M6 6l12 12" stroke="currentColor" stroke-width="2"/>
            </svg>
          </button>
        </div>
        
        <div class="modal-video-container">
          <video 
            v-if="selectedVideo"
            :src="selectedVideo.url" 
            controls 
            controlsList="nodownload"
            autoplay
            class="modal-video"
          />
        </div>
        
        <div class="modal-info" v-if="selectedVideo">
          <div class="modal-stats">
            <div class="modal-likes">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" class="like-icon">
                <path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z" fill="currentColor"/>
              </svg>
              <span class="modal-likes-count">{{ formatNumber(selectedVideo.likes) }}</span>
              <span class="modal-likes-label">LIKES</span>
            </div>
            <div class="modal-date">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" class="date-icon">
                <rect x="3" y="4" width="18" height="18" rx="2" ry="2" stroke="currentColor" stroke-width="2"/>
                <line x1="16" y1="2" x2="16" y2="6" stroke="currentColor" stroke-width="2"/>
                <line x1="8" y1="2" x2="8" y2="6" stroke="currentColor" stroke-width="2"/>
                <line x1="3" y1="10" x2="21" y2="10" stroke="currentColor" stroke-width="2"/>
              </svg>
              <span class="modal-fecha">{{ formatearFechaColombia(selectedVideo.fecha) }}</span>
            </div>
          </div>
          <div class="modal-description">
            <p>{{ selectedVideo.descripcion }}</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { useUsuarios } from "@/stores/usuario";
import { watch, onMounted, ref, onBeforeUnmount } from "vue";
import axios from "axios";

export default {
  setup() {
    const videos = ref([]);
    const showConfirm = ref(false);
    const videoIdToDelete = ref(null);
    const showVideoModal = ref(false);
    const selectedVideo = ref(null);
    const movistore = useUsuarios();

    const skip = ref(0);
    const limit = 10;
    const isLoading = ref(false);
    const hasMoreVideos = ref(true);

    const getUrlvideo = (path) => path?.startsWith("http") ? path : `http://127.0.0.1:8000/${path}`;

    const formatearFechaColombia = (fechaISO) => {
      const fecha = new Date(fechaISO);
      return fecha.toLocaleString("es-CO", {
        timeZone: "America/Bogota",
        day: "2-digit",
        month: "2-digit",
        year: "numeric",
        hour: "2-digit",
        minute: "2-digit",
      });
    };

    const formatDuration = (seconds) => {
      const minutes = Math.floor(seconds / 60);
      const remainingSeconds = Math.floor(seconds % 60);
      return `${minutes}:${remainingSeconds.toString().padStart(2, '0')}`;
    };

    const formatNumber = (num) => {
      if (num >= 1000000) {
        return (num / 1000000).toFixed(1) + 'M';
      } else if (num >= 1000) {
        return (num / 1000).toFixed(1) + 'K';
      }
      return num.toString();
    };

    const cargarVideos = async () => {
      if (!hasMoreVideos.value || isLoading.value) {
        return;
      }
      isLoading.value = true;
      const documento = movistore.usuario.documento;
      if (!documento) {
        console.error("❌ No hay un documento de usuario disponible.");
        isLoading.value = false;
        return;
      }
      try {
        const response = await axios.get(`http://127.0.0.1:8000/listarvideosdef/${documento}?skip=${skip.value}&limit=${limit}`);
        const newVideos = response.data.map(video => ({
          id: video.id,
          url: getUrlvideo(video.url ?? "default.mp4"),
          descripcion: video.description?.trim() || "Sin descripción",
          likes: Number(video.likes) || 0,
          fecha: video.fecha || "Sin fecha",
          expandido: false,
          duration: null,
        }));
        
        videos.value = [...videos.value, ...newVideos];
        skip.value += newVideos.length;

        if (newVideos.length < limit) {
          hasMoreVideos.value = false;
        }

      } catch (error) {
        console.error("❌ Error al cargar los videos:", error.response?.data || error);
        if (error.response?.status === 404) {
            hasMoreVideos.value = false; 
        }
      } finally {
        isLoading.value = false;
      }
    };

    const handleScroll = () => {
      const isAtBottom = window.innerHeight + window.scrollY >= document.body.offsetHeight - 100;
      if (isAtBottom && !isLoading.value && hasMoreVideos.value) {
        cargarVideos();
      }
    };
    
    const handleMouseEnter = (video) => {
      const videoElement = document.querySelector(`[data-video-id="${video.id}"]`);
      if (videoElement) {
        videoElement.currentTime = 0;
        videoElement.play().catch(() => {});
      }
    };
    
    const handleMouseLeave = (video) => {
      const videoElement = document.querySelector(`[data-video-id="${video.id}"]`);
      if (videoElement) {
        videoElement.pause();
        videoElement.currentTime = 0;
      }
    };
    
    const onVideoLoaded = (video, event) => {
      video.duration = event.target.duration;
    };
    
    const openVideoModal = (video) => {
      selectedVideo.value = video;
      showVideoModal.value = true;
      document.body.style.overflow = 'hidden';
    };

    const closeVideoModal = () => {
      showVideoModal.value = false;
      selectedVideo.value = null;
      document.body.style.overflow = 'auto';
    };

    const toggleDescripcion = (video) => {
      video.expandido = !video.expandido;
    };

    const obtenerResumen = (texto, maxLetras = 50) => {
      if (texto.length <= maxLetras) return texto;
      return texto.slice(0, maxLetras) + "...";
    };

    const confirmDelete = (id) => {
      videoIdToDelete.value = id;
      showConfirm.value = true;
    };

    const closeConfirmModal = () => {
      showConfirm.value = false;
      videoIdToDelete.value = null;
    };

    const deleteVideo = async () => {
      if (!videoIdToDelete.value) {
        console.error("🚨 Error: No hay un ID válido para eliminar.");
        return;
      }

      try {
        await axios.delete(`http://127.0.0.1:8000/eliminarvideo/${videoIdToDelete.value}`);
        videos.value = videos.value.filter(v => v.id !== videoIdToDelete.value);
        console.log("✅ Video eliminado correctamente");
      } catch (error) {
        console.error("❌ Error al eliminar el video:", error);
      }

      closeConfirmModal();
    };

    onMounted(() => {
      cargarVideos();
      window.addEventListener('scroll', handleScroll);
    });

    onBeforeUnmount(() => {
      window.removeEventListener('scroll', handleScroll);
    });

    watch(() => movistore.usuario?.documento, (nuevoDocumento) => {
      if (nuevoDocumento) {
        videos.value = [];
        skip.value = 0;
        hasMoreVideos.value = true;
        cargarVideos();
      }
    }, { immediate: true });

    return {
      videos,
      showConfirm,
      videoIdToDelete,
      showVideoModal,
      selectedVideo,
      isLoading,
      hasMoreVideos,
      confirmDelete,
      toggleDescripcion,
      obtenerResumen,
      deleteVideo,
      formatearFechaColombia,
      formatDuration,
      formatNumber,
      handleMouseEnter,
      handleMouseLeave,
      onVideoLoaded,
      openVideoModal,
      closeVideoModal,
      closeConfirmModal,
    };
  },
};
</script>

<style scoped>
/*
  Base Styles (Mobile-First)
  Estas reglas se aplican primero a todos los dispositivos.
*/
.global {
  padding: 15px;
  background: linear-gradient(135deg, #0f0f0f 0%, #1a1a1a 50%, #000000 100%);
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.contenedor-titulo {
  text-align: center;
  margin: 20px 0 40px 0;
  width: 100%;
}

.titulo {
  color: #ffffff;
  font-size: 1.5rem;
  font-family: 'Playfair Display', 'Georgia', serif;
  font-weight: 700;
  padding: 0.8rem 2rem;
  background: linear-gradient(135deg, #1a1a1a 0%, #2a2a2a 50%, #1a1a1a 100%);
  border: 3px solid transparent;
  border-image: linear-gradient(45deg, #d4af37, #ffd700, #d4af37) 1;
  border-radius: 15px;
  text-shadow: 0 0 10px rgba(212, 175, 55, 0.5);
  box-shadow: 
    0 4px 16px rgba(0, 0, 0, 0.3),
    inset 0 1px 0 rgba(255, 255, 255, 0.1);
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
  max-width: 90%;
  margin: 0 auto;
}

.titulo::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(212, 175, 55, 0.2), transparent);
  transition: left 0.5s ease;
}

.titulo:hover::before {
  left: 100%;
}

.titulo:hover {
  transform: translateY(-5px);
  box-shadow: 
    0 8px 20px rgba(0, 0, 0, 0.4),
    0 0 20px rgba(212, 175, 55, 0.3);
}

.video-container {
  display: grid;
  grid-template-columns: 1fr;
  gap: 20px;
  width: 100%;
  padding: 15px;
  background: rgba(26, 26, 26, 0.3);
  border-radius: 20px;
  border: 1px solid rgba(212, 175, 55, 0.2);
  backdrop-filter: blur(10px);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}

.video-card {
  background: linear-gradient(145deg, #1a1a1a, #0f0f0f);
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 
    0 5px 15px rgba(0, 0, 0, 0.4),
    0 1px 0 rgba(255, 255, 255, 0.1);
  transition: all 0.3s ease;
  border: 1px solid rgba(68, 68, 68, 0.3);
  position: relative;
}

.video-card:hover {
  transform: translateY(-5px);
  box-shadow: 
    0 10px 25px rgba(0, 0, 0, 0.5),
    0 0 20px rgba(212, 175, 55, 0.2);
  border-color: rgba(212, 175, 55, 0.5);
}

.video-wrapper {
  position: relative;
  cursor: pointer;
  overflow: hidden;
  width: 100%;
  /* AHORA SOLO UN ASPECT-RATIO PARA AMBOS */
  aspect-ratio: 16 / 9;
  background-color: black;
}

.video-preview {
  width: 100%;
  height: 100%;
  object-fit: contain;
  transition: transform 0.3s ease;
}

.video-card:hover .video-preview {
  transform: scale(1.03);
}

.video-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(
    to bottom,
    transparent 0%,
    rgba(0, 0, 0, 0.3) 70%,
    rgba(0, 0, 0, 0.8) 100%
  );
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 1; 
  transition: opacity 0.3s ease;
}

@media (hover: hover) {
  .video-overlay {
    opacity: 0; 
  }
  .video-card:hover .video-overlay {
    opacity: 1; 
  }
}

.play-icon {
  color: #d4af37;
  filter: drop-shadow(0 4px 8px rgba(0, 0, 0, 0.5));
  transition: transform 0.3s ease;
  width: 40px;
  height: 40px;
}

.video-card:hover .play-icon {
  transform: scale(1.1);
}

.video-duration {
  position: absolute;
  bottom: 10px;
  right: 10px;
  background: rgba(0, 0, 0, 0.8);
  color: white;
  padding: 4px 8px;
  border-radius: 6px;
  font-size: 0.8rem;
  font-weight: bold;
}

.video-info {
  padding: 15px;
  flex-grow: 1;
}

.video-title {
  margin-bottom: 8px;
}

.video-title h3 {
  color: #ffffff;
  font-size: 1rem;
  font-weight: 700;
  margin: 0;
  line-height: 1.3;
  text-shadow: 0 1px 3px rgba(0, 0, 0, 0.5);
}

.video-description {
  margin-bottom: 15px;
}

.description-text {
  color: #cccccc;
  font-size: 0.8rem;
  line-height: 1.5;
  margin: 0;
  cursor: pointer;
  transition: color 0.3s ease;
}

.description-text:hover {
  color: #ffffff;
}

.toggle-text {
  color: #d4af37;
  font-weight: bold;
  text-shadow: 0 0 10px rgba(212, 175, 55, 0.5);
}

.video-stats {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.likes-container {
  display: flex;
  justify-content: center;
}

.likes {
  display: flex;
  align-items: center;
  gap: 8px;
  background: linear-gradient(135deg, #d4af37 0%, #ffd700 50%, #d4af37 100%);
  color: #000000;
  padding: 10px 15px;
  border-radius: 20px;
  font-weight: 900;
  box-shadow: 
    0 4px 15px rgba(212, 175, 55, 0.4),
    inset 0 1px 0 rgba(255, 255, 255, 0.3);
  border: 2px solid rgba(255, 255, 255, 0.1);
  transition: all 0.3s ease;
}

.likes:hover {
  transform: translateY(-2px);
  box-shadow: 
    0 6px 20px rgba(212, 175, 55, 0.6),
    0 0 20px rgba(212, 175, 55, 0.3);
}

.like-icon {
  color: #ff4757;
  filter: drop-shadow(0 2px 4px rgba(0, 0, 0, 0.3));
  width: 20px;
  height: 20px;
}

.likes-count {
  font-size: 1rem;
}

.likes-label {
  font-size: 0.65rem;
  letter-spacing: 1px;
}

.video-metadata {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  padding: 0 5px;
  font-size: 0.75rem;
}

.fecha-container, .video-duration-info {
  display: flex;
  align-items: center;
  gap: 5px;
  color: #999999;
  font-size: 0.8rem;
}

.date-icon, .duration-icon {
  color: #666666;
  width: 16px;
  height: 16px;
}

.fecha {
  font-weight: 500;
}

.duration {
  font-weight: 600;
  color: #cccccc;
}

.video-actions {
  padding: 0 15px 15px 15px;
  opacity: 1; 
  transform: translateY(0);
  transition: all 0.3s ease;
}

@media (hover: hover) {
  .video-actions {
    opacity: 0;
    transform: translateY(20px);
  }
  .video-card:hover .video-actions {
    opacity: 1;
    transform: translateY(0);
  }
}

.delete-btn {
  background: linear-gradient(135deg, #ff4757 0%, #ff3838 50%, #ff2e2e 100%);
  color: white;
  border: none;
  padding: 12px 20px;
  border-radius: 10px;
  font-weight: 900;
  font-size: 0.8rem;
  letter-spacing: 1px;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 10px;
  width: 100%;
  justify-content: center;
  text-transform: uppercase;
  box-shadow: 
    0 4px 15px rgba(255, 71, 87, 0.3),
    inset 0 1px 0 rgba(255, 255, 255, 0.2);
  border: 2px solid transparent;
  position: relative;
  overflow: hidden;
}

.delete-btn::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
  transition: left 0.5s ease;
}

.delete-btn:hover::before {
  left: 100%;
}

.delete-btn:hover {
  background: linear-gradient(135deg, #ff3838 0%, #ff2e2e 50%, #e55656 100%);
  transform: translateY(-2px);
  box-shadow: 
    0 6px 20px rgba(255, 71, 87, 0.5),
    0 0 15px rgba(255, 71, 87, 0.3);
  border-color: rgba(255, 255, 255, 0.3);
}

.delete-btn:active {
  transform: translateY(-1px);
}

.no-videos {
  text-align: center;
  color: #999;
  margin-top: 50px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 15px;
}

.no-videos-icon {
  color: #666;
  opacity: 0.5;
}

.no-videos p {
  font-size: 1.2rem;
  color: #ccc;
  margin: 0;
}

.no-videos span {
  font-size: 0.9rem;
  color: #999;
}

/* Modal styles */
.confirm-overlay, .video-modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.8);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  backdrop-filter: blur(5px);
}

.confirm-box {
  background: linear-gradient(145deg, #2a2a2a, #1a1a1a);
  border-radius: 20px;
  padding: 20px;
  max-width: 350px;
  width: 90%;
  border: 1px solid rgba(212, 175, 55, 0.3);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
}

.confirm-header h3 {
  color: #d4af37;
  margin: 0 0 15px 0;
  font-size: 1.2rem;
}

.confirm-content p {
  color: #e0e0e0;
  margin-bottom: 10px;
  font-size: 0.9rem;
}

.video-preview-small {
  background: rgba(0, 0, 0, 0.3);
  padding: 8px;
  border-radius: 6px;
  margin-bottom: 15px;
}

.video-preview-small strong {
  color: #ffd700;
  font-size: 0.9rem;
}

.confirm-buttons {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.cancel-btn {
  width: 100%;
  padding: 10px 20px;
  border-radius: 8px;
  font-size: 0.9rem;
  background: linear-gradient(135deg, #555, #444);
  color: white;
  border: none;
  cursor: pointer;
  transition: all 0.3s ease;
}

.cancel-btn:hover {
  background: linear-gradient(135deg, #666, #555);
  transform: translateY(-2px);
}

.delete-confirm-btn {
  background: linear-gradient(135deg, #ff6b6b 0%, #ff4141 50%, #ff1717 100%);
  color: white;
  border: none;
  padding: 12px 24px;
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(.25,.8,.25,1);
  box-shadow: 0 3px 5px rgba(0, 0, 0, 0.2);
  position: relative;
  overflow: hidden;
  font-weight: 700;
  letter-spacing: 0.8px;
  width: 100%;
}

.delete-confirm-btn::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: rgba(255, 255, 255, 0.2);
  transition: left 0.4s ease-in-out;
}

.delete-confirm-btn:hover::before {
  left: 100%;
}

.delete-confirm-btn:hover {
  transform: scale(1.05);
  box-shadow: 0 5px 10px rgba(0, 0, 0, 0.3);
}

.delete-confirm-btn:active {
  transform: scale(0.95);
  box-shadow: 0 2px 3px rgba(0, 0, 0, 0.2);
}

.video-modal {
  background: linear-gradient(145deg, #1a1a1a, #0f0f0f);
  border-radius: 20px;
  width: 95%;
  max-width: 1000px;
  max-height: 95vh;
  overflow-y: auto;
  border: 1px solid rgba(212, 175, 55, 0.3);
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
  position: relative; /* Agregamos position: relative para el contenedor del modal */
}

/* NUEVO CONTENEDOR PARA EL BOTÓN DE CERRAR FIJO */
.close-btn-fixed-container {
  position: fixed; /* CAMBIADO: Se usa fixed para que el botón esté siempre visible en la pantalla */
  top: 10px;
  right: 10px;
  z-index: 10;
}

/* NUEVO BOTÓN DE CERRAR FIJO */
.close-btn-fixed {
  background: rgba(0, 0, 0, 0.5);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: white;
  cursor: pointer;
  padding: 8px;
  border-radius: 50%;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
  backdrop-filter: blur(5px);
}

.close-btn-fixed:hover {
  background: rgba(0, 0, 0, 0.7);
  color: #d4af37;
  border-color: #d4af37;
  transform: scale(1.1);
}

/* OCULTAMOS EL VIEJO BOTÓN DE CERRAR */
.modal-header {
  display: none;
}

.modal-video-container {
  position: relative;
  width: 100%;
  background: #000;
  display: flex;
  align-items: center;
  justify-content: center;
  height: auto;
}

.modal-video {
  width: 100%;
  max-height: 70vh;
  object-fit: contain;
}

.modal-info {
  padding: 20px;
}

.modal-stats {
  display: flex;
  flex-direction: column;
  gap: 15px;
  align-items: flex-start;
  margin-bottom: 20px;
  padding: 15px;
  background: rgba(26, 26, 26, 0.5);
  border-radius: 10px;
  border: 1px solid rgba(212, 175, 55, 0.2);
}

.modal-likes {
  display: flex;
  align-items: center;
  gap: 10px;
  background: linear-gradient(135deg, #d4af37 0%, #ffd700 50%, #d4af37 100%);
  color: #000000;
  padding: 12px 20px;
  border-radius: 25px;
  font-weight: 900;
  box-shadow: 
    0 4px 15px rgba(212, 175, 55, 0.4),
    inset 0 1px 0 rgba(255, 255, 255, 0.3);
}

.modal-likes .like-icon {
  width: 24px;
  height: 24px;
}

.modal-likes-count {
  font-size: 1.2rem;
}

.modal-likes-label {
  font-size: 0.7rem;
}

.modal-date {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #cccccc;
  font-size: 0.9rem;
  font-weight: 500;
}

.modal-date .date-icon {
  width: 20px;
  height: 20px;
}

.modal-fecha {
  font-weight: 600;
}

.modal-description {
  color: #e0e0e0;
  line-height: 1.5;
  font-size: 0.9rem;
}

/*
  Media Queries para dispositivos más grandes (Tablets, Desktops, TVs)
  -----------------------------------------------------------------
  Mantenemos las media queries que mejoran el diseño general, 
  pero no las que afectan el comportamiento del video en sí.
*/
@media (min-width: 768px) {
  .titulo {
    font-size: 2.5rem;
    padding: 1rem 3rem;
  }
  
  .video-container {
    grid-template-columns: repeat(2, 1fr);
    gap: 30px;
    padding: 40px;
  }

  .video-card:hover {
    transform: translateY(-10px);
  }

  .video-card:hover .video-preview {
    transform: scale(1.05);
  }

  .play-icon {
    width: 60px;
    height: 60px;
  }

  .video-info {
    padding: 20px;
  }

  .video-title h3 {
    font-size: 1.1rem;
  }

  .description-text {
    font-size: 0.9rem;
  }

  .likes {
    padding: 12px 20px;
    gap: 10px;
  }

  .like-icon {
    width: 24px;
    height: 24px;
  }

  .likes-count {
    font-size: 1.2rem;
  }

  .likes-label {
    font-size: 0.75rem;
  }

  .fecha-container, .video-duration-info {
    font-size: 0.85rem;
    gap: 8px;
  }

  .date-icon, .duration-icon {
    width: 20px;
    height: 20px;
  }

  .delete-btn {
    padding: 15px 25px;
    font-size: 0.9rem;
  }
  
  .confirm-box {
    max-width: 400px;
    padding: 30px;
  }

  .confirm-buttons {
    flex-direction: row;
    justify-content: flex-end;
  }

  .cancel-btn, .delete-confirm-btn {
    width: auto;
  }
  
  .video-modal {
    width: 90%;
  }

  .modal-header {
    display: none;
  }
  
  .modal-header h3 {
    font-size: 1.3rem;
  }
  
  .modal-video {
    max-height: 60vh;
  }

  .modal-info {
    padding: 30px;
  }

  .modal-stats {
    flex-direction: row;
    align-items: center;
  }

  .modal-likes {
    padding: 15px 25px;
    gap: 12px;
  }
  
  .modal-likes .like-icon {
    width: 28px;
    height: 28px;
  }

  .modal-likes-count {
    font-size: 1.4rem;
  }

  .modal-likes-label {
    font-size: 0.8rem;
  }

  .modal-date {
    font-size: 1rem;
    gap: 10px;
  }

  .modal-date .date-icon {
    width: 24px;
    height: 24px;
  }

  .modal-description {
    font-size: 1rem;
  }
}

@media (min-width: 1400px) {
  .video-container {
    grid-template-columns: repeat(3, 1fr);
    max-width: 1400px;
  }
}
</style>