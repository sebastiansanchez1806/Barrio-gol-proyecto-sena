<template>
  <div class="crear-partido-container">
    <button @click="volver" class="btn-volver">
      <div class="btn-volver-content">
        <i class="icon-arrow">←</i> 
        <span>Volver</span>
      </div>
    </button>
    
    <div class="header-section">
      <h1 class="titulo-principal">⚽ BARRIO GOL</h1>
      <div class="subtitulo">Crear Nuevo Partido</div>
    </div>
    <div class="formulario">
      <form @submit.prevent="mostrarModalConfirmacion">
        <div class="seccion">
          <h3 class="titulo-seccion">📋 Información Básica</h3> 
          <div class="campo">
            <label for="name">⚽ Nombre del Partido *</label>
            <input 
              type="text" 
              id="name" 
              v-model="form.name" 
              placeholder="Ej: Clásico del Barrio - máximo 40 caracteres" 
              maxlength="40"
              required 
            />
            <small class="contador-caracteres" :class="{ 'error': form.name.length === 40 }">
              {{ form.name.length }}/40 caracteres máximo
            </small>
          </div>
          <div class="fila-campos">
            <div class="campo">
              <label for="dia">📅 Fecha *</label>
              <input type="date" id="dia" v-model="form.dia" required />
            </div>
            <div class="campo">
              <label for="hora">⏰ Hora *</label>
              <input type="time" id="hora" v-model="form.hora" required />
            </div>
          </div>
          <div class="campo">
            <label for="apuesta">💰 Apuesta Total *</label>
            <div class="input-con-icono">
              <span class="icono-moneda">$</span>
              <input
                type="number"
                id="apuesta"
                v-model.number="form.apuesta"
                min="100"
                step="100"
                placeholder="10,000"
                @input="formatearApuesta"
                required
              />
            </div>
            <small v-if="apuestaFormateada" class="texto-apuesta">{{ apuestaFormateada }}</small>
          </div>
        </div>
        <div class="seccion">
          <h3 class="titulo-seccion">⚽ Modalidad y Reglas</h3>
          <div class="campo">
            <label for="tipo_futbol">🏟️ Modalidad *</label>
            <select id="tipo_futbol" v-model="form.tipo_futbol" required>
              <option disabled value="">Seleccione una modalidad</option>
              <option value="futbol 11">⚽ Fútbol 11</option>
              <option value="Fútbol Sala (Futsal)">🏟️ Fútbol Sala (Futsal)</option>
              <option value="Fútbol 7">🥅 Fútbol 7</option>
              <option value="Fútbol Playa">🏖️ Fútbol Playa</option>
              <option value="Fútbol Indoor">🏢 Fútbol Indoor</option>
            </select>
            <p v-if="descripcionModalidad()" class="descripcion-modalidad">
              {{ descripcionModalidad() }}
            </p>
          </div>
          <div class="campo">
            <label for="reglas">📜 Reglas del Partido *</label>
            <textarea 
              id="reglas" 
              v-model="form.reglas" 
              rows="4" 
              placeholder="Especifica las reglas especiales, duración, faltas, etc."
              required
            ></textarea>
          </div>
        </div>
        <div class="seccion">
          <h3 class="titulo-seccion">📍 Ubicación del Partido</h3>
          <div class="campo">
            <label for="lugar">🏟️ Lugar Específico *</label>
            <input 
              type="text" 
              id="lugar" 
              v-model="form.lugar" 
              placeholder="Ej: Cancha 3, Polideportivo Central"
              required
            />
          </div>
          <div class="campo">
            <label for="como_llegar">🗺️ Cómo llegar *</label>
            <textarea 
              id="como_llegar" 
              v-model="form.como_llegar" 
              rows="3" 
              placeholder="Describe las indicaciones para llegar al lugar"
              required
            ></textarea>
          </div>
          <div class="campo">
            <label>📱 Ubicación GPS *</label>
            <div class="opciones-ubicacion">
              <label class="opcion-radio">
                <input 
                  type="radio" 
                  name="tipoUbicacion" 
                  value="actual" 
                  v-model="tipoUbicacion"
                  @change="cambiarTipoUbicacion"
                />
                <span>📍 Usar mi ubicación actual</span>
              </label>
              <label class="opcion-radio">
                <input 
                  type="radio" 
                  name="tipoUbicacion" 
                  value="mapa" 
                  v-model="tipoUbicacion"
                  @change="cambiarTipoUbicacion"
                />
                <span>🗺️ Seleccionar en el mapa</span>
              </label>
            </div>
            <div v-if="tipoUbicacion === 'actual'" class="ubicacion-actual">
              <input
                type="text"
                v-model="form.ubicacionpartido"
                placeholder="Tu ubicación aparecerá aquí"
                readonly
                required
              />
              <button type="button" @click="obtenerUbicacionActual" class="btn-ubicacion">
                📍 Obtener mi ubicación
              </button>
            </div>
            <div v-if="tipoUbicacion === 'mapa'" class="ubicacion-mapa">
              <div class="busqueda-direccion">
                <input
                  type="text"
                  v-model="direccionBusqueda"
                  placeholder="Buscar dirección o lugar..."
                  @keyup.enter="buscarDireccion"
                />
                <button type="button" @click="buscarDireccion" class="btn-buscar">
                  🔍 Buscar
                </button>
              </div>
              <div class="mapa-container">
                <div class="mapa-placeholder">
                  <div class="mapa-icono">🗺️</div>
                  <p>Haz clic en el mapa para seleccionar ubicación</p>
                  <small>(Próximamente disponible)</small>
                </div>
              </div>
              <input
                type="text"
                v-model="form.ubicacionpartido"
                placeholder="Coordenadas seleccionadas aparecerán aquí"
                readonly
                required
              />
            </div>
          </div>
        </div>
        <div class="seccion">
          <h3 class="titulo-seccion">🖼️ Imágenes del Partido</h3>
          
          <div class="fila-campos">
            <div class="campo campo-archivo">
              <label for="logo_partido">🏆 Logo del Partido *</label>
              <div class="upload-container">
                <input 
                  type="file" 
                  id="logo_partido" 
                  @change="onFileChangeLogo" 
                  accept="image/*"
                  required 
                />
                <label for="logo_partido" class="upload-label">
                  <div class="upload-icon">📁</div>
                  <span>Seleccionar logo</span>
                </label>
              </div>
              <div v-if="logoPartidoPreview" class="preview-container">
                <img :src="logoPartidoPreview" alt="Vista previa del logo" class="preview-img" />
                <button type="button" @click="eliminarLogo" class="btn-eliminar">✕</button>
              </div>
            </div>
            <div class="campo campo-archivo">
              <label for="imagen_cancha">🏟️ Imagen de la Cancha *</label>
              <div class="upload-container">
                <input 
                  type="file" 
                  id="imagen_cancha" 
                  @change="onFileChangeCancha" 
                  accept="image/*"
                  required 
                />
                <label for="imagen_cancha" class="upload-label">
                  <div class="upload-icon">📁</div>
                  <span>Seleccionar imagen</span>
                </label>
              </div>
              <div v-if="imagenCanchaPreview" class="preview-container">
                <img :src="imagenCanchaPreview" alt="Vista previa de la cancha" class="preview-img" />
                <button type="button" @click="eliminarImagenCancha" class="btn-eliminar">✕</button>
              </div>
            </div>
          </div>
        </div>
        <div class="acciones">
          <button
            type="button"
            @click="solicitarArbitro"
            class="btn-arbitro"
          >
            👨‍⚖️ Solicitar Árbitro
          </button>
          <button
            type="submit"
            :disabled="!tieneEquipo || !ubicacionValida || !formularioValido"
            :class="{ 'boton-desactivado': !tieneEquipo || !ubicacionValida || !formularioValido }"
            class="btn-crear"
          >
            ⚽ Crear Partido
          </button>
        </div>
      </form>
    </div>
    <div v-if="mostrarModal" class="modal-overlay" @click="cerrarModal">
      <div class="modal-container" @click.stop>
        <div class="modal-header">
          <h2>⚽ Confirmar Creación de Partido</h2>
          <button @click="cerrarModal" class="btn-cerrar-modal">✕</button>
        </div>
        <div class="modal-body">
          <div class="info-partido">
            <div class="info-item">
              <span class="info-label">🏆 Partido:</span>
              <span class="info-valor">{{ form.name }}</span>
            </div>
            <div class="info-fila">
              <div class="info-item">
                <span class="info-label">📅 Fecha:</span>
                <span class="info-valor">{{ formatearFecha(form.dia) }}</span>
              </div>
              <div class="info-item">
                <span class="info-label">⏰ Hora:</span>
                <span class="info-valor">{{ form.hora }}</span>
              </div>
            </div>
            <div class="info-item">
              <span class="info-label">💰 Apuesta:</span>
              <span class="info-valor destacado">{{ apuestaFormateada }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">🏟️ Modalidad:</span>
              <span class="info-valor">{{ form.tipo_futbol }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">📍 Lugar:</span>
              <span class="info-valor">{{ form.lugar }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">📜 Reglas:</span>
              <span class="info-valor">{{ form.reglas }}</span>
            </div>
            <div v-if="logoPartidoPreview || imagenCanchaPreview" class="imagenes-preview">
              <div v-if="logoPartidoPreview" class="imagen-modal">
                <label>🏆 Logo:</label>
                <img :src="logoPartidoPreview" alt="Logo" />
              </div>
              <div v-if="imagenCanchaPreview" class="imagen-modal">
                <label>🏟️ Cancha:</label>
                <img :src="imagenCanchaPreview" alt="Cancha" />
              </div>
            </div>
          </div>
        </div>
        <div class="modal-footer">
          <button @click="cerrarModal" class="btn-cancelar">
            ❌ Cancelar
          </button>
          <button @click="confirmarCreacion" class="btn-confirmar">
            ✅ Confirmar Creación
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
<script>
<<<<<<< HEAD:Frond-end/Barrio/src/components/crearpartido.vue
import Headerapp from "@/components/Headerapp.vue";
import { computed } from "vue";
=======

import Headerapp from "../layout/Headerapp.vue";
import headermobile from "../layout/headermobile.vue";
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/partidos/crearpartido.vue
import { useUsuarios } from "@/stores/usuario";
import Swal from 'sweetalert2';
export default {
  name: "CrearPartido",
  components: {
    Headerapp,
  },
  setup() {
    const usuariosStore = useUsuarios();
    const tieneEquipo = computed(() => usuariosStore.usuario.equipo_tiene > 0);
    return {
      usuariosStore,
      tieneEquipo,
    };
  },
  data() {
    return {
      logoPartidoPreview: null,
      imagenCanchaPreview: null,
      apuestaFormateada: "",
      tipoUbicacion: "",
      direccionBusqueda: "",
      direccionSeleccionada: "",
      mapaInicializado: false,
      mostrarModal: false,
      form: {
        name: "",
        hora: "",
        dia: "",
        apuesta: null,
        tipo_futbol: "",
        estado_partido: "pendiente",
        ganador: "",
        ubicacionpartido: "",
        equipo_local: "",
        reglas: "",
        como_llegar: "",
        lugar: "",
      },
      logoPartido: null,
      imagenCancha: null,
    };
  },
  computed: {
    ubicacionValida() {
      return this.form.ubicacionpartido && this.form.ubicacionpartido.trim() !== "";
    },
    formularioValido() {
      return (
        this.form.name.trim() !== "" && 
        this.form.name.length <= 40 &&
        this.form.hora &&
        this.form.dia &&
        this.form.apuesta >= 100 &&
        this.form.tipo_futbol &&
        this.form.reglas.trim() !== "" &&
        this.form.como_llegar.trim() !== "" &&
        this.form.lugar.trim() !== "" &&
        this.logoPartido &&
        this.imagenCancha &&
        this.ubicacionValida
      );
    }
  },
  mounted() {
    // SOLUCIÓN AL FONDO NEGRO USANDO LOS HOOKS DE VUE Y COMPROBANDO BACKGROUND DE BODY
    document.body.style.backgroundColor = '#000000';
    document.body.style.backgroundImage = 'none';
  },
  beforeUnmount() {
    // Limpiar el estilo del body al salir
    document.body.style.backgroundColor = '';
    document.body.style.backgroundImage = '';
  },
  methods: {
    onFileChangeLogo(event) {
      const file = event.target.files[0];
      this.logoPartido = file;
      if (file) {
        this.logoPartidoPreview = URL.createObjectURL(file);
      }
    },
    onFileChangeCancha(event) {
      const file = event.target.files[0];
      this.imagenCancha = file;
      if (file) {
        this.imagenCanchaPreview = URL.createObjectURL(file);
      }
    },
    eliminarLogo() {
      this.logoPartido = null;
      this.logoPartidoPreview = null;
      document.getElementById('logo_partido').value = '';
    },
    
    eliminarImagenCancha() {
      this.imagenCancha = null;
      this.imagenCanchaPreview = null;
      document.getElementById('imagen_cancha').value = '';
    },
    formatearApuesta() {
      const valor = this.form.apuesta;
      if (valor >= 100) {
        this.apuestaFormateada = `$ ${valor.toLocaleString("es-CO")}`;
      } else {
        this.apuestaFormateada = "";
      }
    },
    
    formatearFecha(fecha) {
      if (!fecha) return "";
      const date = new Date(fecha + "T00:00:00");
      return date.toLocaleDateString("es-CO", {
        weekday: 'long',
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      });
    },
    descripcionModalidad() {
      switch (this.form.tipo_futbol) {
        case "futbol 11":
          return "⚽ 11 jugadores por equipo, cancha grande completa";
        case "Fútbol Sala (Futsal)":
          return "🏟️ 5 jugadores por equipo, cancha pequeña cubierta";
        case "Fútbol 7":
          return "🥅 7 jugadores por equipo, cancha mediana";
        case "Fútbol Playa":
          return "🏖️ 5 jugadores por equipo, se juega en arena";
        case "Fútbol Indoor":
          return "🏢 5 jugadores por equipo, cancha sintética cubierta";
        default:
          return "";
      }
    },
    cambiarTipoUbicacion() {
      this.form.ubicacionpartido = "";
      this.direccionBusqueda = "";
      this.direccionSeleccionada = "";
      
      if (this.tipoUbicacion === 'mapa') {
        this.$nextTick(() => {
          this.inicializarMapa();
        });
      }
    },
    obtenerUbicacionActual() {
      if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
          (position) => {
            const { latitude, longitude } = position.coords;
            this.form.ubicacionpartido = `${latitude}, ${longitude}`;
          },
          (error) => {
            Swal.fire({
              icon: 'error',
              title: '❌ Error de ubicación',
              text: `Error al obtener la ubicación: ${error.message}`,
              confirmButtonColor: '#FFD700',
              background: '#1a1a1a',
              color: '#fff'
            });
          }
        );
      } else {
        Swal.fire({
          icon: 'error',
          title: '❌ Geolocalización no disponible',
          text: 'La geolocalización no es compatible con este navegador.',
          confirmButtonColor: '#FFD700',
          background: '#1a1a1a',
          color: '#fff'
        });
      }
    },
    
    async buscarDireccion() {
      if (!this.direccionBusqueda.trim()) {
        Swal.fire({
          icon: 'warning',
          title: '📍 Dirección requerida',
          text: 'Por favor ingresa una dirección para buscar',
          confirmButtonColor: '#FFD700',
          background: '#1a1a1a',
          color: '#fff'
        });
        return;
      }
      
      try {
        console.log("Buscando:", this.direccionBusqueda);
        Swal.fire({
          icon: 'info',
          title: '🔍 Función en desarrollo',
          text: 'Función de búsqueda en desarrollo. Por favor selecciona directamente en el mapa.',
          confirmButtonColor: '#FFD700',
          background: '#1a1a1a',
          color: '#fff'
        });
      } catch (error) {
        Swal.fire({
          icon: 'error',
          title: '❌ Error de búsqueda',
          text: `Error al buscar la dirección: ${error.message}`,
          confirmButtonColor: '#FFD700',
          background: '#1a1a1a',
          color: '#fff'
        });
      }
    },
    
    inicializarMapa() {
      if (this.mapaInicializado) return;
      this.mapaInicializado = true;
      console.log("Mapa inicializado (placeholder)");
    },
    
    solicitarArbitro() {
      Swal.fire({
        icon: 'info',
        title: '👨‍⚖️ Próximamente',
        text: 'Esta función será agregada próximamente. ¡Podrás solicitar árbitros profesionales para tus partidos!',
        confirmButtonColor: '#FFD700',
        background: '#1a1a1a',
        color: '#fff'
      });
    },
    
    mostrarModalConfirmacion() {
      if (!this.tieneEquipo) {
        Swal.fire({
          icon: 'warning',
          title: '⚠️ Equipo requerido',
          text: 'Debes tener equipo para poder crear partidos',
          confirmButtonColor: '#FFD700',
          background: '#1a1a1a',
          color: '#fff'
        });
        return;
      }
      
      if (!this.ubicacionValida) {
        Swal.fire({
          icon: 'warning',
          title: '⚠️ Ubicación requerida',
          text: 'Debes seleccionar una ubicación para el partido',
          confirmButtonColor: '#FFD700',
          background: '#1a1a1a',
          color: '#fff'
        });
        return;
      }

      if (this.form.name.length > 40) {
        Swal.fire({
          icon: 'warning',
          title: '⚠️ Nombre muy largo',
          text: 'El nombre del partido debe tener máximo 40 caracteres',
          confirmButtonColor: '#FFD700',
          background: '#1a1a1a',
          color: '#fff'
        });
        return;
      }

      if (!this.formularioValido) {
        Swal.fire({
          icon: 'warning',
          title: '⚠️ Formulario incompleto',
          text: 'Por favor completa todos los campos obligatorios',
          confirmButtonColor: '#FFD700',
          background: '#1a1a1a',
          color: '#fff'
        });
        return;
      }
      
      this.mostrarModal = true;
    },
    
    cerrarModal() {
      this.mostrarModal = false;
    },
    
    confirmarCreacion() {
      this.mostrarModal = false;
      this.crearPartido();
    },
    
    volver() {
      this.$router.back();
    },
    
    async crearPartido() {
      try {
        const formData = new FormData();
        this.form.equipo_local = this.usuariosStore.usuario.equipo_tiene;
        for (const key in this.form) {
          formData.append(key, this.form[key]);
        }
        formData.append("Documento_Creador_P", this.usuariosStore.usuario.documento);
        formData.append("correo_usuario", this.usuariosStore.usuario.correo);
        if (this.logoPartido) {
          formData.append("logomatch", this.logoPartido);
        }
        if (this.imagenCancha) {
          formData.append("imagen_cancha", this.imagenCancha);
        }
        
        const response = await fetch("http://localhost:8000/crearPartido", {
          method: "POST",
          body: formData,
        });
        
        const data = await response.json();
        
        if (response.ok) {
          Swal.fire({
            icon: 'success',
            title: '🎉 ¡Partido creado exitosamente!',
            text: 'Tu partido ha sido creado y está listo para recibir desafíos',
            confirmButtonColor: '#FFD700',
            background: '#1a1a1a',
            color: '#fff'
          }).then(() => {
            this.$router.push("/partidos_creados");
          });
        } else {
          Swal.fire({
            icon: 'error',
            title: '❌ Error al crear partido',
            text: `Error: ${JSON.stringify(data.detail || "Desconocido")}`,
            confirmButtonColor: '#FFD700',
            background: '#1a1a1a',
            color: '#fff'
          });
        }
      } catch (error) {
        Swal.fire({
          icon: 'error',
          title: '❌ Error de conexión',
          text: `Error de red: ${error.message}`,
          confirmButtonColor: '#FFD700',
          background: '#1a1a1a',
          color: '#fff'
        });
      }
    },
  },
};
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

* {
  box-sizing: border-box;
}

.crear-partido-container {
  /* Fondo negro y cubrimiento de pantalla */
  background: #000000; 
  color: #fff;
  min-height: 100vh;
  width: 100vw; 
  padding: 1rem;
  font-family: 'Poppins', sans-serif;
  position: relative;
  background-attachment: fixed;
}

.crear-partido-container::before {
  content: none; 
}

/* ----------------------------------- */
/* --- BOTÓN VOLVER FIJO EN ESQUINA (ORIGINAL Y COMPLETO) --- */
/* ----------------------------------- */
.btn-volver {
  position: fixed; /* Posición fija para que no se mueva con el scroll */
  left: 20px; 
  top: 20px; 
  transform: none; 
  background: linear-gradient(135deg, #FFD700 0%, #FFA500 50%, #FF8C00 100%);
  color: #000;
  border: none;
  border-radius: 25px;
  font-weight: 700;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94);
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.4),
              0 4px 15px rgba(0, 0, 0, 0.3),
              inset 0 2px 4px rgba(255, 255, 255, 0.3);
  overflow: hidden;
  z-index: 100; /* Alto z-index para estar siempre encima */
}

.btn-volver::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.4), transparent);
  transition: left 0.6s;
}

.btn-volver:hover::before {
  left: 100%;
}

.btn-volver-content {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 14px 24px;
  position: relative;
  z-index: 2;
}

.btn-volver:hover {
  transform: translateY(-3px) scale(1.05); 
  box-shadow: 0 12px 35px rgba(255, 215, 0, 0.6),
              0 6px 20px rgba(0, 0, 0, 0.4),
              inset 0 2px 6px rgba(255, 255, 255, 0.4);
  background: linear-gradient(135deg, #FFA500 0%, #FFD700 50%, #FFFF00 100%);
}

.btn-volver:active {
  transform: translateY(-1px) scale(1.02);
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.5),
              0 3px 10px rgba(0, 0, 0, 0.3),
              inset 0 1px 3px rgba(255, 255, 255, 0.3);
}

.icon-arrow {
  font-size: 1.3rem;
  font-weight: bold;
  transition: transform 0.3s ease;
}

.btn-volver:hover .icon-arrow {
  transform: translateX(-3px);
}
/* --- FIN BOTÓN VOLVER --- */

.header-section {
  position: relative;
  z-index: 2;
  text-align: center;
  margin-bottom: 2rem;
  padding: 1rem 0;
  /* Espacio extra para que el título no se solape con el botón fijo */
  padding-top: 60px; 
}

.titulo-principal {
  font-size: 3rem;
  font-weight: 700;
  color: #FFD700;
  margin: 0.5rem 0;
  text-shadow: 0 0 20px rgba(255, 215, 0, 0.5);
  letter-spacing: 2px;
}

.subtitulo {
  font-size: 1.2rem;
  color: #ccc;
  font-weight: 300;
  margin-bottom: 1rem;
}

.formulario {
  background: rgba(26, 26, 26, 0.95);
  border: 2px solid rgba(255, 215, 0, 0.3);
  border-radius: 20px;
  padding: 2.5rem;
  max-width: 800px;
  margin: 0 auto;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5), 
              0 0 30px rgba(255, 215, 0, 0.1);
  backdrop-filter: blur(10px);
  position: relative;
  z-index: 2;
}

.seccion {
  margin-bottom: 2.5rem;
  padding: 1.5rem;
  border: 1px solid rgba(255, 215, 0, 0.2);
  border-radius: 15px;
  background: rgba(0, 0, 0, 0.3);
}

.titulo-seccion {
  color: #FFD700;
  font-size: 1.3rem;
  font-weight: 600;
  margin-bottom: 1.5rem;
  text-align: center;
  text-transform: uppercase;
  letter-spacing: 1px;
  border-bottom: 2px solid rgba(255, 215, 0, 0.3);
  padding-bottom: 0.5rem;
}

.campo {
  margin-bottom: 1.5rem;
  display: flex;
  flex-direction: column;
}

.fila-campos {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
}

@media (max-width: 768px) {
  .fila-campos {
    grid-template-columns: 1fr;
  }
}

label {
  margin-bottom: 0.8rem;
  font-weight: 600;
  color: #FFD700;
  font-size: 1rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.contador-caracteres {
  margin-top: 0.5rem;
  color: #ccc;
  font-size: 0.85rem;
}

.contador-caracteres.error {
  color: #ff4444;
  font-weight: 600;
}

input[type="text"],
input[type="time"],
input[type="date"],
input[type="number"],
select,
textarea {
  padding: 1rem;
  border-radius: 10px;
  border: 2px solid #444;
  background: rgba(42, 42, 42, 0.8);
  color: #fff;
  font-size: 1rem;
  transition: all 0.3s ease;
  backdrop-filter: blur(5px);
}

input:hover,
select:hover,
textarea:hover {
  border-color: #FFD700;
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(255, 215, 0, 0.2);
}

input:focus,
select:focus,
textarea:focus {
  outline: none;
  border-color: #FFD700;
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.4);
  transform: translateY(-2px);
}

.input-con-icono {
  position: relative;
  display: flex;
  align-items: center;
}

.icono-moneda {
  position: absolute;
  left: 15px;
  color: #FFD700;
  font-weight: bold;
  font-size: 1.2rem;
  z-index: 3;
}

.input-con-icono input {
  padding-left: 3rem;
}

.texto-apuesta {
  margin-top: 0.5rem;
  color: #FFD700;
  font-weight: 600;
  font-size: 1.1rem;
}

.descripcion-modalidad {
  margin-top: 0.8rem;
  padding: 1rem;
  background: rgba(255, 215, 0, 0.1);
  border-radius: 8px;
  color: #FFD700;
  font-style: italic;
  border-left: 4px solid #FFD700;
}

.opciones-ubicacion {
  display: flex;
  gap: 2rem;
  margin: 1rem 0;
  flex-wrap: wrap;
}

.opcion-radio {
  display: flex;
  align-items: center;
  gap: 0.8rem;
  cursor: pointer;
  font-weight: 500;
  padding: 1rem;
  background: rgba(0, 0, 0, 0.3);
  border-radius: 10px;
  border: 2px solid transparent;
  transition: all 0.3s ease;
  flex: 1;
  min-width: 200px;
}

.opcion-radio:hover {
  border-color: #FFD700;
  background: rgba(255, 215, 0, 0.1);
}

.opcion-radio input[type="radio"] {
  accent-color: #FFD700;
  transform: scale(1.2);
}

.ubicacion-actual,
.ubicacion-mapa {
  margin-top: 1rem;
  padding: 1.5rem;
  border: 2px solid rgba(255, 215, 0, 0.2);
  border-radius: 15px;
  background: rgba(0, 0, 0, 0.2);
}

.btn-ubicacion,
.btn-buscar {
  margin-top: 1rem;
  padding: 12px 20px;
  background: linear-gradient(45deg, #FFD700, #FFA500);
  color: #000;
  border: none;
  border-radius: 25px;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.3);
}

.btn-ubicacion:hover,
.btn-buscar:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.5);
}

.busqueda-direccion {
  display: flex;
  gap: 1rem;
  margin-bottom: 1rem;
}

.busqueda-direccion input {
  flex: 1;
}

.mapa-container {
  width: 100%;
  height: 250px;
  border: 2px dashed rgba(255, 215, 0, 0.5);
  border-radius: 15px;
  margin: 1rem 0;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(0, 0, 0, 0.2);
  position: relative;
  overflow: hidden;
}

.mapa-placeholder {
  text-align: center;
  color: #FFD700;
}

.mapa-icono {
  font-size: 3rem;
  margin-bottom: 1rem;
  animation: pulse 2s infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 0.7; }
  50% { opacity: 1; }
}

.campo-archivo {
  position: relative;
}

.upload-container {
  position: relative;
  margin-bottom: 1rem;
}

.upload-container input[type="file"] {
  position: absolute;
  opacity: 0;
  width: 100%;
  height: 100%;
  cursor: pointer;
  z-index: 2;
}

.upload-label {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 2rem;
  border: 3px dashed rgba(255, 215, 0, 0.5);
  border-radius: 15px;
  background: rgba(0, 0, 0, 0.2);
  cursor: pointer;
  transition: all 0.3s ease;
  min-height: 120px;
}

.upload-label:hover {
  border-color: #FFD700;
  background: rgba(255, 215, 0, 0.1);
  transform: translateY(-2px);
}

.upload-icon {
  font-size: 2.5rem;
  margin-bottom: 0.5rem;
  color: #FFD700;
}

.upload-label span {
  color: #FFD700;
  font-weight: 600;
  font-size: 1.1rem;
}

.preview-container {
  position: relative;
  display: inline-block;
  margin-top: 1rem;
}

.preview-img {
  max-width: 150px;
  max-height: 150px;
  border-radius: 10px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
  border: 2px solid #FFD700;
}

.btn-eliminar {
  position: absolute;
  top: -10px;
  right: -10px;
  width: 30px;
  height: 30px;
  border-radius: 50%;
  background: #ff4444;
  color: white;
  border: none;
  cursor: pointer;
  font-weight: bold;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
}

.btn-eliminar:hover {
  background: #cc0000;
  transform: scale(1.1);
}

.acciones {
  display: flex;
  gap: 2rem;
  justify-content: center;
  margin-top: 3rem;
  flex-wrap: wrap;
}

.btn-arbitro {
  background: linear-gradient(45deg, #333, #555);
  color: #FFD700;
  border: 2px solid #FFD700;
  padding: 1rem 2rem;
  border-radius: 25px;
  font-weight: 600;
  font-size: 1.1rem;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.2);
}

.btn-arbitro:hover {
  background: linear-gradient(45deg, #FFD700, #FFA500);
  color: #000;
  transform: translateY(-3px);
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.4);
}

.btn-crear {
  background: linear-gradient(45deg, #FFD700, #FFA500);
  color: #000;
  border: none;
  padding: 1rem 2.5rem;
  border-radius: 25px;
  font-weight: 700;
  font-size: 1.2rem;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.3);
  text-transform: uppercase;
  letter-spacing: 1px;
}

.btn-crear:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.5);
  background: linear-gradient(45deg, #FFA500, #FFD700);
}

.boton-desactivado {
  background: #666 !important;
  color: #999 !important;
  cursor: not-allowed !important;
  opacity: 0.5;
  transform: none !important;
  box-shadow: none !important;
}

/* ----------------------------------- */
/* --- MODAL STYLES (Parte 2) --- */
/* ----------------------------------- */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.8);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  backdrop-filter: blur(5px);
}

.modal-container {
  background: linear-gradient(135deg, #1a1a1a 0%, #2a2a2a 100%);
  border: 2px solid #FFD700;
  border-radius: 20px;
  width: 90%;
  max-width: 600px;
  max-height: 90vh;
  overflow-y: auto;
  position: relative;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5),
              0 0 40px rgba(255, 215, 0, 0.3);
}

.modal-header {
  background: linear-gradient(45deg, #FFD700, #FFA500);
  color: #000;
  padding: 1.5rem 2rem;
  border-radius: 18px 18px 0 0;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.modal-header h2 {
  margin: 0;
  font-size: 1.5rem;
  font-weight: 700;
}

.btn-cerrar-modal {
  background: none;
  border: none;
  color: #000;
  font-size: 1.5rem;
  cursor: pointer;
  width: 35px;
  height: 35px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
}

.btn-cerrar-modal:hover {
  background: rgba(0, 0, 0, 0.1);
  transform: scale(1.1);
}

.modal-body {
  padding: 2rem;
  color: #fff;
}

.info-partido {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.info-fila {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
}

@media (max-width: 600px) {
  .info-fila {
    grid-template-columns: 1fr;
  }
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  padding: 1rem;
  background: rgba(0, 0, 0, 0.3);
  border-radius: 10px;
  border-left: 4px solid #FFD700;
}

.info-label {
  color: #FFD700;
  font-weight: 600;
  font-size: 0.9rem;
}

.info-valor {
  color: #fff;
  font-size: 1rem;
  word-wrap: break-word;
}

.info-valor.destacado {
  color: #FFD700;
  font-weight: 700;
  font-size: 1.2rem;
}

.imagenes-preview {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
  margin-top: 1.5rem;
}

@media (max-width: 500px) {
  .imagenes-preview {
    grid-template-columns: 1fr;
  }
}

.imagen-modal {
  text-align: center;
}

.imagen-modal label {
  color: #FFD700;
  font-weight: 600;
  margin-bottom: 0.5rem;
  display: block;
}

.imagen-modal img {
  max-width: 100%;
  max-height: 120px;
  border-radius: 8px;
  border: 2px solid #FFD700;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
}

.modal-footer {
  padding: 1.5rem 2rem;
  border-top: 1px solid rgba(255, 215, 0, 0.3);
  display: flex;
  justify-content: center;
  gap: 2rem;
  flex-wrap: wrap;
}

.btn-cancelar {
  background: linear-gradient(45deg, #666, #888);
  color: #fff;
  border: 2px solid #888;
  padding: 1rem 2rem;
  border-radius: 25px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.btn-cancelar:hover {
  background: linear-gradient(45deg, #888, #aaa);
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(136, 136, 136, 0.3);
}

.btn-confirmar {
  background: linear-gradient(45deg, #28a745, #20c997);
  color: #fff;
  border: none;
  padding: 1rem 2rem;
  border-radius: 25px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  box-shadow: 0 4px 15px rgba(40, 167, 69, 0.3);
}

.btn-confirmar:hover {
  background: linear-gradient(45deg, #20c997, #28a745);
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(40, 167, 69, 0.4);
}

/* ----------------------------------- */
/* --- RESPONSIVE OPTIMIZED (COMBINED) --- */
/* ----------------------------------- */

/* Responsive (Original media query from part 2) */
@media (max-width: 768px) {
  .crear-partido-container {
    padding: 0.5rem;
  }
  
  .titulo-principal {
    font-size: 2rem; /* Original: 2rem */
  }
  
  .formulario {
    padding: 1.5rem; /* Original: 1.5rem */
  }
  
  .seccion {
    padding: 1rem; /* Original: 1rem */
  }
  
  .acciones {
    flex-direction: column;
    align-items: center;
  }
  
  /* Botón Volver Responsivo (Manteniendo el estilo original de hover/active) */
  .btn-volver {
    top: 10px;
    left: 10px;
  }

  .btn-volver-content {
      padding: 10px 18px; /* Original: 10px 18px */
      gap: 8px; /* Ajuste para reducir */
  }
  
  .header-section {
    padding-top: 60px; 
  }

  .btn-arbitro, .btn-crear {
    width: 100%; /* Asegura que los botones se vean bien apilados */
  }
}

/* NUEVA MEDIA QUERY: MÓVILES MUY PEQUEÑOS (<450px) */
/* Reducción drástica de tamaños para 100% responsive en pantallas estrechas */
@media (max-width: 450px) {
  .titulo-principal {
    font-size: 1.8rem;
  }

  .subtitulo {
    font-size: 0.9rem;
  }

  .formulario {
    padding: 1rem;
    border-radius: 15px;
  }

  .titulo-seccion {
    font-size: 1.1rem;
    margin-bottom: 1rem;
  }

  label {
    font-size: 0.9rem;
    margin-bottom: 0.5rem;
  }
  
  input[type="text"],
  input[type="time"],
  input[type="date"],
  input[type="number"],
  select,
  textarea {
    padding: 0.8rem;
    font-size: 0.9rem;
  }
  
  .opcion-radio {
    min-width: 100%; /* Asegura que ocupen todo el ancho si se envuelven */
  }

  .btn-ubicacion, .btn-buscar {
      padding: 10px 15px;
      font-size: 0.9rem;
  }
  
  .preview-img {
    max-width: 80px; 
    max-height: 80px;
  }
  
  .btn-eliminar {
    top: -8px; 
    right: -8px; 
    width: 25px; 
    height: 25px; 
    font-size: 0.8rem; 
  }

  .btn-arbitro,
  .btn-crear {
    width: 100%; 
    padding: 0.8rem 1.5rem;
    font-size: 0.95rem;
  }

  /* Modal */
  .modal-container {
    width: 95%;
  }
  
  .modal-header {
    padding: 1rem 1.2rem;
  }
  
  .modal-header h2 {
    font-size: 1.2rem;
  }
  
  .modal-body {
    padding: 1.2rem;
  }
  
  .info-item {
    padding: 0.8rem;
  }
  
  .info-valor {
    font-size: 0.9rem;
  }
  
  .info-valor.destacado {
    font-size: 1.1rem;
  }

  .modal-footer {
    padding: 1rem;
  }
  
  .btn-cancelar,
  .btn-confirmar {
    padding: 0.8rem 1.5rem;
    font-size: 0.9rem;
  }
}

/* Scrollbar personalizado */
.modal-container::-webkit-scrollbar {
  width: 8px;
}

.modal-container::-webkit-scrollbar-track {
  background: rgba(0, 0, 0, 0.1);
  border-radius: 4px;
}

.modal-container::-webkit-scrollbar-thumb {
  background: #FFD700;
  border-radius: 4px;
}

.modal-container::-webkit-scrollbar-thumb:hover {
  background: #FFA500;
}

/* Animaciones adicionales */
@keyframes slideInUp {
  from {
    transform: translateY(30px);
    opacity: 0;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

.seccion {
  animation: slideInUp 0.6s ease-out;
}

.seccion:nth-child(2) { animation-delay: 0.1s; }
.seccion:nth-child(3) { animation-delay: 0.2s; }
.seccion:nth-child(4) { animation-delay: 0.3s; }
.seccion:nth-child(5) { animation-delay: 0.4s; }
</style>