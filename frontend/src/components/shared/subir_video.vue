<template>
  <header>
    <div class="d-none d-md-block">
        <headerapp></headerapp>
    </div>
    <div class="d-block d-md-none">
      <headermobile></headermobile>
    </div>
  
  </header>
  <router-link to="/videos" class="volver">
    <button class="volver-button">Volver</button>
  </router-link>

  <div class="video-upload-container">
    <h1 class="title">¡Sube Aquí Tu Video!</h1>

    <div v-if="mensaje" class="message" :class="{'error': mensaje.includes('error'), 'success': mensaje.includes('correctamente')}">
      {{ mensaje }}
    </div>

    <form @submit.prevent="subirVideo" class="upload-form">
      <div class="file-input-wrapper">
        <input class="select-video-input" type="file" accept="video/*" @change="seleccionarVideo" ref="videoInput" id="video-upload" />
        <label for="video-upload" class="custom-file-upload">
          <i class="fas fa-video"></i> Seleccionar Video
        </label>
      </div>

      <input
        class="description-input"
        type="text"
        v-model="descripcion"
        placeholder="Añade una descripción al video..."
      />

      <div v-if="videoUrl" class="video-preview-wrapper">
        <video controls :src="videoUrl" class="video-player"></video>
        <div class="video-actions">
          <button @click="resetVideo" type="button" class="action-button reset-button">Cambiar Video</button>
        </div>
      </div>

      <button
        type="submit"
        :disabled="subiendo || (progreso > 0 && progreso < 100) || !videoSeleccionado || videoDuration > 40"
        class="submit-button"
      >
        <span v-if="!subiendo && progreso === 0">Subir Video</span>
        <span v-else-if="subiendo || (progreso > 0 && progreso < 100)">Subiendo... {{ progreso }}%</span>
      </button>
    </form>

    <div v-if="progreso > 0 && progreso < 100" class="progress-bar-container">
      <div class="progress-bar-external">
        <div class="progress-bar-internal" :style="{ width: progreso + '%' }"></div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import axios from "axios";
import { useUsuarios } from "@/stores/usuario";
<<<<<<< HEAD:Frond-end/Barrio/src/components/subir_video.vue
import { useRouter } from "vue-router";
import Swal from "sweetalert2";

const progreso = ref(0);
=======
import { useRouter } from "vue-router"; // Importar useRouter
import Headerapp from "../layout/Headerapp.vue";
import headermobile from "../layout/headermobile.vue";
// Store de usuario
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/shared/subir_video.vue
const usuarioStore = useUsuarios();
const router = useRouter();
const videoSeleccionado = ref(null);
const videoUrl = ref(null);
const mensaje = ref("");
const correo_usuario = ref(usuarioStore.usuario.correo);
const descripcion = ref("");
const subiendo = ref(false);
const videoDuration = ref(0);
const videoInput = ref(null);

const seleccionarVideo = (event) => {
  const file = event.target.files[0];
  if (file) {
    if (!file.type.startsWith('video/')) {
      mensaje.value = "Por favor selecciona un archivo de video válido.";
      resetVideo();
      return;
    }

    const tempUrl = URL.createObjectURL(file);
    const videoElement = document.createElement('video');
    videoElement.src = tempUrl;
    videoElement.preload = 'metadata';

    videoElement.onloadedmetadata = () => {
      videoDuration.value = videoElement.duration;
      if (videoDuration.value > 40) {
        Swal.fire({
          icon: "error",
          title: "¡Video demasiado largo!",
          text: `El video debe durar menos de 40 segundos. Tu video dura ${Math.round(videoDuration.value)} segundos.`,
          background: "#1a1a1a",
          color: "#fff",
          confirmButtonColor: "#FFD700",
          customClass: {
            popup: 'swal-popup-custom',
            title: 'swal-title-custom',
            confirmButton: 'swal-button-custom'
          }
        });
        resetVideo();
        return;
      }
      videoSeleccionado.value = file;
      videoUrl.value = tempUrl;
      mensaje.value = "";
    };
    videoElement.onerror = () => {
      mensaje.value = "❌ Error al cargar el video. Intenta con otro archivo.";
      resetVideo();
    };
  } else {
    resetVideo();
    mensaje.value = "Por favor selecciona un video.";
  }
};

const resetVideo = () => {
  videoSeleccionado.value = null;
  if (videoUrl.value) {
    URL.revokeObjectURL(videoUrl.value);
  }
  videoUrl.value = null;
  videoDuration.value = 0;
  mensaje.value = "";
  if (videoInput.value) {
    videoInput.value.value = '';
  }
};

const subirVideo = async () => {
  if (!videoSeleccionado.value) {
    mensaje.value = "❌ Por favor selecciona un video.";
    return;
  }
  
  if (videoDuration.value > 40) {
    mensaje.value = "❌ El video debe durar menos de 40 segundos.";
    return;
  }

  if (!descripcion.value.trim()) {
    mensaje.value = "❌ Por favor ingresa una descripción.";
    return;
  }

  subiendo.value = true;
  progreso.value = 0;

  const formData = new FormData();
  formData.append("video", videoSeleccionado.value);
  formData.append("correo", correo_usuario.value);
  formData.append("descripcion", descripcion.value);

  try {
    await axios.post("http://localhost:8000/subirvideo", formData, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
      onUploadProgress: (progressEvent) => {
        if (progressEvent.total) {
          let currentProgress = Math.round((progressEvent.loaded * 100) / progressEvent.total);
          if (currentProgress > progreso.value) {
            progreso.value = currentProgress;
          }
        }
      },
    });

    Swal.fire({
      icon: "success",
      title: "¡Video subido!",
      text: "Tu video se ha subido correctamente.",
      background: "#1a1a1a",
      color: "#fff",
      confirmButtonColor: "#FFD700",
      timer: 3000,
      timerProgressBar: true,
      customClass: {
        popup: 'swal-popup-custom',
        title: 'swal-title-custom',
        confirmButton: 'swal-button-custom'
      }
    });

    resetVideo();
    descripcion.value = "";
    progreso.value = 0;
    mensaje.value = "";

    setTimeout(() => {
      router.push("/videos");
    }, 2000);
  } catch (error) {
    console.error("Error al subir el video:", error);
    mensaje.value = "❌ Ocurrió un error al subir el video: " + (error.response?.data?.message || error.message || "Error de red.");
    Swal.fire({
      icon: "error",
      title: "Error al subir",
      text: "No pudimos subir tu video. Inténtalo de nuevo.",
      background: "#1a1a1a",
      color: "#fff",
      confirmButtonColor: "#FFD700",
      customClass: {
        popup: 'swal-popup-custom',
        title: 'swal-title-custom',
        confirmButton: 'swal-button-custom'
      }
    });
  } finally {
    subiendo.value = false;
  }
};
</script>

<style scoped>
/* -------------------------------------- */
/* ESTILOS PRINCIPALES (MOBILE-FIRST) */
/* -------------------------------------- */

/* Contenedor principal */
.video-upload-container {
  background: linear-gradient(135deg, rgba(30, 30, 30, 0.9), rgba(10, 10, 10, 0.8));
  border-radius: 16px;
  padding: 1.5rem; /* Padding para móviles */
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4);
  width: 95%;
  max-width: 600px;
  text-align: center;
  backdrop-filter: blur(10px);
  display: flex;
  flex-direction: column;
  gap: 25px;
  box-sizing: border-box;
  color: #f0f0f0;
  max-height: 80vh;
  overflow-y: auto;
  font-family: 'Poppins', sans-serif;
  border: 1px solid rgba(255, 215, 0, 0.2);

  /* Centrado absoluto */
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
}

/* Título */
.title {
  font-size: 1.8rem;
  color: #FFD700;
  margin-bottom: 25px;
  font-weight: 700;
  letter-spacing: 1.5px;
  text-shadow: 0px 0px 10px rgba(255, 215, 0, 0.3);
}

/* Mensajes de feedback */
.message {
  padding: 15px;
  border-radius: 10px;
  font-weight: 600;
  margin-bottom: 20px;
  animation: fadeIn 0.5s ease-out;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
}
.message.error {
  background-color: #ffe0e0;
  color: #cc0000;
  border: 1px solid #ff9999;
}
.message.success {
  background-color: #e0ffe0;
  color: #008000;
  border: 1px solid #99ff99;
}
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(-10px); }
  to { opacity: 1; transform: translateY(0); }
}

/* Formulario */
.upload-form {
  display: flex;
  flex-direction: column;
  gap: 25px;
  width: 100%;
  align-items: center;
}

/* Input de archivo personalizado */
.file-input-wrapper {
  position: relative;
  width: 100%;
}
.select-video-input {
  opacity: 0;
  position: absolute;
  z-index: -1;
  width: 0.1px;
  height: 0.1px;
  overflow: hidden;
}
.custom-file-upload {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 12px 20px;
  background-color: #333;
  color: #FFD700;
  border: 2px solid #FFD700;
  border-radius: 10px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 600;
  transition: all 0.3s ease;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
  width: 100%;
  box-sizing: border-box;
}
.custom-file-upload i {
  margin-right: 10px;
  font-size: 1.2rem;
}
.custom-file-upload:hover {
  background-color: #FFD700;
  color: #1a1a1a;
  transform: translateY(-3px);
  box-shadow: 0 8px 20px rgba(255, 215, 0, 0.3);
}

/* Input de descripción */
.description-input {
  padding: 12px 20px;
  border-radius: 10px;
  border: 2px solid #555;
  background-color: #2a2a2a;
  font-size: 1rem;
  width: 100%;
  box-sizing: border-box;
  color: #f0f0f0;
  font-family: 'Roboto', sans-serif;
  transition: all 0.3s ease;
}
.description-input::placeholder {
  color: #888;
  font-style: italic;
}
.description-input:focus {
  border-color: #FFD700;
  box-shadow: 0 0 15px rgba(255, 215, 0, 0.5);
  outline: none;
  background-color: #3a3a3a;
}

/* Previsualización del video */
.video-preview-wrapper {
  width: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 15px;
  background-color: #222;
  padding: 20px;
  border-radius: 12px;
  box-shadow: inset 0 0 10px rgba(0, 0, 0, 0.3);
}
.video-player {
  max-width: 100%;
  max-height: 300px;
  width: 100%;
  object-fit: contain;
  border-radius: 10px;
  border: 1px solid #444;
}

.video-actions {
  display: flex;
  flex-direction: column;
  gap: 10px;
  width: 100%;
  justify-content: center;
}

.action-button {
  padding: 12px 20px;
  border-radius: 8px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  border: none;
  width: 100%;
  min-width: unset;
}
.reset-button {
  background-color: #555;
  color: #fff;
}
.reset-button:hover {
  background-color: #777;
  transform: translateY(-2px);
}

/* Botón de subir video */
.submit-button {
  padding: 12px 25px;
  background: linear-gradient(45deg, #FFD700, #DAA520);
  color: #1a1a1a;
  border: none;
  border-radius: 10px;
  cursor: pointer;
  font-size: 1.1rem;
  font-weight: 700;
  transition: all 0.3s ease;
  width: 100%;
  box-shadow: 0 8px 20px rgba(255, 215, 0, 0.4);
  text-transform: uppercase;
  letter-spacing: 1px;
}
.submit-button:hover:not(:disabled) {
  transform: translateY(-5px);
  box-shadow: 0 12px 25px rgba(255, 215, 0, 0.6);
  background: linear-gradient(45deg, #f0c040, #c7921a);
}
.submit-button:disabled {
  background: #444;
  color: #999;
  cursor: not-allowed;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.3);
  transform: none;
}

/* Barra de progreso */
.progress-bar-container {
  margin-top: 25px;
  width: 100%;
}
.progress-bar-external {
  width: 100%;
  background-color: #333;
  height: 15px;
  border-radius: 10px;
  overflow: hidden;
  border: 1px solid #555;
  box-shadow: inset 0 2px 5px rgba(0, 0, 0, 0.3);
}
.progress-bar-internal {
  height: 100%;
  background-color: #FFD700;
  width: 0%;
  border-radius: 10px 0 0 10px;
  transition: width 0.4s ease-out;
  box-shadow: 0 0 8px rgba(255, 215, 0, 0.5);
}

/* Botón de volver */
.volver {
  position: fixed;
  top: 20px;
  left: 20px;
  z-index: 1000;
}
.volver-button {
  padding: 10px 15px;
  background-color: rgba(50, 50, 50, 0.7);
  color: #fff;
  border: 1px solid #777;
  border-radius: 8px;
  font-size: 0.9rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  backdrop-filter: blur(5px);
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
}
.volver-button:hover {
  background-color: rgba(70, 70, 70, 0.9);
  transform: scale(1.05);
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.4);
}

/* SweetAlert2 custom styles */
.swal-popup-custom {
  border-radius: 15px !important;
  background-color: #222 !important;
  color: #f0f0f0 !important;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5) !important;
}
.swal-title-custom {
  font-family: 'Poppins', sans-serif !important;
  font-size: 2em !important;
  font-weight: 700 !important;
  color: #FFD700 !important;
  text-shadow: 0px 0px 8px rgba(255, 215, 0, 0.4) !important;
}
.swal-html-container {
  font-family: 'Roboto', sans-serif !important;
  font-size: 1.1em !important;
  color: #ccc !important;
}
.swal-button-custom {
  background-color: #FFD700 !important;
  color: #1a1a1a !important;
  border: none !important;
  font-size: 1.1em !important;
  font-weight: 600 !important;
  border-radius: 8px !important;
  padding: 12px 25px !important;
  transition: all 0.3s ease !important;
  box-shadow: 0 4px 10px rgba(255, 215, 0, 0.3) !important;
}
.swal-button-custom:hover {
  background-color: #f0c040 !important;
  transform: translateY(-2px) !important;
  box-shadow: 0 6px 15px rgba(255, 215, 0, 0.5) !important;
}

/* -------------------------------------- */
/* MEDIA QUERIES (PARA PANTALLAS MÁS GRANDES) */
/* -------------------------------------- */
@media (min-width: 768px) {
  .video-upload-container {
    padding: 3rem;
  }
  
  .title {
    font-size: 2.8rem;
  }
  
  .custom-file-upload {
    padding: 15px 30px;
    font-size: 1.1rem;
  }
  
  .custom-file-upload i {
    font-size: 1.3rem;
  }
  
  .description-input {
    padding: 15px 20px;
    font-size: 1.1rem;
  }
  
  .video-player {
    max-height: 350px;
  }
  
  .video-actions {
    flex-direction: row;
    gap: 15px;
  }
  
  .action-button {
    width: auto;
    min-width: 150px;
  }
  
  .submit-button {
    width: 80%;
    font-size: 1.2rem;
    padding: 15px 30px;
  }
  
  .volver {
    top: 30px;
    left: 30px;
  }
  
  .volver-button {
    padding: 12px 25px;
    font-size: 1rem;
  }
}
</style>