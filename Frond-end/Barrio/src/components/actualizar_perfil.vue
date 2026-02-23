<template>


  <div class="main-container">
    <section v-if="mostrar" class="profile-settings-card">
      <div class="go-back-link">
        <router-link to="/Perfil">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none"
            stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M15 18l-6-6 6-6" />
          </svg>
          <span>Volver al perfil</span>
        </router-link>
        
      </div>
      <br>
      <br>
      <h1 class="card-title">Configuración de Perfil ⚙️</h1>
      <div class="button-grid">
        <button @click="changeView('foto')" class="action-button">
          Foto de Perfil
        </button>
        <button @click="changeView('nombre')" class="action-button">
          Nombre
        </button>
        <button @click="changeView('ciudad')" class="action-button">
          Ciudad
        </button>
        <button @click="changeView('descripcion')" class="action-button">
          Descripción
        </button>
        <button @click="changeView('posicion')" class="action-button">
          Posición de juego
        </button>
      </div>

      <hr class="divider" />

      <h2 class="card-subtitle">Seguridad y Ayuda 🔐</h2>
      <div class="button-grid">
        <button @click="cambiar_correo" class="action-button">
          Centro de seguridad
        </button>
        <button @click="cambiar_correo2" class="action-button">Ayuda</button>
      </div>

      <button @click="confirmLogout" class="logout-button">
        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none"
          stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4" />
          <polyline points="16 17 21 12 16 7" />
          <line x1="21" y1="12" x2="9" y2="12" />
        </svg>
        Cerrar Sesión
      </button>
    </section>

    <section v-if="foto" class="form-card">
      <button @click="volver" class="back-button">
        <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none"
          stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M19 12H5M12 19l-7-7 7-7" />
        </svg>
        <span>Volver</span>
      </button>
      <br>
      <br>
      <h1 class="card-title">Actualizar Foto de Perfil</h1>
      <form @submit.prevent="actualizarFoto" class="form-fields">
        <label for="file-upload" class="upload-label">
          <input id="file-upload" type="file" @change="onFileChange" accept="image/*" class="hidden-file" />
          <div class="upload-area">
            <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none"
              stroke="currentColor" stroke-width="1" stroke-linecap="round" stroke-linejoin="round">
              <rect x="3" y="3" width="18" height="18" rx="2" />
              <circle cx="8.5" cy="8.5" r="1.5" />
              <polyline points="21 15 16 10 5 21" />
            </svg>
            <span>Click para seleccionar imagen</span>
          </div>
        </label>
        <div v-if="imagenPreview" class="image-preview-container">
          <img :src="imagenPreview" alt="Vista previa" class="preview-image" />
        </div>
        <button type="submit" class="submit-button">Actualizar Foto</button>
      </form>
    </section>

    <section v-if="nombre" class="form-card">
      <button @click="volver" class="back-button">
        <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none"
          stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M19 12H5M12 19l-7-7 7-7" />
        </svg>
        <span>Volver</span>
      </button>
      <br>
      <br>
      <h1 class="card-title">Actualizar Nombre</h1>
      <form @submit.prevent="actualizarNombre" class="form-fields">
        <label for="new-name-input">Nuevo Nombre:</label>
        <input id="new-name-input" v-model="nuevoNombre" type="text" placeholder="Escribe tu nuevo nombre"
          class="input-field" />
        <button type="submit" class="submit-button">Actualizar Nombre</button>
      </form>
    </section>

    <section v-if="ciudad" class="form-card">
      <button @click="volver" class="back-button">
        <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none"
          stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M19 12H5M12 19l-7-7 7-7" />
        </svg>
        <span>Volver</span>
      </button>
      <br>
      <br>
      <h1 class="card-title">Actualizar Ciudad</h1>
      <form @submit.prevent="actualizarCiudad" class="form-fields">
        <label for="new-city-input">Nueva Ciudad:</label>
        <input id="new-city-input" v-model="nuevaCiudad" type="text" placeholder="Escribe tu nueva ciudad"
          class="input-field" />
        <button type="submit" class="submit-button">Actualizar Ciudad</button>
      </form>
    </section>

    <section v-if="posicion" class="form-card">
      <button @click="volver" class="back-button">
        <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none"
          stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M19 12H5M12 19l-7-7 7-7" />
        </svg>
        <span>Volver</span>
      </button>
      <br>
      <br>
      <h1 class="card-title">Actualizar Posición</h1>
      <form @submit.prevent="actualizarPosicion" class="form-fields">
        <label for="new-position-input">Nueva Posición:</label>
        <input id="new-position-input" v-model="nuevaPosicion" type="text" placeholder="Ej: Delantero, Central"
          class="input-field" maxlength="40" />
        <button type="submit" class="submit-button">Actualizar Posición</button>
      </form>
    </section>

    <section v-if="descripcion" class="form-card">
      <button @click="volver" class="back-button">
        <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none"
          stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M19 12H5M12 19l-7-7 7-7" />
        </svg>
        <span>Volver</span>
      </button>
      <br>
      <br>
      <h1 class="card-title">Actualizar Descripción</h1>
      <form @submit.prevent="actualizarDescripcion" class="form-fields">
        <label for="new-description-input">Nueva Descripción:</label>
        <textarea id="new-description-input" v-model="nuevaDescripcion" placeholder="Describe tu perfil..."
          class="input-field textarea-field" maxlength="100"></textarea>
        <button type="submit" class="submit-button">
          Actualizar Descripción
        </button>
      </form>
    </section>
  </div>
</template>

<script setup>
import { ref } from "vue";
import axios from "axios";
import Swal from 'sweetalert2';

import headermobile from "@/components/headermobile.vue";
import { useUsuarios } from "@/stores/usuario";
import { useRouter } from 'vue-router';

const router = useRouter();
const movistore = useUsuarios();

const mostrar = ref(true);
const foto = ref(false);
const nombre = ref(false);
const ciudad = ref(false);
const posicion = ref(false);
const descripcion = ref(false);

const nuevaPosicion = ref("");
const imagenPreview = ref(null);
const nuevoNombre = ref("");
const nuevaCiudad = ref("");
const nuevaDescripcion = ref("");
const archivoSeleccionado = ref(null);

const changeView = (type) => {
  mostrar.value = false;
  foto.value = false;
  nombre.value = false;
  ciudad.value = false;
  posicion.value = false;
  descripcion.value = false;

  switch (type) {
    case 'foto':
      foto.value = true;
      break;
    case 'nombre':
      nombre.value = true;
      break;
    case 'ciudad':
      ciudad.value = true;
      break;
    case 'descripcion':
      descripcion.value = true;
      break;
    case 'posicion':
      posicion.value = true;
      break;
  }
};

const volver = () => {
  mostrar.value = true;
  foto.value = false;
  nombre.value = false;
  ciudad.value = false;
  posicion.value = false;
  descripcion.value = false;
  imagenPreview.value = null;
  archivoSeleccionado.value = null;
};

const onFileChange = (e) => {
  const archivo = e.target.files[0];
  archivoSeleccionado.value = archivo;
  if (archivo) {
    imagenPreview.value = URL.createObjectURL(archivo);
  } else {
    imagenPreview.value = null;
  }
};

const actualizarFoto = async () => {
  Swal.fire({
    title: '¿Estás seguro?',
    text: 'Se actualizará tu foto de perfil.',
    icon: 'question',
    showCancelButton: true,
    confirmButtonColor: '#ffc107',
    cancelButtonColor: '#333333',
    confirmButtonText: 'Sí, actualizar',
    cancelButtonText: 'Cancelar'
  }).then(async (result) => {
    if (result.isConfirmed) {
      const correo = movistore.usuario?.correo;
      if (!correo) {
        Swal.fire({ icon: "error", title: "Error", text: "Usuario no encontrado." });
        return;
      }
      if (!archivoSeleccionado.value) {
        Swal.fire({ icon: "warning", title: "Advertencia", text: "Por favor, selecciona una imagen." });
        return;
      }
      const formData = new FormData();
      formData.append('file', archivoSeleccionado.value);
      try {
        const response = await axios.put(`http://127.0.0.1:8000/usuario/actualizar-foto?correo=${correo}`, formData);
        if (response.status === 200) {
          Swal.fire({ icon: 'success', title: '¡Foto actualizada!', text: response.data.message });
          movistore.usuario.fileInput = response.data.ruta;
          volver();
        }
      } catch (error) {
        Swal.fire({ icon: "error", title: "Error", text: error.response?.data?.detail || "Hubo un error al actualizar la foto." });
      }
    }
  });
};

const actualizarNombre = async () => {
  Swal.fire({
    title: '¿Estás seguro?',
    text: 'Se actualizará tu nombre de usuario.',
    icon: 'question',
    showCancelButton: true,
    confirmButtonColor: '#ffc107',
    cancelButtonColor: '#333333',
    confirmButtonText: 'Sí, actualizar',
    cancelButtonText: 'Cancelar'
  }).then(async (result) => {
    if (result.isConfirmed) {
      try {
        if (!nuevoNombre.value.trim()) {
          Swal.fire({ icon: "warning", title: "Advertencia", text: "Por favor, ingresa un nuevo nombre." });
          return;
        }
        const correo = movistore.usuario?.correo;
        if (!correo) {
          Swal.fire({ icon: "error", title: "Error", text: "Correo no encontrado." });
          return;
        }
        const formData = new URLSearchParams();
        formData.append('nombre', nuevoNombre.value);
        const response = await axios.put(`http://127.0.0.1:8000/usuario/actualizar-nombre?correo=${correo}`, formData);
        if (response.status === 200) {
          Swal.fire({ icon: "success", title: "¡Nombre actualizado!", text: response.data.message });
          movistore.usuario.nombreUsuario = nuevoNombre.value;
          volver();
        }
      } catch (error) {
        Swal.fire({ icon: "error", title: "Error", text: error.response?.data?.detail || "Hubo un error al actualizar el nombre." });
      }
    }
  });
};

const actualizarPosicion = async () => {
  Swal.fire({
    title: '¿Estás seguro?',
    text: 'Se actualizará tu posición de juego.',
    icon: 'question',
    showCancelButton: true,
    confirmButtonColor: '#ffc107',
    cancelButtonColor: '#333333',
    confirmButtonText: 'Sí, actualizar',
    cancelButtonText: 'Cancelar'
  }).then(async (result) => {
    if (result.isConfirmed) {
      try {
        // Validación para que no esté vacío y no supere los 40 caracteres
        if (!nuevaPosicion.value.trim() || nuevaPosicion.value.length > 40) {
          Swal.fire({ icon: "warning", title: "Advertencia", text: "Por favor, ingresa una posición válida (máximo 40 caracteres)." });
          return;
        }
        const correo = movistore.usuario?.correo;
        if (!correo) {
          Swal.fire({ icon: "error", title: "Error", text: "Correo no encontrado." });
          return;
        }
        const formData = new URLSearchParams();
        formData.append("posicion", nuevaPosicion.value);
        const response = await axios.put(`http://127.0.0.1:8000/usuario/actualizar-posicion?correo=${correo}`, formData);
        if (response.status === 200) {
          Swal.fire({ icon: "success", title: "¡Posición actualizada!", text: response.data.message });
          movistore.usuario.posicion = nuevaPosicion.value;
          volver();
        }
      } catch (error) {
        Swal.fire({ icon: "warning", title: "Error", text: error.response?.data?.detail || "No se pudo actualizar la posición." });
      }
    }
  });
};

const actualizarCiudad = async () => {
  Swal.fire({
    title: '¿Estás seguro?',
    text: 'Se actualizará tu ciudad.',
    icon: 'question',
    showCancelButton: true,
    confirmButtonColor: '#ffc107',
    cancelButtonColor: '#333333',
    confirmButtonText: 'Sí, actualizar',
    cancelButtonText: 'Cancelar'
  }).then(async (result) => {
    if (result.isConfirmed) {
      try {
        if (!nuevaCiudad.value.trim()) {
          Swal.fire({ icon: "warning", title: "Advertencia", text: "Por favor, ingresa una nueva ciudad." });
          return;
        }
        const correo = movistore.usuario?.correo;
        if (!correo) {
          Swal.fire({ icon: "error", title: "Error", text: "Correo no encontrado." });
          return;
        }
        const formData = new URLSearchParams();
        formData.append('ciudad', nuevaCiudad.value);
        const response = await axios.put(`http://127.0.0.1:8000/usuario/actualizar-ciudad?correo=${correo}`, formData);
        if (response.status === 200) {
          Swal.fire({ icon: "success", title: "¡Ciudad actualizada!", text: response.data.message });
          movistore.usuario.ciudad = nuevaCiudad.value;
          volver();
        }
      } catch (error) {
        Swal.fire({ icon: "warning", title: "Error", text: error.response?.data?.detail || "Hubo un problema al actualizar tu ciudad." });
      }
    }
  });
};

const actualizarDescripcion = async () => {
  Swal.fire({
    title: '¿Estás seguro?',
    text: 'Se actualizará tu descripción.',
    icon: 'question',
    showCancelButton: true,
    confirmButtonColor: '#ffc107',
    cancelButtonColor: '#333333',
    confirmButtonText: 'Sí, actualizar',
    cancelButtonText: 'Cancelar'
  }).then(async (result) => {
    if (result.isConfirmed) {
      try {
        // Validación para que no esté vacío y no supere los 100 caracteres
        if (!nuevaDescripcion.value.trim() || nuevaDescripcion.value.length > 100) {
          Swal.fire({ icon: "warning", title: "Advertencia", text: "Por favor, ingresa una nueva descripción válida (máximo 100 caracteres)." });
          return;
        }
        const correo = movistore.usuario?.correo;
        if (!correo) {
          Swal.fire({ icon: "error", title: "Error", text: "Correo no encontrado." });
          return;
        }
        const formData = new URLSearchParams();
        formData.append('descripcion', nuevaDescripcion.value);
        const response = await axios.put(`http://127.0.0.1:8000/usuario/actualizar-descripcion?correo=${correo}`, formData);
        if (response.status === 200) {
          Swal.fire({ icon: "success", title: "¡Descripción actualizada!", text: response.data.message });
          movistore.usuario.descripcion = nuevaDescripcion.value;
          volver();
        }
      } catch (error) {
        Swal.fire({ icon: "warning", title: "Error", text: error.response?.data?.detail || "Hubo un problema al actualizar tu descripción." });
      }
    }
  });
};

const cambiar_correo = () => {
  router.push('/centro_seguridad');
};
const cambiar_correo2 = () => {
  router.push('/contacto');
};

const confirmLogout = () => {
  Swal.fire({
    title: '¿Estás seguro?',
    text: 'Se cerrará tu sesión en el dispositivo.',
    icon: 'warning',
    showCancelButton: true,
    confirmButtonColor: '#ff4c4c',
    cancelButtonColor: '#333',
    confirmButtonText: 'Sí, cerrar sesión',
    cancelButtonText: 'Cancelar'
  }).then((result) => {
    if (result.isConfirmed) {
      router.push('/inicioSesion');
    }
  });
};
</script>
<style scoped>
/* Colores de la paleta */
.main-container {
  --color-negro: #0a0a0a;
  --color-negro-claro: #141414;
  --color-dorado: #d4af37;
  --color-blanco: #f5f5f5;
  --color-rojo: #e53935;
  --color-azul: #1e88e5;
}

/* --- Estilos Generales --- */
.main-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: calc(100vh - 80px);
  padding: 20px 10px;
  box-sizing: border-box;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}

.profile-settings-card,
.form-card {
  background-color: var(--color-negro);
  color: var(--color-blanco);
  border-radius: 20px;
  padding: 30px 20px;
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.4);
  max-width: 90%;
  width: 100%;
  position: relative;
  text-align: center;
  border: 1px solid #222;
}

.card-title {
  font-size: 2em;
  font-weight: 700;
  color: var(--color-dorado);
  margin-bottom: 25px;
  letter-spacing: 1px;
}

.card-subtitle {
  font-size: 1.5em;
  font-weight: 600;
  color: var(--color-blanco);
  margin-top: 30px;
  margin-bottom: 15px;
}

.divider {
  border: 0;
  height: 1px;
  background-color: #2b2b2b;
  margin: 30px 0;
}

/* --- Botones y Navegación --- */
.button-grid {
  display: grid;
  gap: 12px;
}

.action-button,
.submit-button {
  background-color: var(--color-negro);
  color: var(--color-blanco);
  border: 2px solid var(--color-dorado);
  padding: 16px 20px;
  font-size: 1.1em;
  font-weight: 600;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.2s ease-in-out;
  width: 100%;
  text-align: center;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.3);
}

.action-button:active,
.submit-button:active {
  background-color: var(--color-dorado);
  color: var(--color-negro-claro);
  transform: scale(0.98);
  box-shadow: none;
}

.go-back-link,
.back-button {
  position: absolute;
  top: 20px;
  left: 20px;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 8px 15px;
  background-color: #2a2a2a;
  border: 1px solid #444;
  border-radius: 25px;
  text-decoration: none;
  font-size: 0.9em;
  font-weight: 500;
  color: var(--color-blanco);
  transition: all 0.2s ease-in-out;
}

.go-back-link a, .back-button {
  color: var(--color-blanco);
}

.go-back-link:active,
.back-button:active {
  background-color: var(--color-dorado);
  color: var(--color-negro-claro);
  transform: scale(0.95);
}

.go-back-link svg,
.back-button svg {
  color: var(--color-blanco);
  transition: color 0.2s ease-in-out;
}

.go-back-link:active svg,
.back-button:active svg {
  color: var(--color-negro-claro);
}

.logout-button {
  margin-top: 25px;
  background-color: var(--color-rojo);
  color: var(--color-blanco);
  border: none;
  padding: 15px 30px;
  font-size: 1.1em;
  font-weight: 600;
  border-radius: 12px;
  cursor: pointer;
  transition: background-color 0.2s ease-in-out, transform 0.2s ease-in-out;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  box-shadow: 0 4px 10px rgba(229, 57, 53, 0.3);
}

.logout-button:active {
  background-color: #c62828;
  transform: scale(0.98);
}

/* --- Formularios y Campos de Entrada --- */
.form-card {
  padding: 30px 20px;
}

.form-fields {
  display: flex;
  flex-direction: column;
  gap: 20px;
  margin-top: 25px;
  text-align: left;
}

.form-fields label {
  font-weight: 500;
  color: var(--color-blanco);
  font-size: 1em;
}

.input-field,
.textarea-field {
  width: 100%;
  padding: 15px 20px;
  background-color: #1a1a1a;
  border: 2px solid #2b2b2b;
  border-radius: 10px;
  color: var(--color-blanco);
  font-size: 1em;
  transition: border-color 0.2s ease-in-out;
  box-sizing: border-box;
}

.input-field::placeholder,
.textarea-field::placeholder {
  color: #666;
}

.input-field:focus,
.textarea-field:focus {
  outline: none;
  border-color: var(--color-dorado);
}

.textarea-field {
  min-height: 100px;
  resize: vertical;
}

.submit-button {
  background-color: var(--color-dorado);
  color: var(--color-negro-claro);
  border: none;
  font-weight: 700;
  margin-top: 10px;
}

/* Carga de imagen (MEJORADA) */
.upload-label {
  display: block;
  cursor: pointer;
  margin-bottom: 20px; /* Espacio debajo del área de carga */
}

.hidden-file {
  display: none;
}

.upload-area {
  background-color: #1a1a1a;
  border: 2px dashed #444;
  border-radius: 12px;
  padding: 30px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 15px; /* Más espacio entre el ícono y el texto */
  transition: all 0.2s ease-in-out;
}

.upload-area svg {
  color: #888;
  width: 55px; /* Aumentar el tamaño del ícono */
  height: 55px;
  transition: color 0.2s ease-in-out;
}

.upload-area span {
  font-size: 1.1em;
  font-weight: 500;
  color: #888;
  transition: color 0.2s ease-in-out;
}

/* Efectos de Presión (Mobile) */
.upload-label:active .upload-area {
  border-color: var(--color-dorado);
  transform: scale(0.98);
  box-shadow: 0 0 10px rgba(212, 175, 55, 0.4);
}

.upload-label:active .upload-area svg,
.upload-label:active .upload-area span {
  color: var(--color-dorado);
}

/* Vista previa de la imagen */
.image-preview-container {
  margin-top: 20px;
  text-align: center;
}

.preview-image {
  max-width: 100%;
  max-height: 250px;
  border-radius: 10px;
  border: 2px solid var(--color-dorado);
  object-fit: cover;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
}

/* --- Media Queries (Ajuste para PC) --- */

/* Mobile First: Estilos base para móviles (hasta 767px) */
@media (max-width: 767px) {
  .card-title {
    font-size: 1.8em;
  }

  .card-subtitle {
    font-size: 1.3em;
  }

  .profile-settings-card,
  .form-card {
    padding: 20px;
    margin: 10px;
    max-width: 100%;
  }
}

/* Tablet y Escritorio (desde 768px) */
@media (min-width: 768px) {
  .button-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 20px;
  }

  .profile-settings-card,
  .form-card {
    padding: 50px 70px;
    max-width: 800px;
  }
  
  .card-title {
    font-size: 2.5em;
  }

  .card-subtitle {
    font-size: 1.8em;
  }

  /* Efectos para hover en PC */
  .action-button:hover,
  .submit-button:hover {
    background-color: var(--color-dorado);
    color: var(--color-negro-claro);
    transform: translateY(-2px);
    box-shadow: 0 6px 15px rgba(212, 175, 55, 0.3);
  }

  .logout-button:hover {
    background-color: #c62828;
    transform: translateY(-2px);
    box-shadow: 0 6px 15px rgba(229, 57, 53, 0.4);
  }

  .go-back-link:hover,
  .back-button:hover {
    background-color: var(--color-negro-claro);
    color: var(--color-dorado);
  }

  .go-back-link:hover svg,
  .back-button:hover svg {
    color: var(--color-dorado);
  }

  .upload-area:hover {
    border-color: var(--color-dorado);
  }

  .upload-area:hover svg,
  .upload-area:hover span {
    color: var(--color-dorado);
  }
}
</style>