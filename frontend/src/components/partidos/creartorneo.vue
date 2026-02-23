<template>
  <div class="tournament-creation-page">
    <main class="form-container">
      <router-link to="/torneos" class="btn-back">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
          <path fill-rule="evenodd" d="M9.53 2.47a.75.75 0 010 1.06L4.81 8.25H15a6.75 6.75 0 010 13.5h-3a.75.75 0 010-1.5h3a5.25 5.25 0 100-10.5H4.81l4.72 4.72a.75.75 0 11-1.06 1.06l-6-6a.75.75 0 010-1.06l6-6a.75.75 0 011.06 0z" clip-rule="evenodd" />
        </svg>
        Volver
      </router-link>
      <br>
      <br>
      <form @submit.prevent="handleFormSubmit" class="tournament-form">
        <h2 class="form-title">Crear Torneo ✨</h2>

        <div class="form-group">
          <label for="tournament-name">Nombre del torneo:</label>
          <input id="tournament-name" v-model="form.nombre" type="text" required class="input-field" placeholder="Ej. Copa de Campeones 2025" />
        </div>

        <div class="form-group">
          <label>Tipo de torneo:</label>
          <div class="radio-group">
            <div class="radio-option disabled-option">
              <input type="radio" value="relampago" disabled />
              <div class="label-content">
                <span class="label-text">Relámpago</span>
                <p class="description">Torneo rápido donde los jugadores se eliminan en rondas directas.</p>
                <span class="coming-soon">(Próximamente)</span>
              </div>
            </div>
            <div class="radio-option disabled-option">
              <input type="radio" value="todos" disabled />
              <div class="label-content">
                <span class="label-text">Todos contra Todos</span>
                <p class="description">Cada jugador compite contra todos los demás. Gana quien tenga más victorias.</p>
                <span class="coming-soon">(Próximamente)</span>
              </div>
            </div>
            <div class="radio-option">
              <input type="radio" v-model="form.tipo_torneo" value="personalizado" required />
              <div class="label-content">
                <span class="label-text">Personalizado</span>
                <p class="description">Tú defines las reglas del torneo: rondas, puntos, enfrentamientos, etc.</p>
              </div>
            </div>
          </div>
        </div>

        <div class="form-group">
          <label for="football-type">Tipo de fútbol:</label>
          <select id="football-type" v-model="form.tp_futbol" required class="select-field">
            <option disabled value="">Seleccione un tipo de fútbol</option>
            <option value="Fútbol 11">Fútbol 11 (cancha grande)</option>
            <option value="Fútbol 7">Fútbol 7 (cancha mediana)</option>
            <option value="Fútbol 5">Fútbol 5 (cancha pequeña)</option>
            <option value="Fútbol Sala">Fútbol Sala</option>
            <option value="Playa">Fútbol Playa (arena)</option>
          </select>
        </div>

        <div class="form-group">
          <label for="start-date">Fecha de inicio:</label>
          <input id="start-date" v-model="form.fecha_inicio" type="date" required class="input-field" :min="fecha" max="2026-01-01" />
        </div>

        <div class="form-group">
          <label>Ubicación:</label>
          <div class="radio-group">
            <div class="radio-option">
              <input type="radio" v-model="ubicacionOption" value="current" />
              <span class="label-text">Obtener ubicación actual</span>
            </div>
            <div class="radio-option disabled-option">
              <input type="radio" v-model="ubicacionOption" value="map" disabled />
              <span class="label-text">Ver mapa <span class="coming-soon">(Próximamente)</span></span>
            </div>
          </div>

          <div v-if="ubicacionOption === 'current'" class="location-group">
            <input v-model="form.ubicacion" type="text" required class="input-field" readonly />
            <button type="button" @click="usarUbicacionActual" class="btn-location">
              <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
                <path d="M11.25 11.25a.75.75 0 11-1.5 0 .75.75 0 011.5 0z" />
                <path fill-rule="evenodd" d="M12.75 6.75a5.25 5.25 0 11-10.5 0 5.25 5.25 0 0110.5 0zM17.25 2.25A4.5 4.5 0 0012.75 0a4.5 4.5 0 00-4.5 4.5c0 1.282.49 2.476 1.303 3.393L2.47 16.22l-1.06 1.06a1.5 1.5 0 000 2.12l.75.75a1.5 1.5 0 002.12 0l1.06-1.06L16.22 10.743A4.5 4.5 0 0017.25 2.25z" clip-rule="evenodd" />
              </svg>
              Obtener
            </button>
          </div>
          <div v-else-if="ubicacionOption === 'map'" class="map-placeholder">
            <span>Espacio para el mapa (Próximamente)</span>
          </div>
        </div>

        <div class="form-group">
          <label for="how-to-get">¿Cómo llegar?:</label>
          <input id="how-to-get" v-model="form.como_llegar" type="text" required class="input-field" placeholder="Ej. A 200m del centro comercial" maxlength="500"/>
          <span class="char-counter">{{ form.como_llegar.length }} / 500</span>
        </div>

        <div class="form-group">
          <label for="place">Lugar:</label>
          <input id="place" v-model="form.lugar" type="text" required class="input-field" placeholder="Ej. Canchas La Victoria" maxlength="50"/>
          <span class="char-counter">{{ form.lugar.length }} / 50</span>
        </div>

        <div class="form-group">
          <label>Número de participantes:</label>
          <p class="limit-info">Ilimitado</p>
          <p v-if="form.numero_participantes > 0 && form.numero_participantes < 3" class="error-message">
            El número mínimo de participantes es 3.
          </p>
        </div>

        <div class="form-group">
          <label for="award">Premiación:</label>
          <textarea id="award" v-model="form.premiacion" required rows="4" class="textarea-field" placeholder="Describe los premios para el torneo..." maxlength="1000"></textarea>
          <span class="char-counter">{{ form.premiacion.length }} / 1000</span>
        </div>

        <div class="form-group">
          <label for="rules">Reglas:</label>
          <textarea id="rules" v-model="form.reglas" required rows="6" class="textarea-field" placeholder="Escribe aquí todas las reglas del torneo..." maxlength="1500"></textarea>
          <span class="char-counter">{{ form.reglas.length }} / 1500</span>
        </div>

        <div class="form-group">
          <label for="categories">Categorías:</label>
          <select id="categories" v-model="form.categorias" required class="select-field">
            <option disabled value="">Seleccione una categoría</option>
            <option value="Niños">Niños (menores de 13 años)</option>
            <option value="Adolescentes">Adolescentes (14 a 18 años)</option>
            <option value="Adultos">Adultos (mayores de 19 años)</option>
            <option value="Mixto">Mixto (todas las edades)</option>
          </select>
        </div>

        <div class="form-group">
          <label for="cost">Costo de inscripción:</label>
          <input :value="formatearPesos(form.costo_inscripcion)" @input="actualizarCosto($event)" type="text" inputmode="numeric" required class="input-field" placeholder="Ej. 50.000" />
        </div>

        <div class="form-group image-upload">
          <label>Imagen de la cancha:</label>
          <label class="custom-file-upload">
            <input type="file" @change="mostrarVistaPrevia1" class="hidden-input" accept="image/*" />
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12.75 3.565v18.87c0 .414-.336.75-.75.75-.414 0-.75-.336-.75-.75V3.565l-3.328 3.328a.75.75 0 01-1.06-1.06l4.5-4.5a.75.75 0 011.06 0l4.5 4.5a.75.75 0 01-1.06 1.06L12.75 3.565z" />
            </svg>
            Subir imagen de la cancha
          </label>
          <div v-if="imagenPrevia1" class="image-preview-container">
            <img :src="imagenPrevia1" alt="Vista previa de la cancha" class="image-preview" />
          </div>
        </div>

        <div class="form-group image-upload">
          <label>Logo del torneo:</label>
          <label class="custom-file-upload">
            <input type="file" @change="mostrarVistaPrevia2" class="hidden-input" accept="image/*" />
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12.75 3.565v18.87c0 .414-.336.75-.75.75-.414 0-.75-.336-.75-.75V3.565l-3.328 3.328a.75.75 0 01-1.06-1.06l4.5-4.5a.75.75 0 011.06 0l4.5 4.5a.75.75 0 01-1.06 1.06L12.75 3.565z" />
            </svg>
            Subir logo del torneo
          </label>
          <div v-if="imagenPrevia2" class="image-preview-container">
            <img :src="imagenPrevia2" alt="Vista previa del logo" class="image-preview" />
          </div>
        </div>

        <div class="submit-group">
          <button type="submit" class="btn-submit">
            Crear Torneo
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path fill-rule="evenodd" d="M19.98 1.48a.75.75 0 00-1.06 0L9.75 10.669 4.78 5.698a.75.75 0 10-1.06 1.06l5.5 5.5a.75.75 0 001.06 0l10.5-10.5a.75.75 0 000-1.06z" clip-rule="evenodd" />
            </svg>
          </button>
          <p class="promo-text">
            <strong>¡Accede gratis por tiempo limitado!</strong><br>
            Sé parte de los primeros creadores de torneos.
          </p>
        </div>
      </form>
    </main>
  </div>
</template>

<script setup>
import { onBeforeUnmount, ref } from 'vue';
import axios from 'axios';
import { useUsuarios } from '@/stores/usuario';
import { useRouter } from 'vue-router';
import Swal from 'sweetalert2'; 

// --- Estado y datos reactivos ---
const router = useRouter();
const usuariosStore = useUsuarios();
const fecha = ref('');
const imagenPrevia1 = ref(null);
const imagenPrevia2 = ref(null);
const ubicacionOption = ref('current');

<<<<<<< HEAD:Frond-end/Barrio/src/components/creartorneo.vue
const form = ref({
  nombre: '',
  tipo_torneo: 'personalizado',
  tp_futbol: '',
  fecha_inicio: '',
  ubicacion: '',
  como_llegar: '',
  lugar: '',
  numero_participantes: 0,
  premiacion: '',
  reglas: '',
  categorias: '',
  costo_inscripcion: 0,
  imagen_cancha: null,
  torneo_logo: null,
=======
      <label>Nombre del torneo:</label>
      <input v-model="form.nombre" type="text" required />

      <div>
        <br>
        <label>Tipo de torneo:</label>
        <br>

        <label>Tipo de fútbol:</label>
<select v-model="form.tipo_futbol" required>
  <option disabled value="">Seleccione una opción</option>
  <option value="Fútbol 5">Fútbol 5</option>
  <option value="Fútbol 7">Fútbol 7</option>
  <option value="Fútbol 11">Fútbol 11</option>
</select>

    <div v-if="form.tipo_torneo">
      <p v-if="form.tipo_torneo === 'relampago'">
        Torneo rápido donde los jugadores se eliminan en rondas directas.
      </p>
      <p v-else-if="form.tipo_torneo === 'todos'">
        Cada jugador compite contra todos los demás. Gana quien tenga más victorias.
      </p>
      <p v-else-if="form.tipo_torneo === 'personalizado'">
        Tú defines las reglas del torneo: rondas, puntos, enfrentamientos, etc.
      </p>
    </div>
  </div>


  <label>Tipo de fútbol:</label>
<select v-model="form.tp_futbol" required>
  <option disabled value="">Seleccione un tipo de fútbol</option>
  <option value="Fútbol 11">Fútbol 11 (cancha grande)</option>
  <option value="Fútbol 7">Fútbol 7 (cancha mediana)</option>
  <option value="Fútbol 5">Fútbol 5 (cancha pequeña)</option>
  <option value="Fútbol Sala">Fútbol Sala (interior, reglamento FIFA)</option>
  <option value="Playa">Fútbol Playa (arena)</option>
</select>

  


      <label>Fecha de inicio:</label>
      <input v-model="form.fecha_inicio" type="date" required
      :min="fecha"  max="2026-01-01"/>

    

      <label>Ubicación:</label>
<div style="display: flex; gap: 8px;">
  <input
  v-model="form.ubicacion"
  type="text"
  required
  style="flex: 1;"
  readonly
/>
</div>
<button type="button" @click="usarUbicacionActual">Obtener ubicación actual</button>

      <label>¿Cómo llegar?:</label>
      <input v-model="form.como_llegar" type="text" required />

      <label>Lugar:</label>
<input
  v-model="form.lugar"
  type="text"
  list="ciudades"
  required
  @change="validarCiudad"
/>

<datalist id="ciudades">
  <option v-for="ciudad in listaCiudades" :key="ciudad" :value="ciudad" />
</datalist>

<label>Número de participantes:</label>
<input
  v-model.number="form.numero_participantes"
  type="number"
  min="3"
  required
/>
<p v-if="form.numero_participantes > 0 && form.numero_participantes < 3" style="color: red;">
  El número mínimo de participantes es 3.
</p>


      <label>Premiación:</label>
      <input v-model="form.premiacion" type="text" required />
      <label for="reglas">Reglas:</label>
<textarea
  id="reglas"
  v-model="form.reglas"
  required
  rows="6"
  placeholder="Escribe aquí todas las reglas del torneo..."
  style="
    width: 100%;
    resize: none;
    padding: 10px;
    font-size: 1rem;
    border-radius: 8px;
    border: 1px solid #ccc;
    outline: none;
    transition: border-color 0.3s ease;
    box-shadow: 2px 2px 5px rgba(0,0,0,0.05);
  "
  @focus="(e) => e.target.style.borderColor = '#3b82f6'"
  @blur="(e) => e.target.style.borderColor = '#ccc'"
></textarea>


      <label>Categorías:</label>
<select v-model="form.categorias" required>
  <option disabled value="">Seleccione una categoría</option>
  <option value="Niños">Niños (menores de 13 años)</option>
  <option value="Adolescentes">Adolescentes (14 a 18 años)</option>
  <option value="Adultos">Adultos (mayores de 19 años)</option>
  <option value="Mixto">Mixto (todas las edades)</option>
</select>


<label>Costo de inscripción:</label>
<input
  :value="formatearPesos(form.costo_inscripcion)"
  @input="actualizarCosto($event)"
  type="text"
  inputmode="numeric"
  required
/><label>Imagen de la cancha:</label>
<input type="file" @change="mostrarVistaPrevia1" />
<img v-if="imagenPrevia1" :src="imagenPrevia1" style="width: 150px;height: 150px; margin-top: 10px;border: solid white 1px;" />

<label>Logo del torneo:</label>
<input type="file" @change="mostrarVistaPrevia2" />
<img v-if="imagenPrevia2" :src="imagenPrevia2" style="width: 150px;height: 150px;border: solid white 1px; margin-top: 10px;" />

<div  style="display: flex; align-items: center; gap: 12px; margin-top: 16px;">


  <button type="submit">Crear Torneo</button>


  <div class="vamiss" style="font-size: 0.9rem; margin-top: 10px;">
  <strong class="verde">¡Accede gratis por tiempo limitado!</strong><br>
  <span style="display: block; margin-top: 4px;">
    Sé parte de los primeros creadores de torneos <strong class="num">${{ comisionEstimado.toLocaleString() }} COP</strong> <br>
    <em style="font-size: 0.8rem;">(Precio estimado en el futuro)</em>
  </span>
</div>

</div>


      <transition name="fade">
  <div v-if="mensaje === '¡Torneo creado exitosamente!'" class="modal">
    <div class="modal-contenido">
      <svg xmlns="http://www.w3.org/2000/svg" class="icono-check" fill="none" viewBox="0 0 24 24" stroke="green" stroke-width="2">
        <path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7" />
      </svg>
      <h3>{{ mensaje }}</h3>
      <button class="btn-aceptar" @click="cerrarModal">Aceptar</button>
    </div>
  </div>
</transition>
    </form>
  </template>
  <script setup>
  const fecha = ref('');
  import { onBeforeUnmount } from 'vue';
  import { computed } from 'vue';
  import 'leaflet/dist/leaflet.css';
  import { ref } from 'vue';
  import axios from 'axios';
  import { useUsuarios } from '@/stores/usuario';
  import { useRouter } from 'vue-router';
  import listaCiudadesJson from '../../assets/ciudades/ciudades.json'
  import Headerapp from '../layout/Headerapp.vue';
  import headermobile from '../layout/headermobile.vue';
const listaCiudades = ref(listaCiudadesJson)
  const imagenPrevia1 = ref("");
const imagenPrevia2 = ref("");
const mostrarVistaPrevia1 = (event) => {
  const archivo = event.target.files[0];
  if (archivo && archivo.type.startsWith('image/')) {
    const lector = new FileReader();
    lector.onload = () => {
      imagenPrevia1.value = lector.result;
    };
    lector.readAsDataURL(archivo);
    form.value.imagen_cancha = archivo; // <-- Aquí se guarda en el formulario
  } else {
    imagenPrevia1.value = null;
    form.value.imagen_cancha = null;
  }
};

const mostrarVistaPrevia2 = (event) => {
  const archivo = event.target.files[0];
  if (archivo && archivo.type.startsWith('image/')) {
    const lector = new FileReader();
    lector.onload = () => {
      imagenPrevia2.value = lector.result;
    };
    lector.readAsDataURL(archivo);
    form.value.torneo_logo = archivo; // <-- Aquí también
  } else {
    imagenPrevia2.value = null;
    form.value.torneo_logo = null;
  }
};
 // Actualiza la fecha cada segundo
 const interval = setInterval(() => {
  const now = new Date();
  // Formateamos a YYYY-MM-DD
  const año = now.getFullYear();
  const mes = String(now.getMonth() + 1).padStart(2, '0');
  const dia = String(now.getDate()).padStart(2, '0');
  fecha.value = `${año}-${mes}-${dia}`;
}, 1000);

onBeforeUnmount(() => {
  clearInterval(interval);
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/partidos/creartorneo.vue
});

// --- Funciones de utilidad ---

const mostrarVistaPrevia = (event, imageRef, formKey) => {
  const archivo = event.target.files[0];
  if (archivo && archivo.type.startsWith('image/')) {
    const lector = new FileReader();
    lector.onload = () => {
      imageRef.value = lector.result;
    };
    lector.readAsDataURL(archivo);
    form.value[formKey] = archivo;
  } else {
    imageRef.value = null;
    form.value[formKey] = null;
  }
};

const mostrarVistaPrevia1 = (event) => mostrarVistaPrevia(event, imagenPrevia1, 'imagen_cancha');
const mostrarVistaPrevia2 = (event) => mostrarVistaPrevia(event, imagenPrevia2, 'torneo_logo');

const formatearPesos = (valor) => {
  if (valor === 0) return '';
  return new Intl.NumberFormat('es-CO').format(valor);
};

const actualizarCosto = (event) => {
  const soloNumeros = event.target.value.replace(/\D/g, '');
  const numero = parseInt(soloNumeros, 10);
  form.value.costo_inscripcion = isNaN(numero) ? 0 : numero;
};

function usarUbicacionActual() {
  if (!navigator.geolocation) {
    Swal.fire({
      icon: 'error',
      title: 'Error de Geolocalización',
      text: 'La geolocalización no es compatible con este navegador.',
      background: '#1f1f1f',
      color: '#fff',
    });
    return;
  }

  navigator.geolocation.getCurrentPosition(
    (position) => {
      const lat = position.coords.latitude.toFixed(6);
      const lon = position.coords.longitude.toFixed(6);
      form.value.ubicacion = `${lat}, ${lon}`;
      Swal.fire({
        icon: 'success',
        title: 'Ubicación Obtenida',
        text: 'La ubicación ha sido actualizada.',
        showConfirmButton: false,
        timer: 1500,
        background: '#1f1f1f',
        color: '#fff',
      });
    },
    (error) => {
      console.error("Error obteniendo ubicación:", error);
      Swal.fire({
        icon: 'error',
        title: 'Error',
        text: 'No se pudo obtener la ubicación. Asegúrate de permitir el acceso.',
        background: '#1f1f1f',
        color: '#fff',
      });
    }
  );
}

// Actualiza la fecha para el input
const updateDate = () => {
  const now = new Date();
  const año = now.getFullYear();
  const mes = String(now.getMonth() + 1).padStart(2, '0');
  const dia = String(now.getDate()).padStart(2, '0');
  fecha.value = `${año}-${mes}-${dia}`;
};
updateDate();
const interval = setInterval(updateDate, 1000);
onBeforeUnmount(() => clearInterval(interval));

// --- Manejo del formulario ---
const handleFormSubmit = async () => {
  const confirmResult = await Swal.fire({
    title: `¿Estás seguro de crear tu torneo **${form.value.nombre}**?`,
    text: "No podrás cambiar el nombre una vez creado.",
    icon: 'question',
    showCancelButton: true,
    confirmButtonColor: '#d4af37',
    cancelButtonColor: '#2d2d2d',
    confirmButtonText: 'Sí, crear torneo',
    cancelButtonText: 'No, cancelar',
    background: '#1f1f1f',
    color: '#fff',
    customClass: {
      popup: 'swal-custom-popup',
      title: 'swal-custom-title',
      confirmButton: 'swal-custom-confirm-btn',
      cancelButton: 'swal-custom-cancel-btn',
    }
  });

  if (confirmResult.isConfirmed) {
    enviarFormulario();
  } else {
    Swal.fire({
      title: 'Creación cancelada',
      text: 'El torneo no ha sido creado.',
      icon: 'info',
      showConfirmButton: false,
      timer: 2000,
      background: '#1f1f1f',
      color: '#fff'
    });
  }
};

const enviarFormulario = async () => {
  try {
    const formData = new FormData();
    for (const key in form.value) {
      if (form.value[key] !== null) {
        formData.append(key, form.value[key]);
      }
    }
    formData.append("documento_creador", usuariosStore.usuario.documento);

    const response = await axios.post("http://127.0.0.1:8000/crearTorneo", formData);
    console.log("🟢 Formulario enviado correctamente:", response);

    Swal.fire({
      title: '¡Torneo creado exitosamente! 🎉',
      text: 'Serás redirigido a la página de torneos.',
      icon: 'success',
      showConfirmButton: false,
      timer: 2000,
      background: '#1f1f1f',
      color: '#fff'
    }).then(() => {
      router.push('/torneos');
    });

  } catch (error) {
    console.error("🔴 Error al enviar el formulario:", error);
    Swal.fire({
      title: 'Error',
      text: 'Hubo un error al crear el torneo. Por favor, inténtalo de nuevo.',
      icon: 'error',
      background: '#1f1f1f',
      color: '#fff'
    });
  }
};
</script>

<style scoped>
/*
  ==========================================
  ESTILOS BASE (Mobile-First)
  ==========================================
*/
.tournament-creation-page {
  min-height: 100vh;
  padding: 1rem;

}

.form-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  position: relative;
  margin-top: 30px;
  background: transparent;
  border: none;
  padding: 0;
  box-shadow: none;
  z-index: 10;
}

.tournament-form {
  display: flex;
  flex-direction: column;
  width: 100%;
  max-width: 600px;
  background-color: #0c0c0c;
  padding: 1.5rem;
  border-radius: 20px;
  box-shadow: 0 10px 40px rgba(218, 165, 32, 0.2);
  border: 1px solid #222;
}

.form-title {
  font-family: 'Poppins', sans-serif;
  color: #ffd700;
  text-align: center;
  font-size: 2rem;
  font-weight: 700;
  margin-bottom: 1.5rem;
  text-shadow: 0 0 10px rgba(218, 165, 32, 0.5);
}

.form-group {
  margin-bottom: 1.5rem;
  position: relative;
}

label {
  display: block;
  font-size: 1rem;
  font-weight: 500;
  color: #f0f0f0;
  margin-bottom: 0.5rem;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.input-field,
.select-field,
.textarea-field {
  width: 100%;
  padding: 0.8rem 1rem;
  border-radius: 10px;
  border: 2px solid #333;
  background-color: #1a1a1a;
  color: #fff;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.input-field::placeholder,
.textarea-field::placeholder {
  color: #888;
}

.input-field:focus,
.select-field:focus,
.textarea-field:focus {
  border-color: #ffd700;
  box-shadow: 0 0 15px rgba(218, 165, 32, 0.4);
  background-color: #222;
  outline: none;
}

.select-field {
  -webkit-appearance: none;
  -moz-appearance: none;
  appearance: none;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='white'%3E%3Cpath d='M7.41 8.59L12 13.17l4.59-4.58L18 10l-6 6-6-6 1.41-1.41z'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: right 1rem center;
  background-size: 1.5em;
}

.textarea-field {
  resize: vertical;
  min-height: 120px;
}

.btn-submit {
  width: 100%;
  padding: 1rem;
  background-color: #ffd700;
  color: #000;
  font-size: 1.2rem;
  font-weight: bold;
  border: none;
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  margin-top: 1rem;
}

.btn-submit svg {
  width: 1.5rem;
  height: 1.5rem;
}

.btn-submit:hover {
  background-color: #f7e07a;
  transform: translateY(-3px) scale(1.02);
  box-shadow: 0 8px 20px rgba(218, 165, 32, 0.4);
}

.btn-back {
  position: absolute;
  top: 1rem; /* Posición ajustada para móvil */
  left: 1rem; /* Posición ajustada para móvil */
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 15px;
  background-color: #000;
  color: #ffd700;
  border: 2px solid #ffd700;
  border-radius: 8px;
  text-decoration: none;
  font-weight: 600;
  transition: all 0.3s ease;
  margin-bottom: 2rem;
}

.btn-back svg {
  width: 1.2rem;
  height: 1.2rem;
  transition: transform 0.3s ease;
}

.btn-back:hover {
  background-color: #ffd700;
  color: #000;
  border-color: #000;
}

.btn-back:hover svg {
  transform: translateX(-5px);
}

.btn-location {
  background-color: #333;
  color: #fff;
  padding: 0.8rem 1rem;
  border: 2px solid #666;
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 8px;
  width: 100%; /* El botón ocupa todo el ancho en móvil */
}

.btn-location svg {
  width: 1.5rem;
  height: 1.5rem;
}

.btn-location:hover {
  background-color: #444;
  border-color: #fff;
  transform: scale(1.05);
}

.location-group {
  display: flex;
  flex-direction: column; /* Apilado para móvil */
  gap: 1rem;
}

.radio-group {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  background-color: #1a1a1a;
  padding: 1rem;
  border-radius: 10px;
}

.radio-option {
  display: flex;
  align-items: flex-start;
  gap: 1rem;
  padding: 0.8rem;
  border: 2px solid #333;
  border-radius: 8px;
  background-color: #222;
  cursor: pointer;
  transition: border-color 0.3s ease, transform 0.2s ease;
}

.radio-option:hover:not(.disabled-option) {
  border-color: #ffd700;
  transform: translateY(-2px);
}

.radio-option input[type="radio"] {
  width: 20px;
  height: 20px;
  -webkit-appearance: none;
  -moz-appearance: none;
  appearance: none;
  border: 2px solid #666;
  border-radius: 50%;
  transition: all 0.3s ease;
  position: relative;
  cursor: pointer;
  flex-shrink: 0;
}

.radio-option input[type="radio"]:checked {
  background-color: #ffd700;
  border-color: #ffd700;
  box-shadow: 0 0 10px rgba(218, 165, 32, 0.8);
}

.radio-option input[type="radio"]:checked:before {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: 10px;
  height: 10px;
  background-color: #000;
  border-radius: 50%;
  transform: translate(-50%, -50%);
}

.disabled-option {
  opacity: 0.5;
  cursor: not-allowed;
}

.label-content {
  display: flex;
  flex-direction: column;
}

.label-text {
  font-weight: 600;
  color: #fff;
  font-size: 1rem; /* Asegura el tamaño de la fuente */
}

.description {
  font-size: 0.9rem;
  color: #aaa;
  margin-top: 4px;
}

.coming-soon {
  font-size: 0.8rem;
  color: #888;
  margin-left: 5px;
}

.image-upload {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.custom-file-upload {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  padding: 1rem 1.5rem;
  background-color: #1a1a1a;
  color: #ffd700;
  border: 2px dashed #ffd700;
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.3s ease;
  font-weight: 600;
  text-align: center; /* Alineación del texto para móviles */
}

.custom-file-upload svg {
  width: 1.5rem;
  height: 1.5rem;
}

.custom-file-upload:hover {
  background-color: #222;
  border-color: #fff;
  transform: scale(1.02);
}

.hidden-input {
  display: none;
}

.image-preview-container {
  display: flex;
  justify-content: center;
  align-items: center;
  background-color: #222;
  padding: 1rem;
  border-radius: 10px;
  border: 1px solid #333;
}

.image-preview {
  width: 100%;
  max-width: 250px;
  height: auto;
  border-radius: 8px;
  object-fit: contain;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.3);
}

.submit-group {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 1rem;
  margin-top: 2rem;
}

.promo-text {
  color: #aaa;
  text-align: center;
  font-size: 0.9rem;
  line-height: 1.4;
}

.promo-text strong {
  color: #fff;
  font-size: 1.1rem;
  letter-spacing: 0.5px;
}

.error-message {
  color: #ff6b6b;
  font-weight: bold;
  margin-top: 0.5rem;
  font-size: 0.9rem;
}

.limit-info {
  color: #ffd700;
  font-size: 1.2rem;
  font-weight: bold;
  margin-top: 5px;
}

.map-placeholder {
  border: 2px dashed #444;
  padding: 2rem;
  text-align: center;
  color: #666;
  border-radius: 10px;
  font-style: italic;
  font-size: 0.9rem;
}

.char-counter {
  display: block;
  text-align: right;
  font-size: 0.8rem;
  color: #888;
  margin-top: 5px;
}

/*
  ==========================================
  MEDIA QUERIES PARA PC Y TABLET
  ==========================================
*/
@media (min-width: 768px) {
  .tournament-creation-page {
    padding: 20px;
  }

  .form-container {
    margin-top: 50px;
    border: 1px solid black;
    padding: 20px;
    box-shadow: 8px 8px 20px rgba(0, 0, 0, 0.6);
  }

  .form-title {
    font-size: 2.5rem;
    margin-bottom: 2rem;
  }
  
  .btn-back {
    top: 0;
    left: 0;
  }
  
  .location-group {
    flex-direction: row; /* Vuelve a ser fila en PC */
  }

  .btn-location {
    width: auto; /* El botón recupera su tamaño automático */
  }
  
  .custom-file-upload {
    text-align: left; /* Alineación del texto a la izquierda en PC */
  }
}
</style>