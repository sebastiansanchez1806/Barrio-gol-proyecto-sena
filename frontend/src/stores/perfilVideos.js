// src/stores/perfilVideos.js
import { defineStore } from "pinia";
import axios from "axios";
import { useUsuarios } from "./usuario";

export const usePerfilVideos = defineStore("perfilVideos", {
  state: () => ({
    videosurls: [],
    loading: false,
    hasMore: true,
    currentIndex: 0,
    currentPage: 0,
    pageSize: 5,
    usuarioDocumento: null,
    initialLoadComplete: false, // NUEVO: Flag para controlar la carga inicial
  }),

  actions: {
    /**
     * Carga inicial de videos del usuario. Busca el video específico y lo pone primero.
     * @param {string} usuarioDocumento - El documento del usuario.
     * @param {string} videoId - El ID del video inicial.
     */
    async loadVideosByUserId(usuarioDocumento, videoId = null) {
      // Si ya estamos en el mismo perfil, solo actualizamos el índice
      if (this.usuarioDocumento === usuarioDocumento && this.videosurls.length > 0) {
        if (videoId) {
          const initialIndex = this.videosurls.findIndex(v => v.id == videoId);
          if (initialIndex !== -1) {
            this.currentIndex = initialIndex;
          }
        }
        return;
      }

      // NUEVO: Primero establecemos loading = true para evitar mostrar mensajes incorrectos
      this.loading = true;
      this.initialLoadComplete = false;
      
      // Luego reseteamos el estado
      this.resetFeedState();
      this.usuarioDocumento = usuarioDocumento;
      
      // Mantenemos loading = true durante todo el proceso
      this.loading = true;

      try {
        await this.loadMoreVideos();

        if (videoId) {
          const initialIndex = this.videosurls.findIndex(v => v.id == videoId);
          if (initialIndex !== -1) {
            this.currentIndex = initialIndex;
          }
        }
        
        // NUEVO: Marcar que la carga inicial está completa
        this.initialLoadComplete = true;
        
      } catch (error) {
        console.error("Error al cargar videos del usuario:", error);
        this.initialLoadComplete = true; // Marcar como completo incluso con error
      } finally {
        this.loading = false;
      }
    },

    /**
     * Carga más videos del usuario actual de forma paginada.
     */
    async loadMoreVideos() {
      if (this.loading || !this.hasMore || !this.usuarioDocumento) return;

      // Solo mostrar loading para cargas adicionales, no para la inicial
      const isInitialLoad = this.videosurls.length === 0;
      if (!isInitialLoad) {
        this.loading = true;
      }

      try {
        const usuarioStore = useUsuarios();
        const documentoViewer = usuarioStore.usuario?.documento;

        const response = await axios.get(
          `http://127.0.0.1:8000/listarvideosdeusuario`,
          {
            params: {
              usuario_documento: this.usuarioDocumento,
              skip: this.currentPage * this.pageSize,
              limit: this.pageSize,
              usuario_documento_viewer: documentoViewer
            }
          }
        );

        const newVideos = response.data;
        if (newVideos.length > 0) {
          this.videosurls.push(...newVideos);
          this.currentPage++;
          this.hasMore = newVideos.length === this.pageSize;
        } else {
          this.hasMore = false;
        }
      } catch (error) {
        console.error("Error al cargar más videos:", error);
        this.hasMore = false;
      } finally {
        if (!isInitialLoad) {
          this.loading = false;
        }
      }
    },

    /**
     * Navega al siguiente video. Si está cerca del final, carga más.
     */
    async nextVideo() {
      if (this.currentIndex < this.videosurls.length - 1) {
        this.currentIndex++;
      }
      
      // Cargar más videos si faltan menos de 2 para el final
      if (this.currentIndex >= this.videosurls.length - 2 && this.hasMore && !this.loading) {
        await this.loadMoreVideos();
      }
    },

    /**
     * Navega al video anterior.
     */
    previousVideo() {
      if (this.currentIndex > 0) {
        this.currentIndex--;
      }
    },

    /**
     * Reinicia el estado del store para cargar un nuevo perfil o feed.
     */
    resetFeedState() {
      this.videosurls = [];
      this.hasMore = true;
      this.currentIndex = 0;
      this.currentPage = 0;
      this.usuarioDocumento = null;
      this.initialLoadComplete = false;
      // NO reseteamos loading aquí porque ya lo controlamos en loadVideosByUserId
    },

    /**
     * Envia un "me gusta" al servidor.
     * @param {number} index - El índice del video en la lista.
     */
    async likeVideo(index) {
      const video = this.videosurls[index];
      if (!video) return;
      const usuarioStore = useUsuarios();
      const documentoViewer = usuarioStore.usuario.documento;
      const url = video.liked_by_user
        ? "http://127.0.0.1:8000/quitarlike"
        : "http://127.0.0.1:8000/darme_gusta_video";
      try {
        await axios.post(url, {
          documento_usuario: documentoViewer,
          id_video: video.id,
        });
        video.liked_by_user ? video.likes-- : video.likes++;
        video.liked_by_user = !video.liked_by_user;
      } catch (error) {
        console.error("Error al dar o quitar like:", error);
      }
    },

    /**
     * Envia un reporte de video al servidor.
     * @param {number} videoId - El ID del video.
     * @param {string} motivo - El motivo del reporte.
     * @param {string} descripcion - La descripción del reporte.
     * @param {string} documento - El documento del usuario que reporta.
     */
    async enviarReporte(videoId, motivo, descripcion, documento) {
      try {
        await axios.post("http://127.0.0.1:8000/enviar_reporte", {
          id_video: videoId,
          documento_usuario: documento,
          motivo: motivo,
          descripcion: descripcion,
        });
        return true;
      } catch (error) {
        console.error("Error al enviar el reporte:", error);
        return false;
      }
    },
  },
});