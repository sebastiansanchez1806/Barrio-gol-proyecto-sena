// src/stores/videoFeed.js
import { defineStore } from "pinia";
import axios from "axios";
import { useUsuarios } from "./usuario";
import Swal from "sweetalert2";

export const useVideoFeed = defineStore("videoFeed", {
  state: () => ({
    videosurls: [],
    loading: false,
    currentIndex: 0,
    hasMore: true,
    pageSize: 10,
  }),
  actions: {
    async loadVideos(skip = 0) {
      if (this.loading) {
        return;
      }
      this.loading = true;
      const usuarioStore = useUsuarios();
      const documentoUsuario = usuarioStore.usuario.documento;

      if (!documentoUsuario) {
        console.error("No se puede cargar videos: Usuario no autenticado.");
        this.loading = false;
        return;
      }

      try {
        const response = await axios.get(
          `http://127.0.0.1:8000/listarvideos?skip=${skip}&limit=${this.pageSize}&usuario_documento=${documentoUsuario}`
        );

        const newVideos = response.data;
        this.hasMore = newVideos.length === this.pageSize;

        if (skip === 0) {
          this.videosurls = newVideos;
        } else {
          this.videosurls = [...this.videosurls, ...newVideos];
        }
      } catch (error) {
        console.error("Error al cargar los videos:", error);
      } finally {
        this.loading = false;
      }
    },

    async loadVideoById(videoId) {
      this.loading = true;
      const usuarioStore = useUsuarios();
      const documentoUsuario = usuarioStore.usuario.documento;
      try {
        const response = await axios.get(
          `http://127.0.0.1:8000/videos/${videoId}?usuario_documento=${documentoUsuario}`
        );
        this.videosurls = [response.data];
        this.currentIndex = 0;
        this.hasMore = false;
      } catch (error) {
        console.error("Error al cargar el video:", error);
      } finally {
        this.loading = false;
      }
    },

    setCurrentIndex(newIndex) {
      this.currentIndex = newIndex;
    },

    // NUEVA ACCIÓN para resetear el estado del feed
    resetFeedState() {
      this.videosurls = [];
      this.currentIndex = 0;
      this.hasMore = true;
    },

    async likeVideo(index) {
      const usuarioStore = useUsuarios();
      const video = this.videosurls[index];
      if (!usuarioStore.usuario.documento) {
        Swal.fire({
          icon: "error",
          title: "Error de autenticación",
          text: "Debes iniciar sesión para dar like.",
        });
        return;
      }
      try {
        const res = await axios.post(
          `http://127.0.0.1:8000/likes/${video.id}/${usuarioStore.usuario.documento}`
        );
        video.likes = res.data.likes;
        video.liked_by_user = !video.liked_by_user;
      } catch (err) {
        console.error("Error al dar/quitar like:", err);
        Swal.fire({
          icon: "error",
          title: "Error",
          text: "Hubo un problema al procesar tu like. Por favor, intenta de nuevo.",
        });
      }
    },

    async enviarReporte(videoId, motivo, descripcion) {
      const usuarioStore = useUsuarios();
      const documentoUsuario = usuarioStore.usuario.documento;
      if (!documentoUsuario) {
        Swal.fire({
          icon: "error",
          title: "Error de autenticación",
          text: "Usuario no autenticado. Por favor, inicia sesión.",
          confirmButtonColor: "#e53e3e",
        });
        return false;
      }
      const reporteData = {
        motivo: motivo,
        descripcion: descripcion,
        usuario_documento: documentoUsuario,
      };
      try {
        await axios.post(
          `http://127.0.0.1:8000/reportar_video/${videoId}`,
          reporteData
        );
        Swal.fire({
          icon: "success",
          title: "Reporte enviado",
          text: "Tu reporte ha sido enviado correctamente.",
          confirmButtonColor: "#3085d6",
        });
        return true;
      } catch (error) {
        Swal.fire({
          icon: "error",
          title: "Error al enviar",
          text: "Hubo un problema al enviar tu reporte. Por favor, intenta de nuevo.",
          confirmButtonColor: "#e53e3e",
        });
        return false;
      }
    },
  },
});