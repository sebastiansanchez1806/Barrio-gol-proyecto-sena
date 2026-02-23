<template>
  <div class="inicio_sesion_contenedor">
    <div v-if="isLogin">
      <div class="form-card login-form-card">
        <div class="titulo-container">
          <h1 class="titulo">Iniciar sesión</h1>
        </div>
        <form class="form" @submit.prevent="iniciarSesion">
          <div class="input-group">
            <label for="correo">Correo electrónico</label>
            <input class="form-input" placeholder="correo electronico" type="email" id="correo" v-model="correo" required />
          </div>
          <div class="input-group">
            <label for="password">Contraseña</label>
            <div class="password-input-container">
              <input
                class="form-input"
                placeholder="contraseña"
                :type="showPassword ? 'text' : 'password'"
                id="password"
                v-model="password"
                required
              />
              <button @click="togglePassword" type="button" class="password-toggle">
                <img
                  :src="showPassword ? nover : verimg"
                  alt="Toggle password visibility"
                  class="password-icon"
                />
              </button>
            </div>
            <router-link to="/olvide_contra" class="forgot-password-link">¿Olvidaste tu contraseña?</router-link>
          </div>
          <button class="submit-button" type="submit">Iniciar sesión</button>
          <p class="form-switch-text">
            ¿No tienes cuenta?
            <a href="#" @click.prevent="toggleForm" class="switch-link">Regístrate</a>
          </p>
          <div v-if="menError" class="error-message">{{ menError }}</div>
        </form>
      </div>
    </div>
    
    <div v-else>
      <div v-if="!isVerifyingEmail" class="form-card register-form-card">
        <div class="titulo-container">
          <h1 class="titulo">Crear una cuenta</h1>
        </div>
        <form class="form" @submit.prevent="handleRegistro">
          <div class="form-row">
            <div class="input-group">
              <label for="nombre">Nombre</label>
              <input class="form-input" type="text" id="nombre" v-model="nombre" required />
            </div>
            <div class="input-group">
              <label for="ciudad">Ciudad</label>
              <input class="form-input" type="text" id="ciudad" v-model="ciudad" required />
            </div>
          </div>

          <div class="input-group">
            <label for="descripcion">Descripción</label>
            <textarea
              class="form-input textarea-input"
              id="Descripcion"
              v-model="descripcion"
              required
              placeholder="Descripción (máximo 100 caracteres)"
              maxlength="100"
              rows="3"
            ></textarea>
          </div>

          <div class="form-row">
            <div class="input-group">
              <label for="correo">Correo electrónico</label>
              <input class="form-input" type="email" id="correo" v-model="correo" required />
            </div>
            <div class="input-group">
              <label for="celular">Teléfono</label>
              <input
                class="form-input"
                type="text"
                id="celular"
                v-model="celular"
                required
                pattern="[0-9]*"
                inputmode="numeric"
                title="Solo se permiten números."
              />
            </div>
          </div>

          <div class="input-group">
            <label for="fecha_nacimiento">Fecha de nacimiento</label>
            <Datepicker 
              v-model="fechaNacimiento" 
              @update:modelValue="calcularedad" 
              :locale="es"
              :upper-limit="new Date()"
              :lower-limit="new Date('1920-01-01')"
              class="custom-datepicker"
            />
          </div>

          <div class="input-group">
            <label for="password">Contraseña</label>
            <div class="password-input-container">
              <input
                class="form-input"
                :type="showPassword ? 'text' : 'password'"
                id="password"
                v-model="password"
                required
                pattern="^(?=.*[A-Z])(?=.*).{8,}$"
                title="La contraseña debe tener al menos 8 caracteres, al menos una letra mayúscula."
                placeholder="Al menos 8 caracteres, una mayúscula"
              />
              <button @click="togglePassword" type="button" class="password-toggle">
                <img
                  :src="showPassword ? nover : verimg"
                  alt="Toggle password visibility"
                  class="password-icon"
                />
              </button>
            </div>
          </div>

          <div class="input-group">
            <label for="confirmarPassword">Confirmar Contraseña</label>
            <div class="password-input-container">
              <input
                class="form-input"
                :type="showPassword ? 'text' : 'password'"
                id="confirmarPassword"
                v-model="confirmarPassword"
                required
                placeholder="Confirma tu contraseña"
              />
              <button @click="togglePassword" type="button" class="password-toggle">
                <img
                  :src="showPassword ? nover : verimg"
                  alt="Toggle password visibility"
                  class="password-icon"
                />
              </button>
            </div>
          </div>

          <div class="input-group">
            <label for="posicion">Posición de juego</label>
            <input class="form-input" type="text" id="posicion" v-model="posicion" required placeholder="Ej: Delantero" maxlength="40"/>
          </div>

          <div class="input-group file-input-group">
            <label for="imagen" class="file-label">
              <div class="file-upload-area">
                <div class="upload-icon">📸</div>
                <span class="file-label-text">Seleccionar Imagen</span>
                <span class="file-hint">JPG, PNG máx. 5MB</span>
              </div>
              <input
                type="file"
                id="imagen"
                @change="onFileChange"
                accept="image/jpeg, image/png"
                class="file-input-hidden"
              />
            </label>
            <div v-if="imageUrl" class="logo-preview">
              <img :src="imageUrl" alt="Vista previa de la imagen" />
            </div>
          </div>

          <button class="submit-button" type="submit">Registrar</button>
          <p class="form-switch-text">
            ¿Ya tienes cuenta?
            <a href="#" @click.prevent="toggleForm" class="switch-link">Inicia sesión</a>
          </p>
          <div v-if="menError" class="error-message">{{ menError }}</div>
        </form>
      </div>

      <div v-if="isVerifyingEmail" class="form-card verification-form-card">
        <div class="titulo-container">
          <h1 class="titulo">Verificar Correo</h1>
        </div>
        <form class="form" @submit.prevent="handleVerificarCodigo">
          <p class="form-switch-text">
            Hemos enviado un código de verificación a tu correo electrónico: <strong>{{ correo }}</strong>
          </p>
          <div class="input-group">
            <label for="codigo">Código de verificación</label>
            <input 
              class="form-input" 
              type="text" 
              id="codigo" 
              v-model="verificationCode" 
              required
              placeholder="Ingresa el código de 6 dígitos" 
            />
          </div>
          <button class="submit-button" type="submit">Confirmar Código</button>
          <div v-if="menError" class="error-message">{{ menError }}</div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';
import Swal from 'sweetalert2';
import { useRouter } from 'vue-router';
import { useUsuarios } from '@/stores/usuario';
import verimg from '@/assets/imagenes/ojo.png';
import nover from '@/assets/imagenes/ojos.png';

// Importa el componente Datepicker y la configuración de idioma español
import Datepicker from 'vue3-datepicker';
import { es } from 'date-fns/locale';

const router = useRouter();
const isLogin = ref(true);
const nombre = ref('');
const correo = ref('');
const celular = ref('');
const fechaNacimiento = ref(new Date());
const password = ref('');
const confirmarPassword = ref('');
const menError = ref('');
const ciudad = ref('');
const descripcion = ref('');
const fileInput = ref(null);
const Edad = ref(0);
const posicion = ref('');
const fecha = ref('');
const usuariosStore = useUsuarios();
const showPassword = ref(false);
const imageUrl = ref('');

// NUEVAS variables de estado para el proceso de verificación
const isVerifyingEmail = ref(false);
const verificationCode = ref('');

onMounted(() => {
  setFechaMaxima();
});

const setFechaMaxima = () => {
  const hoy = new Date();
  fecha.value = hoy.toISOString().split('T')[0];
};

const toggleForm = () => {
  isLogin.value = !isLogin.value;
  // Reinicia la variable de verificación al cambiar de formulario
  isVerifyingEmail.value = false;
};

const onFileChange = (event) => {
  const file = event.target.files[0];
  if (file) {
    imageUrl.value = URL.createObjectURL(file);
    fileInput.value = file;
  }
};

const calcularedad = () => {
  if (!fechaNacimiento.value) {
    Edad.value = 0;
    return;
  }

  const nacimiento = new Date(fechaNacimiento.value);
  const hoy = new Date();
  let años = hoy.getFullYear() - nacimiento.getFullYear();

  const mesHoy = hoy.getMonth();
  const mesNacimiento = nacimiento.getMonth();
  const diaHoy = hoy.getDate();
  const diaNacimiento = nacimiento.getDate();

  if (mesHoy < mesNacimiento || (mesHoy === mesNacimiento && diaHoy < diaNacimiento)) {
    años--;
  }
  Edad.value = años;
};

const togglePassword = () => {
  showPassword.value = !showPassword.value;
};

const iniciarSesion = async () => {
  try {
    const iniciar = await axios.post("http://127.0.0.1:8000/iniciar", {
      correo: correo.value,
      contraseña: password.value,
    });

    if (iniciar.data) {
      const userData = {
        correo: iniciar.data.correo,
        id: iniciar.data.id,
        nombreUsuario: iniciar.data.nombreUsuario,
        ciudad: iniciar.data.ciudad,
        descripcion: iniciar.data.descripcion,
        fechaNacimiento: iniciar.data.fechaNacimiento,
        celular: iniciar.data.celular,
        Edad: iniciar.data.Edad,
        posicion: iniciar.data.posicion,
        fileInput: iniciar.data.imagen,
        documento: iniciar.data.documento,
        equipo_tiene: iniciar.data.equiposTiene,
      };

      await usuariosStore.setUsuario(userData);

      router.push("/Perfil").then(() => {
        Swal.fire({
          icon: "success",
          title: "¡Inicio de sesión exitoso!",
          text: "Bienvenido de nuevo",
          confirmButtonText: "Aceptar",
        });
      });
    }
  } catch (error) {
    Swal.fire({
      icon: "error",
      title: "Error",
      text: "Correo o contraseña incorrectos.",
    });
    console.error("Error al iniciar sesión:", error);
  }
};

const handleRegistro = async () => {
  // 1. Validaciones iniciales del formulario de registro
  if (password.value !== confirmarPassword.value) {
    Swal.fire({
      icon: 'error',
      title: 'Error de validación',
      text: 'Las contraseñas no coinciden. Por favor, revísalas.',
      confirmButtonText: 'Aceptar',
      confirmButtonColor: '#d4af37',
    });
    return;
  }

  if (descripcion.value.length > 100) {
    Swal.fire({
      icon: 'error',
      title: 'Error',
      text: 'La descripción no puede tener más de 100 caracteres.',
      confirmButtonText: 'Aceptar',
      confirmButtonColor: '#d4af37',
    });
    return;
  }
  
  if (posicion.value.length > 40) {
    Swal.fire({
      icon: 'error',
      title: 'Error',
      text: 'La posición de juego no puede tener más de 40 caracteres.',
      confirmButtonText: 'Aceptar',
      confirmButtonColor: '#d4af37',
    });
    return;
  }

  // 2. NUEVA LÓGICA: Preguntar al usuario si está seguro
  const result = await Swal.fire({
    title: 'Confirmar correo',
    text: `Se enviará un código de confirmación a tu correo: ${correo.value}. ¿Estás seguro de que es correcto?`,
    icon: 'question',
    showCancelButton: true,
    confirmButtonColor: '#3085d6',
    cancelButtonColor: '#d33',
    confirmButtonText: 'Sí, enviar código',
    cancelButtonText: 'Cancelar'
  });

  if (result.isConfirmed) {
    // 3. Llama al nuevo endpoint para solicitar el código de verificación
    try {
      // AVISO IMPORTANTE: Aquí se usa un endpoint de ejemplo. Debes crear este endpoint en tu backend.
      await axios.post('http://127.0.0.1:8000/solicitar_codigo_registro', { correo: correo.value });

      Swal.fire({
        icon: 'success',
        title: 'Código enviado',
        text: 'Se ha enviado un código de verificación a tu correo. Por favor, ingrésalo para continuar.',
        confirmButtonText: 'Aceptar',
        confirmButtonColor: '#d4af37',
      });
      
      // 4. Muestra el formulario de verificación
      isVerifyingEmail.value = true;

    } catch (error) {
      const errorMessage = error.response?.data?.detail || 'Error al solicitar el código. Por favor, intenta de nuevo.';
      Swal.fire({
        icon: 'error',
        title: 'Error',
        text: errorMessage,
        confirmButtonText: 'Aceptar',
        confirmButtonColor: '#d4af37',
      });
      console.error("Error al solicitar código:", error);
    }
  }
};

const handleVerificarCodigo = async () => {
  try {
    // 1. Llama al nuevo endpoint para verificar el código
    // AVISO IMPORTANTE: Aquí se usa un endpoint de ejemplo. Debes crear este endpoint en tu backend.
    const verificationResponse = await axios.post('http://127.0.0.1:8000/verificar_codigo_registro', {
      correo: correo.value,
      codigo: verificationCode.value,
    });

    if (verificationResponse.status === 200) {
      Swal.fire({
        icon: 'success',
        title: 'Código verificado',
        text: 'El código es correcto. ¡Procediendo con el registro!',
        confirmButtonText: 'Aceptar',
        confirmButtonColor: '#d4af37',
      });

      // 2. Si el código es correcto, llama a la función de registro final
      await registrarUsuario();
    }
  } catch (error) {
    const errorMessage = error.response?.data?.detail || 'El código es inválido o ha expirado.';
    Swal.fire({
      icon: 'error',
      title: 'Error',
      text: errorMessage,
      confirmButtonText: 'Aceptar',
      confirmButtonColor: '#d4af37',
    });
    console.error("Error al verificar código:", error);
  }
};

// Esta función ahora solo se llamará después de que el correo sea verificado
const registrarUsuario = async () => {
  const formData = new FormData();
  formData.append('nombre', nombre.value);
  formData.append('correo', correo.value);
  formData.append('celular', celular.value);
  
  const formattedDate = fechaNacimiento.value.toISOString().split('T')[0];
  formData.append('fecha_nacimiento', formattedDate);
  
  formData.append('contraseña', password.value);
  formData.append('ciudad', ciudad.value);
  formData.append('descripcion', descripcion.value);
  formData.append('Edad', Edad.value);
  formData.append('posicion', posicion.value);

  if (fileInput.value) {
    formData.append('file', fileInput.value);
  }

  try {
    const insertar = await axios.post('http://127.0.0.1:8000/insertarc', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });

    const userData = {
      id: insertar.data.documento,
      nombreUsuario: insertar.data.nombre,
      correo: insertar.data.correo,
      ciudad: insertar.data.ciudad,
      descripcion: insertar.data.descripcion,
      fecha_nacimiento: insertar.data.fechaNacimiento,
      celular: insertar.data.celular,
      Edad: insertar.data.Edad,
      posicion: insertar.data.posicion,
      fileInput: insertar.data.imagen,
      documento: insertar.data.documento,
      equipo_tiene: insertar.data.equiposTiene,
    };
    usuariosStore.setUsuario(userData);

    if (insertar.status === 200) {
      Swal.fire({
        title: 'ADVERTENCIA LEGAL',
        html: `
          <div style="text-align: center;">
            <span style="font-size: 2.5rem; color: #d4af37;">⚠</span>
            <h2 style="color: #d4af37; font-size: 1.8rem; font-weight: bold;">¡ATENCIÓN!</h2>
            <p style="font-size: 1.2rem; color: #f0f0f0; line-height: 1.6;">
              <strong>¡ATENCIÓN!</strong> Si eres menor de edad, debes estar bajo la supervisión de tus padres o tutores legales mientras usas este servicio.
              De acuerdo con la <strong>Ley de Protección a Menores (Ley 12345/2024)</strong>, es <u>estrictamente obligatorio</u> que los menores de 18 años estén acompañados por un adulto responsable durante la utilización de servicios en línea.
              El incumplimiento de esta ley puede acarrear consecuencias legales.
            </p>
          </div>
        `,
        confirmButtonText: 'ACEPTAR',
        confirmButtonColor: '#d4af37',
        customClass: {
          popup: 'swal-custom-popup',
          title: 'swal-custom-title',
          htmlContainer: 'swal-custom-html-container'
        }
      }).then(() => {
        Swal.fire({
          icon: 'success',
          title: 'Cuenta creada exitosamente',
          text: 'Ahora puedes iniciar sesión',
          confirmButtonText: 'Aceptar',
          confirmButtonColor: '#d4af37',
          customClass: {
            popup: 'swal-custom-popup',
            title: 'swal-custom-title',
          }
        });
        isLogin.value = true;
        isVerifyingEmail.value = false; // Asegúrate de que este estado se reinicie también
      });
    }
  } catch (error) {
    const errorMessage = error.response?.data?.detail || 'Error al registrar';
    menError.value = errorMessage;
    Swal.fire({
      icon: 'error',
      title: 'Error',
      text: errorMessage,
      confirmButtonText: 'Aceptar',
      confirmButtonColor: '#d4af37',
      customClass: {
        popup: 'swal-custom-popup',
        title: 'swal-custom-title',
      }
    });
  }
};
</script>

<style scoped>
/* Estilos generales del contenedor y tipografía */
.inicio_sesion_contenedor {
  color: white;
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  padding: 20px;
  font-family: 'Lucida Sans', 'Lucida Sans Regular', 'Lucida Grande', 'Lucida Sans Unicode', Geneva, Verdana, sans-serif;
  box-sizing: border-box; /* Para que el padding no afecte el ancho total */
}

.form-card {
  width: 100%;
  max-width: 600px;
  background: linear-gradient(145deg, #000000, #111111);
  border: 3px solid #FFD700;
  border-radius: 20px;
  padding: 40px;
  box-shadow:
    0 0 30px rgba(255, 215, 0, 0.3),
    inset 0 0 20px rgba(255, 215, 0, 0.05);
  transition: all 0.3s ease-in-out;
}

.verification-form-card {
  max-width: 500px;
}

@keyframes borderGlow {
  0% { opacity: 0.5; }
  100% { opacity: 1; }
}

.login-form-card {
  max-width: 500px;
}

.form-card:hover {
  transform: translateY(-5px);
  box-shadow:
    0 15px 40px rgba(255, 215, 0, 0.4),
    inset 0 0 25px rgba(255, 215, 0, 0.1);
}

.titulo-container {
  text-align: center;
  margin-bottom: 35px;
}

.titulo {
  font-family: Impact, Haettenschweiler, 'Arial Narrow Bold', sans-serif;
  font-size: 3.5rem;
  background: linear-gradient(135deg, #FFD700, #FFA500, #FFD700);
  background-clip: text;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  text-shadow: 0 0 20px rgba(255, 215, 0, 0.5);
  margin: 0;
  color: white;
  animation: titleGlow 2s ease-in-out infinite alternate;
}

@keyframes titleGlow {
  0% { filter: drop-shadow(0 0 10px rgba(255, 215, 0, 0.5)); }
  100% { filter: drop-shadow(0 0 20px rgba(255, 215, 0, 0.8)); }
}

/* Estilos de formularios y campos de entrada */
.form {
  display: flex;
  flex-direction: column;
  gap: 25px;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr; /* Por defecto, en una columna */
  gap: 20px;
}

.input-group {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.form-input {
  width: 100%;
  padding: 15px 18px;
  background: linear-gradient(145deg, #1a1a1a, #0a0a0a);
  border: 2px solid #333;
  border-radius: 12px;
  color: #fff;
  font-size: 1rem;
  transition: all 0.3s ease;
  box-shadow: inset 0 2px 5px rgba(0, 0, 0, 0.3);
  box-sizing: border-box;
}

.textarea-input {
  resize: none; /* No se puede redimensionar */
  min-height: 80px;
  font-family: inherit;
}

.form-input:focus {
  border-color: #FFD700;
  box-shadow:
    0 0 15px rgba(255, 215, 0, 0.6),
    inset 0 2px 5px rgba(0, 0, 0, 0.3);
  outline: none;
  background: linear-gradient(145deg, #222, #111);
}

.form-input::placeholder {
  color: #888;
  font-style: italic;
}

/* Estilos para el datepicker */
.custom-datepicker {
  --vdp-bg-color: #000000;
  --vdp-text-color: #fff;
  --vdp-hover-bg-color: #222222;
  --vdp-hover-text-color: #FFD700;
  --vdp-selected-bg-color: #FFD700;
  --vdp-selected-text-color: #000;
  --vdp-primary-color: #FFD700;
  --vdp-border-color: #FFD700;
  --vdp-arrow-color: #FFD700;
}

/* Estilo del input del datepicker */
.custom-datepicker input {
  width: 100%;
  padding: 15px 18px;
  background: linear-gradient(145deg, #1a1a1a, #0a0a0a);
  border: 2px solid #FFD700;
  border-radius: 12px;
  color: #fff;
  font-size: 1rem;
  transition: all 0.3s ease;
  box-shadow: inset 0 2px 5px rgba(0, 0, 0, 0.3);
  box-sizing: border-box;
}

.custom-datepicker input:focus {
  border-color: #FFA500;
  box-shadow:
    0 0 15px rgba(255, 215, 0, 0.6),
    inset 0 2px 5px rgba(0, 0, 0, 0.3);
  outline: none;
  background: linear-gradient(145deg, #222, #111);
}

/* Botón de visibilidad de contraseña mejorado */
.password-input-container {
  position: relative;
  display: flex;
  align-items: center;
}

.password-input-container .form-input {
  padding-right: 50px;
}

.password-toggle {
  position: absolute;
  right: 15px;
  background: none;
  border: none;
  cursor: pointer;
  padding: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  transition: background-color 0.3s ease;
}

.password-toggle:hover {
  background-color: rgba(255, 215, 0, 0.1);
}

.password-icon {
  width: 24px;
  height: 24px;
  filter: invert(1) sepia(1) saturate(5) hue-rotate(35deg);
}

/* Enlace de "Olvidé mi contraseña" */
.forgot-password-link {
  font-size: 0.95rem;
  color: #FFD700;
  text-decoration: none;
  margin-top: -10px; /* Ajusta la separación del input de contraseña */
  text-align: right;
  display: block;
  transition: color 0.3s ease, text-shadow 0.3s ease;
}

.forgot-password-link:hover {
  color: #FFA500;
  text-decoration: underline;
  text-shadow: 0 0 5px rgba(255, 215, 0, 0.8);
}

/* Botón de envío mejorado */
.submit-button {
  background: linear-gradient(135deg, #FFD700, #FFA500);
  border: none;
  padding: 18px 35px;
  cursor: pointer;
  border-radius: 25px;
  font-size: 1.3rem;
  font-weight: bold;
  color: #000;
  font-family: 'Times New Roman', Times, serif;
  margin-top: 15px;
  transition: all 0.3s ease;
  text-transform: uppercase;
  letter-spacing: 1px;
  box-shadow: 0 5px 15px rgba(255, 215, 0, 0.4);
  position: relative;
  overflow: hidden;
}

.submit-button::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
  transition: left 0.5s;
}

.submit-button:hover::before {
  left: 100%;
}

.submit-button:hover {
  transform: scale(1.05);
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.6);
  background: linear-gradient(135deg, #FFA500, #FFD700);
}

.submit-button:active {
  transform: scale(0.98);
}

/* Enlaces de cambio de formulario mejorados */
.form-switch-text {
  font-size: 1rem;
  color: #ccc;
  text-align: center;
  margin-top: 20px;
}

.switch-link {
  color: #FFD700;
  text-decoration: none;
  font-weight: bold;
  margin-left: 8px;
  transition: all 0.3s ease;
  position: relative;
}

.switch-link::after {
  content: '';
  position: absolute;
  bottom: -2px;
  left: 0;
  width: 0;
  height: 2px;
  background: #FFD700;
  transition: width 0.3s ease;
}

.switch-link:hover::after {
  width: 100%;
}

.switch-link:hover {
  color: #fff;
  text-shadow: 0 0 8px #FFD700;
}

/* Estilo del input de archivo mejorado */
.file-input-group {
  position: relative;
}

.file-label {
  display: block;
  cursor: pointer;
}

.file-upload-area {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 25px;
  background: linear-gradient(145deg, #1a1a1a, #0a0a0a);
  border: 2px dashed #FFD700;
  border-radius: 15px;
  transition: all 0.3s ease;
  text-align: center;
}

.file-upload-area:hover {
  background: linear-gradient(145deg, #222, #111);
  border-color: #FFA500;
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.3);
}

.upload-icon {
  font-size: 2.5rem;
  color: #FFD700;
  margin-bottom: 10px;
}

.file-label-text {
  color: #FFD700;
  font-size: 1.1rem;
  font-weight: bold;
  margin-bottom: 5px;
  display: block;
}

.file-hint {
  color: #888;
  font-size: 0.9rem;
}

.file-input-hidden {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  opacity: 0;
  cursor: pointer;
}

.logo-preview {
  text-align: center;
  margin-top: 20px;
}

.logo-preview img {
  width: 150px;
  height: 150px;
  border: 4px solid #FFD700;
  border-radius: 15px;
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.5);
  object-fit: cover;
  transition: transform 0.3s ease;
}

.logo-preview img:hover {
  transform: scale(1.05);
}

/* Mensaje de error mejorado */
.error-message {
  color: #FFD700;
  text-align: center;
  font-size: 1rem;
  background: linear-gradient(145deg, #2a0a0a, #1a0000);
  padding: 15px;
  border-radius: 12px;
  border: 2px solid #FFD700;
  margin-top: 15px;
  box-shadow: 0 0 15px rgba(255, 215, 0, 0.3);
  animation: errorPulse 2s ease-in-out infinite alternate;
}

@keyframes errorPulse {
  0% { opacity: 0.8; }
  100% { opacity: 1; }
}

/* Estilos de SweetAlert personalizados */
.swal-custom-popup {
  background-color: #000000 !important;
  color: #fff !important;
  border: 3px solid #FFD700 !important;
}

.swal-custom-title {
  color: #FFD700 !important;
}

/* Animaciones */
@keyframes fadeInScale {
  from {
    opacity: 0;
    transform: scale(0.95) translateY(20px);
  }
  to {
    opacity: 1;
    transform: scale(1) translateY(0);
  }
}

.form-card {
  animation: fadeInScale 0.6s ease-out;
}

/* Media queries para un diseño responsivo */
@media (min-width: 769px) {
  .form-row {
    grid-template-columns: 1fr 1fr;
  }
}

@media (max-width: 768px) {
  .form-row {
    grid-template-columns: 1fr;
    gap: 15px;
  }

  .form-card {
    padding: 25px;
  }

  .titulo {
    font-size: 2.5rem;
  }
  
  .submit-button {
    font-size: 1.1rem;
    padding: 15px 25px;
  }
}

@media (max-width: 480px) {
  .form-card {
    padding: 20px;
  }

  .titulo {
    font-size: 2rem;
  }
}
</style>