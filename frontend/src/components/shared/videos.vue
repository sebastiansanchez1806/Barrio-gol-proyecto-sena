<template>
  <header>
    <div class="d-none d-md-block">
      <Headerapp />
    </div>
    <div class="d-block d-md-none">
      <headermobile />
    </div>
  </header>

  <div class="app-container">
    <button class="upload-video-button-plus d-none d-md-flex" @click="subirVideo">
      <span>+</span>
    </button>

<<<<<<< HEAD:Frond-end/Barrio/src/components/videos.vue
    <button class="upload-video-button-mobile d-block d-md-none" @click="subirVideo">
      <span>+</span>
    </button>

    <div
      class="video-feed"
      v-if="!store.loading && store.videosurls.length > 0"
      @wheel="handleScroll"
      @touchstart="handleTouchStart"
      @touchend="handleTouchEnd"
    >
      <transition-group :name="transitionDirection" tag="div" class="video-list">
        <div
          v-for="(video, index) in store.videosurls"
          :key="video.id"
          class="video-container"
          :class="{ 'is-current': store.currentIndex === index }"
          v-show="store.currentIndex === index"
        >
          <video
            ref="videoPlayer"
            :src="'http://127.0.0.1:8000/' + video.url"
            class="video"
            :autoplay="store.currentIndex === index"
            loop
            muted
            playsinline
            @click="togglePlayPause(index)"
            @loadeddata="handleVideoLoaded(index)"
          ></video>

          <div class="info-right-corner">
            <button class="report-button" @click="abrirModal(video.id)">
              <span class="report-icon">🚩</span>
            </button>
          </div>

          <div class="overlay-info">
            <div class="info-left">
              <img
                :src="getProfilePic(video.uploaderProfilePic)"
                alt="Profile"
                class="profile-pic-large"
              />
              <div class="text-info">
                <button class="botom_mal" @click="verPerfil(video.documento)">
                  <h3 class="uploader-name">@{{ video.uploaderName }}</h3>
                </button>
                <p class="descripcion2">
                  {{ truncatedDescription(video.description) }}
                  <span
                    v-if="isLongDescription(video.description)"
                    @click.stop="abrirDescripcionModal(video.description)"
                    class="ver-mas"
                  >
                    Ver más
                  </span>
                </p>
              </div>
            </div>

            <div class="info-right">
              <button
                @click="likeVideo(index)"
                class="like-button-modern"
                :class="{ 'zoom-in': video.liked_by_user }"
              >
                <span class="fire-icon" :class="{ 'fire-active': video.liked_by_user }">🔥</span>
                <span class="like-count">{{ video.likes }}</span>
              </button>
            </div>
          </div>
        </div>
      </transition-group>

      <div class="video-navigation-side d-none d-md-flex">
        <button class="arriba" @click="previousVideo" :disabled="store.currentIndex === 0">
          ⬆
        </button>
        <button
          class="arriba"
          @click="nextVideo"
          :disabled="store.currentIndex === store.videosurls.length - 1 && !store.hasMore"
        >
          ⬇
        </button>
      </div>
    </div>

    <div v-if="store.loading || store.videosurls.length === 0" class="loading-screen">
      <p>Cargando videos...</p>
=======
        <div v-for="(video, index) in videosurls" :key="video.url" class="video-container"
          v-show="currentIndex === index">
          <video ref="videoPlayer" :src="getUrlvideo(video.url)" class="video" :autoplay="currentIndex === index" loop
            muted @click="togglePlayPause(index)"></video>

          <!-- Overlay de info -->
          <div class="overlay-info">
            <div class="info-left">
              <img :src="getProfilePic(video.uploaderProfilePic)" alt="Profile" class="profile-pic-large" />
              <div class="text-info">
                <h3 class="uploader-name">@{{ video.uploaderName }}</h3>
                <p class="descripcion2">{{ video.description }}</p>
              </div>
            </div>

            <div class="info-right">
              <button @click="likeVideo(index)" class="like-button-modern" :class="{
                'is-active': video.likes
              }">
                <i class="pi pi-thumbs-up" style="color: white; font-size: 1.5rem;"></i>
              </button>
              {{ video.likes }}
            </div>
          </div>
        </div>

      </transition-group>
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/shared/videos.vue
    </div>

    <transition name="modal">
      <div v-if="modalAbierto" class="modal-overlay" @click.self="cerrarModal">
        <div class="report-modal">
          <div class="modal-header">
            <span class="report-icon-large">🚫</span>
            <h2 class="modal-title">Reportar Video</h2>
          </div>

          <div class="report-form">
            <label class="form-label">Motivo del reporte:</label>
            <select v-model="motivoSeleccionado" class="form-select">
              <option value="">Seleccione un motivo...</option>
              <option
                v-for="(opcion, index) in opcionesReporte"
                :key="index"
                :value="opcion"
              >
                {{ opcion }}
              </option>
            </select>

            <transition name="fade">
              <div v-if="motivoSeleccionado" class="form-group">
                <label class="form-label">Descripción:</label>
                <textarea
                  v-model="descripcion"
                  placeholder="Explica qué sucedió..."
                  class="form-textarea"
                ></textarea>
              </div>
            </transition>
          </div>

          <div class="modal-actions">
            <button @click="cerrarModal" class="btn-cancel">Cancelar</button>
            <button
              @click="confirmarEnvio"
              class="btn-submit"
              :disabled="!motivoSeleccionado || !descripcion"
            >
              Enviar Reporte
            </button>
          </div>
        </div>
      </div>
    </transition>

    <transition name="modal">
      <div v-if="descripcionModalAbierto" class="modal-overlay" @click.self="cerrarDescripcionModal">
        <div class="descripcion-modal-content">
          <h2 class="modal-title-desc">Descripción Completa</h2>
          <p class="descripcion-completa">{{ descripcionModalTexto }}</p>
          <button class="btn-close-modal" @click="cerrarDescripcionModal">Cerrar</button>
        </div>
      </div>
    </transition>
  </div>
</template>

<script>
<<<<<<< HEAD:Frond-end/Barrio/src/components/videos.vue
import Headerapp from "./Headerapp.vue";
import headermobile from "./headermobile.vue";
=======
import axios from "axios";
import Headerapp from "../layout/Headerapp.vue";
import headermobile from "../layout/headermobile.vue";
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/shared/videos.vue
import { useUsuarios } from "@/stores/usuario";
import { useVideoFeed } from "@/stores/videoFeed";
import Swal from "sweetalert2";

export default {
  props: ["id"],
  components: {
    Headerapp,
    headermobile,
  },
  setup() {
    const store = useVideoFeed();
    return { store };
  },
  data() {
    return {
<<<<<<< HEAD:Frond-end/Barrio/src/components/videos.vue
      charLimit: 50,
      modalAbierto: false,
      motivoSeleccionado: "",
      descripcion: "",
      opcionesReporte: [
        "Contenido sexual o desnudos",
        "Violencia extrema o sangrienta",
        "Incitación al odio o discriminación",
        "Spam o contenido engañoso",
        "Derechos de autor o contenido robado",
        "Acoso o intimidación",
        "Suplantación de identidad",
        "Información falsa o peligrosa",
        "Otro",
      ],
      descripcionModalAbierto: false,
      descripcionModalTexto: "",
      touchStartY: 0,
      transitionDirection: "slide-up",
      currentVideoId: null,
=======
      videosurls: [],
      currentIndex: 0,
      likedVideos: {},
      likedIndex: null

>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/shared/videos.vue
    };
  },
  computed: {
    currentVideo() {
      return this.store.videosurls[this.store.currentIndex] || null;
    },
  },
  watch: {
    "$route.params.id"(newId, oldId) {
      if (!newId && oldId) {
        this.store.resetFeedState();
        this.store.loadVideos();
      } else if (newId) {
        const videoIndex = this.store.videosurls.findIndex((video) => video.id == newId);
        if (videoIndex !== -1) {
          this.store.setCurrentIndex(videoIndex);
        } else {
          this.store.loadVideoById(newId);
        }
      }
    },
    "store.currentIndex"(newIndex, oldIndex) {
      if (newIndex !== oldIndex) {
        this.$nextTick(() => {
          this.pauseOtherVideos(oldIndex);
          this.playCurrentVideo();
        });
      }
    },
  },
  async mounted() {
    document.body.style.background = "#000000";
    if (this.$route.params.id) {
      await this.store.loadVideoById(this.$route.params.id);
    } else {
      await this.store.loadVideos();
    }
    // Añadido: Esperar a que los videos se carguen y luego reproducir el primero
    this.$nextTick(() => {
      this.waitForFirstVideoAndPlay();
    });
    window.addEventListener("keydown", this.handleKeyDown);
  },
  unmounted() {
    document.body.style.background = "";
    window.removeEventListener("keydown", this.handleKeyDown);
  },
  methods: {
    handleScroll(event) {
      if (this.store.loading || this.modalAbierto || this.descripcionModalAbierto) return;
      if (window.innerWidth >= 768) {
        event.deltaY > 0 ? this.nextVideo() : this.previousVideo();
      }
    },
    handleTouchStart(e) {
      if (this.modalAbierto || this.descripcionModalAbierto) return;
      this.touchStartY = e.touches[0].clientY;
    },
    handleTouchEnd(e) {
      if (this.modalAbierto || this.descripcionModalAbierto) return;
      const endY = e.changedTouches[0].clientY;
      const deltaY = this.touchStartY - endY;

      const threshold = 50; // Umbral para detectar el deslizamiento

      if (Math.abs(deltaY) > threshold) {
        if (deltaY > 0) {
          this.nextVideo();
        } else {
          this.previousVideo();
        }
      }
    },
    handleKeyDown(event) {
      if (this.modalAbierto || this.descripcionModalAbierto) {
        return;
      }
      if (event.key === "ArrowDown") {
        this.nextVideo();
      } else if (event.key === "ArrowUp") {
        this.previousVideo();
      }
    },
    verPerfil(documento) {
      this.$router.push(`/perfiles/${documento}`);
    },
    subirVideo() {
      this.$router.push("/subirvideo");
    },
    async nextVideo() {
      if (this.store.loading) return;

      if (this.store.currentIndex < this.store.videosurls.length - 1) {
        this.transitionDirection = "slide-up";
        const newIndex = this.store.currentIndex + 1;
        this.store.setCurrentIndex(newIndex);
        this.updateUrlWithVideoId(this.store.videosurls[newIndex].id);
      } else if (this.store.hasMore) {
        const newSkip = this.store.videosurls.length;
        await this.store.loadVideos(newSkip);
        
        if (this.store.videosurls.length > newSkip) {
            this.transitionDirection = "slide-up";
            this.store.setCurrentIndex(newSkip);
            this.updateUrlWithVideoId(this.store.videosurls[newSkip].id);
        }
      }
    },
    previousVideo() {
      if (this.store.loading) return;

      if (this.store.currentIndex > 0) {
        this.transitionDirection = "slide-down";
        const newIndex = this.store.currentIndex - 1;
        this.store.setCurrentIndex(newIndex);
        this.updateUrlWithVideoId(this.store.videosurls[newIndex].id);
      }
    },
    updateUrlWithVideoId(videoId) {
      if (this.$route.params.id !== videoId.toString()) {
        this.$router.replace({ name: "one_video", params: { id: videoId.toString() } });
      }
    },
    handleVideoLoaded(index) {
      // Esta función ahora solo es un marcador. La lógica principal se maneja en playCurrentVideo.
      if (index === this.store.currentIndex) {
        this.playCurrentVideo();
      }
    },
    async waitForFirstVideoAndPlay() {
      // Espera un pequeño tiempo para que el DOM se actualice y la referencia esté disponible
      await this.$nextTick();
      const firstVideo = this.$refs.videoPlayer && this.$refs.videoPlayer[0];
      if (firstVideo) {
        // Usa un evento de video para garantizar que la metadata esté cargada
        firstVideo.addEventListener('loadedmetadata', async () => {
          try {
            firstVideo.muted = true;
            firstVideo.currentTime = 0;
            await firstVideo.play();
          } catch (e) {
            console.error("Error al reproducir el primer video:", e);
          }
        }, { once: true }); // El evento se dispara una sola vez
        // En caso de que el video ya esté cargado, intentamos reproducirlo directamente
        if (firstVideo.readyState >= 2) {
            this.playCurrentVideo();
        }
      }
    },
    async playCurrentVideo() {
      const video = this.$refs.videoPlayer && this.$refs.videoPlayer[this.store.currentIndex];
      if (video) {
        try {
          // Asegurarse de que el video esté silenciado para autoplay
          video.muted = true;
          video.currentTime = 0;
          await video.play();
        } catch (e) {
          console.error("Error al reproducir el video:", e);
        }
      }
    },
    pauseOtherVideos(oldIndex) {
      if (this.$refs.videoPlayer && this.$refs.videoPlayer[oldIndex]) {
        const video = this.$refs.videoPlayer[oldIndex];
        video.pause();
        video.currentTime = 0;
      }
    },
    togglePlayPause(index) {
      const video = this.$refs.videoPlayer[index];
<<<<<<< HEAD:Frond-end/Barrio/src/components/videos.vue
      if (video) {
        video.paused ? video.play() : video.pause();
=======
      if (video) video.paused ? video.play() : video.pause();
      this.pauseOthers(index);
    },
    async likeVideo(index) {
      const store = useUsuarios();
      const video = this.videosurls[index];
      if (!store.usuario.documento) return;
      this.likedIndex = index

      try {
        this.likedVideos = {
          ...this.likedVideos,
          [video.id]: !this.likedVideos[video.id],
        };

        await axios.post(`http://127.0.0.1:8000/likes/${video.id}/${store.usuario.documento}`);
        const res = await axios.get(`http://127.0.0.1:8000/like/${video.id}`);
        this.videosurls[index].likes = res.data.likes;

        localStorage.setItem("likedVideos", JSON.stringify(this.likedVideos));
      } catch (err) {
        console.error("Error al dar/quitar like:", err);
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/shared/videos.vue
      }
      this.pauseOtherVideos(index);
    },

    likeVideo(index) {
      this.store.likeVideo(index);
    },

    getProfilePic(path) {
      return path.startsWith("http") ? path : `http://127.0.0.1:8000/${path}`;
    },
    isLongDescription(description) {
      return description && description.length > this.charLimit;
    },
    truncatedDescription(description) {
      return this.isLongDescription(description)
        ? description.slice(0, this.charLimit) + "..."
        : description;
    },
    abrirDescripcionModal(descripcion) {
      this.descripcionModalTexto = descripcion;
      this.descripcionModalAbierto = true;
    },
    cerrarDescripcionModal() {
      this.descripcionModalAbierto = false;
      this.descripcionModalTexto = "";
    },
    abrirModal(videoId) {
      this.modalAbierto = true;
      this.currentVideoId = videoId;
    },
    cerrarModal() {
      this.modalAbierto = false;
      this.motivoSeleccionado = "";
      this.descripcion = "";
    },
    async confirmarEnvio() {
      if (!this.motivoSeleccionado || !this.descripcion) {
        Swal.fire({
          icon: "error",
          title: "Campos incompletos",
          text: "Por favor, completa todos los campos para enviar el reporte.",
          confirmButtonColor: "#e53e3e",
        });
        return;
      }
      Swal.fire({
        title: "¿Estás seguro?",
        html: `
          <p>Vas a reportar este video por el siguiente motivo:</p>
          <p><strong>Motivo:</strong> ${this.motivoSeleccionado}</p>
          <p><strong>Descripción:</strong> ${this.descripcion}</p>
          <hr style="margin: 10px 0;">
          <p style="color: red; font-weight: bold;">⚠️ Advertencia: Si haces spam en los reportes, tu cuenta puede ser suspendida.⚠️</p>
        `,
        icon: "warning",
        showCancelButton: true,
        confirmButtonColor: "#e53e3e",
        cancelButtonColor: "#aaa",
        confirmButtonText: "Sí, enviar reporte",
        cancelButtonText: "No, cancelar",
      }).then(async (result) => {
        if (result.isConfirmed) {
          const success = await this.store.enviarReporte(
            this.currentVideoId,
            this.motivoSeleccionado,
            this.descripcion
          );
          if (success) {
            this.cerrarModal();
          }
        }
      });
    },
  },
};
</script>

<style scoped>
/* Estilos generales */
.app-container {
  font-family: "Verdana", sans-serif;
  color: #ffffff;
  background: linear-gradient(to bottom, #000000, #0000006e);
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  padding: 0;
  margin: 0;
  overflow: hidden;
}

.video-feed {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  overflow: hidden;
  position: relative;
}

.video-list {
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 100%;
  height: 100%;
  position: relative;
}

.video-container {
  width: 100%;
  height: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
  background-color: #000;
  top: 0;
  left: 0;
}

/* Fix for desktop video visibility */
@media (min-width: 769px) {
  .video-container.is-current {
    z-index: 10;
    opacity: 1;
    visibility: visible;
  }
  
  .video-container:not(.is-current) {
    z-index: 1;
    opacity: 0;
    visibility: hidden;
  }
}

.video {
  width: 100%;
  height: 100%;
  object-fit: cover;
  background-color: #000;
}

/* Navegación lateral - solo visible en desktop */
.video-navigation-side {
  position: absolute;
  right: 20px;
  top: 50%;
  transform: translateY(-50%);
  display: flex;
  flex-direction: column;
  gap: 15px;
  z-index: 100;
}

.video-navigation {
  display: none;
}

button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.overlay-info {
  position: absolute;
  bottom: 20px;
  left: 15px;
  right: 15px;
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  padding: 15px;
  background: linear-gradient(to right, rgba(0, 0, 0, 0.8), transparent 90%);
  border-radius: 16px;
  z-index: 50;
}

.info-left {
  display: flex;
  align-items: center;
  gap: 12px;
  max-width: 70%;
}

.profile-pic-large {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  border: 2px solid rgb(255, 255, 255);
  box-shadow: 0 0 6px rgba(255, 255, 255, 0.5);
  flex-shrink: 0;
}

.text-info {
  color: white;
  font-family: "Segoe UI", sans-serif;
  min-width: 0;
}

.uploader-name {
  font-size: 1.1rem;
  font-weight: bold;
  color: #ffc107;
  transition: color 0.3s ease, text-shadow 0.3s ease;
  cursor: pointer;
  margin: 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.uploader-name:hover {
  color: #ffffff;
  text-shadow: 0 0 8px #ffc107;
}

.descripcion2 {
  font-size: 14px;
  margin: 4px 0 0;
  color: white;
  line-height: 1.3;
  word-break: break-word;
}

.info-right {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  flex-shrink: 0;
}

.like-button-modern {
<<<<<<< HEAD:Frond-end/Barrio/src/components/videos.vue
  background: none;
=======
  background-color: transparent;
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/shared/videos.vue
  border: none;
  border-radius: 50%;
  width: 60px;
  height: 60px;
  color: #fff;
  font-weight: bold;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  position: relative;
  transition: all 0.3s ease;
}

.like-button-modern:hover {
<<<<<<< HEAD:Frond-end/Barrio/src/components/videos.vue
=======
  box-shadow: 0 12px 25px rgba(0, 0, 0, 0.3);
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/shared/videos.vue
  transform: scale(1.1);
}

.like-button-modern.is-active {
  background-color: #0084ff;
  box-shadow: 0 4px 15px rgba(0, 123, 255, 0.4);
}

.fire-icon {
  font-size: 2.2rem;
  transition: all 0.3s ease;
}

.fire-icon:not(.fire-active) {
  filter: grayscale(100%) brightness(150%);
}

.fire-active {
  animation: fire-burst 0.5s ease-out;
}

@keyframes fire-burst {
  0% {
    transform: scale(0.8);
    filter: brightness(100%);
  }
  50% {
    transform: scale(1.3);
    filter: brightness(150%);
  }
  100% {
    transform: scale(1);
    filter: brightness(100%);
  }
}

.like-count {
  font-size: 13px;
  font-weight: bold;
  color: white;
  text-shadow: 0 0 3px black;
  margin-top: 2px;
}

.zoom-in {
  animation: zoomIn 0.4s ease;
}

@keyframes zoomIn {
  0% {
    transform: scale(1);
  }

  50% {
    transform: scale(1.3);
  }

  100% {
    transform: scale(1);
  }
}

<<<<<<< HEAD:Frond-end/Barrio/src/components/videos.vue
/* Estilos para botones de navegación desktop */
=======

.like-icon-large {
  width: 30px;
  height: 30px;
  margin-bottom: 4px;
}

.like-count {
  font-size: 14px;
  font-weight: bold;
  color: white;
  text-shadow: 0 0 3px black;
}



@media (min-width: 320px) and (max-width: 480px) {
  .app-container {

    margin-top: 40%;

    .arriba {
      display: none;
    }
  }

}

@media (min-width: 481px) and (max-width: 600px) {
  .app-container {

    margin-top: 35%;
  }

  .arriba {
    display: none;
  }

}

@media (min-width: 601px) and (max-width: 768px) {
  .app-container {
    margin-top: 30%;
  }

  .arriba {
    display: none;
  }

}

@media (min-width: 769px) and (max-width: 1024px) {
  .app-container {
    margin-top: 25%;
  }

}

@media (min-width: 1025px) and (max-width: 1440px) {
  .app-container {

    margin-top: 20%;
  }

}

@media (min-width: 1441px) and (max-width: 1920px) {
  .app-container {

    margin-top: 20%;
  }

}

@media (min-width: 1921px) and (max-width: 2560px) {
  .app-container {

    margin-top: 15%;
  }

}

@media (min-width: 2561px) and (max-width: 3840px) {
  .app-container {

    margin-top: 15%;
  }

}

@media (min-width: 3841px) and (max-width: 5120px) {
  .app-container {

    margin-top: 15%;
  }

}

@media (max-width: 768px) {
  .overlay-info {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
    padding: 8px;
  }

  .info-left {
    max-width: 100%;
    gap: 8px;
  }

  .uploader-name {
    font-size: 14px;
  }

  .descripcion2 {
    font-size: 12px;
  }

  .like-icon-large {
    width: 24px;
    height: 24px;
  }

  .like-count {
    font-size: 12px;
  }
}

>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/shared/videos.vue
.arriba {
  background: linear-gradient(145deg, #111, #222);
  border: 2px solid #ffc400;
  border-radius: 50%;
  width: 50px;
  height: 50px;
  font-size: 1.6rem;
  color: #ffc400;
  cursor: pointer;
  box-shadow: 0 6px 12px rgba(255, 196, 0, 0.3);
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 10px;
}

.arriba:hover {
  background: #000;
  color: #ffe600;
  transform: scale(1.1);
  box-shadow: 0 10px 20px rgba(255, 230, 0, 0.4);
}

.arriba:active {
  transform: scale(0.95);
  box-shadow: 0 4px 8px rgba(255, 230, 0, 0.3);
}

.arriba:disabled {
  opacity: 0.3;
  cursor: not-allowed;
  transform: none;
  box-shadow: none;
  border-color: #555;
  color: #555;
}
<<<<<<< HEAD:Frond-end/Barrio/src/components/videos.vue

.botom_mal {
  background-color: transparent;
  border: none;
  padding: 0;
}

/* Botón de subir video - solo desktop */
.upload-video-button-plus {
  position: fixed;
  top: 50%;
  left: 20px;
  transform: translateY(-50%);
  width: 60px;
  height: 60px;
  border-radius: 50%;
  background-color: #333;
  color: #fff;
  font-size: 2.5rem;
  font-weight: 300;
  border: 2px solid #fff;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
  cursor: pointer;
  display: flex;
  justify-content: center;
  align-items: center;
  transition: all 0.3s ease;
  z-index: 999;
}

.upload-video-button-plus:hover {
  background-color: #ff9900;
  border-color: #ff9900;
  color: #fff;
  transform: translateY(-50%) scale(1.1);
  box-shadow: 0 0 20px rgba(255, 153, 0, 0.5);
}

.upload-video-button-plus:active {
  transform: translateY(-50%) scale(0.9);
}

.info-right-corner {
  position: absolute;
  top: 60px;
  right: 20px;
  z-index: 60;
}

.report-button {
  background: none;
  border: none;
  cursor: pointer;
  font-size: 2rem;
  padding: 8px;
  transition: transform 0.3s ease, filter 0.3s ease;
  border-radius: 50%;
  background: rgba(0, 0, 0, 0.3);
}

.report-button:hover {
  transform: scale(1.2);
  filter: brightness(1.2);
  background: rgba(0, 0, 0, 0.5);
}

.report-icon {
  font-size: 1.8rem;
  text-shadow: 0 0 5px rgba(0, 0, 0, 0.5);
}

/* MEDIA QUERIES - RESPONSIVE DESIGN */

/* Mobile Phones - 320px to 480px */
@media (max-width: 480px) {
  .app-container {
    height: 100vh;
    padding: 0;
    margin: 0;
  }
  
  .video-feed {
    height: 100vh;
    width: 100vw;
  }
  
  .video-container {
    position: absolute; /* Usamos 'absolute' para que se superpongan */
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    /* Visibilidad controlada por transiciones */
  }
  
  .video {
    width: 100vw;
    height: 100vh;
    border-radius: 0;
    border: none;
    object-fit: cover;
  }
  
  .overlay-info {
    bottom: 80px;
    left: 20px;
    right: 20px;
    padding: 12px;
    background: linear-gradient(to right, rgba(0, 0, 0, 0.9), transparent 85%);
  }
  
  .profile-pic-large {
    width: 40px;
    height: 40px;
  }
  
  .uploader-name {
    font-size: 14px;
  }
  
  .descripcion2 {
    font-size: 12px;
  }
  
  .like-button-modern {
    width: 50px;
    height: 50px;
  }
  
  .fire-icon {
    font-size: 1.8rem;
  }
  
  .like-count {
    font-size: 11px;
  }
  
  .info-right-corner {
    top: 60px;
    right: 15px;
  }
  
  .report-button {
    font-size: 1.5rem;
    padding: 6px;
  }
  
  .report-icon {
    font-size: 1.4rem;
  }
}

/* Mobile Landscape and Small Tablets - 481px to 768px */
@media (min-width: 481px) and (max-width: 768px) {
  .app-container {
    height: 100vh;
    padding: 0;
  }
  
  .video-feed {
    height: 100vh;
    width: 100vw;
  }
  
  .video-container {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
  }
  
  .video {
    width: 100vw;
    height: 100vh;
    border-radius: 0;
    border: none;
    object-fit: cover;
  }
  
  .overlay-info {
    bottom: 60px;
    left: 25px;
    right: 25px;
    padding: 15px;
  }
  
  .profile-pic-large {
    width: 44px;
    height: 44px;
  }
  
  .uploader-name {
    font-size: 15px;
  }
  
  .descripcion2 {
    font-size: 13px;
  }
  
  .like-button-modern {
    width: 55px;
    height: 55px;
  }
  
  .fire-icon {
    font-size: 2rem;
  }
  
  .like-count {
    font-size: 12px;
  }
}

/* Tablets - 769px to 1024px */
@media (min-width: 769px) and (max-width: 1024px) {
  .app-container {
    padding: 0 10px;
  }
  
  .video {
    max-width: 90vw;
    max-height: 90vh;
    border-radius: 12px;
    border: 2px solid #999;
  }
}

/* Large Tablets and Small Desktops - 1025px to 1440px */
@media (min-width: 1025px) and (max-width: 1440px) {
  .video-feed {
    height: calc(80vh);
  }
  
  .video {
    max-height: 75vh;
    max-width: 60vw;
    aspect-ratio: 9 / 16;
    border: 2px solid #999;
    border-radius: 12px;
  }
}

/* Desktop - 1441px and above */
@media (min-width: 1441px) {
  .app-container {
    padding: 20px;
  }
  
  .video-feed {
    height: calc(85vh);
  }
  
  .video {
    max-height: 80vh;
    max-width: 50vw;
    aspect-ratio: 9 / 16;
    border: 2px solid #999;
    border-radius: 12px;
  }
}

/* Arreglar problema de visualización en PC */
@media (min-width: 769px) {
  .app-container {
    padding: 20px;
    margin-top: 0;
  }
  
  .video-feed {
    height: calc(85vh);
  }
  
  .video {
    max-height: 80vh;
    max-width: 45vw;
    aspect-ratio: 9 / 16;
    border: 2px solid #999;
    border-radius: 12px;
    object-fit: cover;
  }
}

/* Botón móvil para subir video */
.upload-video-button-mobile {
  position: fixed;
  top: 60px;
  left: 20px;
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background-color: #ff9900;
  color: #fff;
  font-size: 2rem;
  font-weight: 300;
  border: 2px solid #fff;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
  cursor: pointer;
  display: flex;
  justify-content: center;
  align-items: center;
  transition: all 0.3s ease;
  z-index: 1000;
}

.upload-video-button-mobile:hover {
  background-color: #e08800;
  transform: scale(1.1);
  box-shadow: 0 0 20px rgba(255, 153, 0, 0.5);
}

.upload-video-button-mobile:active {
  transform: scale(0.9);
}

/* Bootstrap visibility classes */
.d-none {
  display: none !important;
}

.d-block {
  display: block !important;
}

.d-flex {
  display: flex !important;
}

@media (min-width: 768px) {
  .d-md-none {
    display: none !important;
  }
  
  .d-md-block {
    display: block !important;
  }
  
  .d-md-flex {
    display: flex !important;
  }
}

/* Modal Styles */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.8);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  padding: 20px;
}

.report-modal {
  background: linear-gradient(135deg, #ffffff, #f0f0f0);
  padding: 30px;
  border-radius: 20px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25);
  width: 450px;
  max-width: 90%;
  border: 1px solid #e0e0e0;
  animation: scale-in 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94) both;
}

.modal-header {
  display: flex;
  align-items: center;
  gap: 15px;
  margin-bottom: 25px;
  border-bottom: 2px solid #f0f0f0;
  padding-bottom: 15px;
}

.report-icon-large {
  font-size: 40px;
  color: #e53e3e;
}

.modal-title {
  font-size: 28px;
  font-weight: 700;
  color: #333;
}

.report-form {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.form-label {
  font-weight: 600;
  color: #555;
  margin-bottom: 5px;
  display: block;
}

.form-select,
.form-textarea {
  width: 100%;
  padding: 12px;
  border: 1px solid #ccc;
  border-radius: 12px;
  font-size: 16px;
  transition: all 0.3s ease;
  outline: none;
  background-color: #fafafa;
  box-sizing: border-box;
}

.form-select:focus,
.form-textarea:focus {
  border-color: #e53e3e;
  box-shadow: 0 0 0 4px rgba(229, 62, 62, 0.2);
}

.form-textarea {
  min-height: 120px;
  resize: vertical;
  font-family: inherit;
}

.modal-actions {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 30px;
  gap: 15px;
}

.btn-cancel,
.btn-submit {
  padding: 12px 24px;
  border: none;
  border-radius: 25px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
  flex: 1;
}

.btn-cancel {
  background-color: #e0e0e0;
  color: #555;
}

.btn-cancel:hover {
  background-color: #d0d0d0;
  transform: translateY(-2px);
  box-shadow: 0 6px 15px rgba(0, 0, 0, 0.15);
}

.btn-submit {
  background-color: #e53e3e;
  color: #fff;
}

.btn-submit:hover {
  background-color: #c53030;
  transform: translateY(-2px);
  box-shadow: 0 6px 15px rgba(229, 62, 62, 0.25);
}

.btn-submit:disabled {
  background-color: #fca5a5;
  cursor: not-allowed;
  transform: none;
  box-shadow: none;
  opacity: 0.8;
}

/* Modal de descripción */
.descripcion-modal-content {
  background-color: #222;
  padding: 30px;
  border-radius: 12px;
  box-shadow: 0 10px 20px rgba(0, 0, 0, 0.4);
  width: 80%;
  max-width: 600px;
  max-height: 80vh;
  overflow-y: auto;
  text-align: left;
  position: relative;
  color: #fff;
  border: 1px solid #444;
}

.modal-title-desc {
  font-size: 24px;
  font-weight: bold;
  color: #ff9900;
  margin-bottom: 20px;
  border-bottom: 2px solid #ff9900;
  padding-bottom: 10px;
}

.descripcion-completa {
  white-space: pre-wrap;
  font-size: 16px;
  line-height: 1.6;
  color: #eee;
}

.btn-close-modal {
  background-color: #ff9900;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 20px;
  cursor: pointer;
  margin-top: 20px;
  font-weight: bold;
  transition: background-color 0.3s ease, transform 0.2s ease;
}

.btn-close-modal:hover {
  background-color: #e08c00;
  transform: translateY(-2px);
}

.ver-mas {
  color: #ff9900;
  cursor: pointer;
  font-weight: bold;
  text-decoration: underline;
}

.ver-mas:hover {
  color: #ffa500;
}

/* Animations */
@keyframes scale-in {
  0% {
    transform: scale(0.9);
    opacity: 0;
  }
  100% {
    transform: scale(1);
    opacity: 1;
  }
}

@keyframes fade-in {
  0% {
    opacity: 0;
    transform: translateY(-10px);
  }
  100% {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 🚀 Transiciones para el efecto de ascensor 🚀 */
.slide-up-enter-active,
.slide-up-leave-active,
.slide-down-enter-active,
.slide-down-leave-active {
  transition: all 0.3s ease;
  position: absolute;
  width: 100%;
  height: 100%;
}

/* Transición para subir (next video) */
.slide-up-enter-from {
  transform: translateY(100%);
  z-index: 10;
}
.slide-up-leave-to {
  transform: translateY(-100%);
  z-index: 1;
}

/* Transición para bajar (previous video) */
.slide-down-enter-from {
  transform: translateY(-100%);
  z-index: 10;
}
.slide-down-leave-to {
  transform: translateY(100%);
  z-index: 1;
}

.modal-enter-active,
.modal-leave-active {
  transition: all 0.3s ease;
}

.modal-enter-from,
.modal-leave-to {
  opacity: 0;
  transform: scale(0.9);
}

.fade-enter-active,
.fade-leave-active {
  transition: all 0.3s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}

/* Mobile Modal Adjustments */
@media (max-width: 480px) {
  .modal-overlay {
    padding: 10px;
  }
  
  .report-modal {
    width: 95%;
    padding: 20px;
  }
  
  .modal-title {
    font-size: 22px;
  }
  
  .report-icon-large {
    font-size: 30px;
  }
  
  .modal-actions {
    flex-direction: column;
    gap: 10px;
  }
  
  .btn-cancel,
  .btn-submit {
    width: 100%;
    padding: 15px;
  }
  
  .descripcion-modal-content {
    width: 95%;
    padding: 20px;
    max-height: 70vh;
  }
  
  .modal-title-desc {
    font-size: 20px;
  }
  
  .descripcion-completa {
    font-size: 14px;
  }
}

/* Loading screen styles */
.loading-screen {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
  background-color: #000;
  z-index: 10;
  color: #fff;
  font-size: 20px;
}
</style>
=======
</style>
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/shared/videos.vue
