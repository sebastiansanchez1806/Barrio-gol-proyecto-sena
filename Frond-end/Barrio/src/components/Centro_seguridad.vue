<template>
  <div class="security-container fade-in">
    <div class="navigation-buttons">
      <button v-if="!modo" @click="resetear2" class="button button--back-white">Volver</button>
      <button v-if="modo && modo !== 'informacionPerfil'" @click="resetear" class="button button--cancelar">Cancelar</button>
    </div>
    <br>
    <br>
    <h2 class="title">Centro de Seguridad</h2>
    <p class="subtitle">Gestiona y protege tu información personal.</p>

    <div v-if="!modo" class="button-group">
      <button @click="irAInformacionPerfil" class="button button--main button--info">
        Información del Jugador
      </button>
      <button @click="modo = 'correo'" class="button button--main">Actualizar correo</button>
      <button @click="modo = 'clave'" class="button button--main">Actualizar contraseña</button>
      <button @click="modo = 'celular'" class="button button--main">Actualizar celular</button>
      <button @click="confirmarOlvideClave" :disabled="cargando" class="button button--forgot">
        <span v-if="!cargando">Olvidé mi contraseña</span>
        <span v-else>Cargando...</span>
      </button>
    </div>

    <div v-if="modo === 'correo'" class="form-section fade-in">
      <div v-if="pasoCorreo === 1" class="form-step">
        <label class="label">Ingresa tu contraseña actual:</label>
        <div class="input-group">
          <input :type="verClaveCorreo ? 'text' : 'password'" v-model="password" class="input-field" />
          <button @click="verClaveCorreo = !verClaveCorreo" type="button" class="eye-icon">
            <svg v-if="verClaveCorreo" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 4.5C7 4.5 2.73 7.61 0 12c.76 1.48 1.77 2.8 2.99 3.92L19.01 4.98A13.43 13.43 0 0012 4.5zM22 12c-2.73-4.39-7-7.5-12-7.5-1.92 0-3.76.5-5.38 1.4L20.62 18.6A13.43 13.43 0 0022 12zM12 9c-1.66 0-3 1.34-3 3s1.34 3 3 3 3-1.34 3-3-1.34-3-3-3z"/>
            </svg>
            <svg v-else xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 4.5c5 0 9.27 3.11 12 7.5-2.73 4.39-7 7.5-12 7.5S2.73 16.39 0 12c2.73-4.39 7-7.5 12-7.5zm0 13c3.04 0 5.5-2.46 5.5-5.5S15.04 6.5 12 6.5 6.5 8.96 6.5 12 8.96 17.5 12 17.5zM12 9c1.66 0 3 1.34 3 3s-1.34 3-3 3-3-1.34-3-3 1.34-3 3-3z"/>
            </svg>
          </button>
        </div>
        <button @click="verificarPasswordCorreo" class="button button--continue">Continuar</button>
      </div>

      <div v-else-if="pasoCorreo === 2" class="form-step">
        <label class="label">Nuevo correo:</label>
        <input type="email" v-model="nuevoCorreo" class="input-field" />
        <button @click="enviarCodigoCorreo" class="button button--continue">Enviar código</button>
      </div>

      <div v-else-if="pasoCorreo === 3" class="form-step">
        <label class="label">Ingresa el código recibido:</label>
        <input type="text" v-model="codigoCorreo" class="input-field" />
        <button @click="confirmarCorreo" class="button button--continue">Confirmar</button>
        <button @click="reenviarCodigoCorreo" class="button--resend" :disabled="contadorCorreo > 0">
          {{ contadorCorreo > 0 ? `Reenviar código (${contadorCorreo}s)` : 'Reenviar código' }}
        </button>
      </div>
    </div>

    <div v-if="modo === 'clave'" class="form-section fade-in">
      <div v-if="pasoClave === 1" class="form-step">
        <label class="label">Ingresa tu contraseña actual:</label>
        <div class="input-group">
          <input :type="verClaveActual ? 'text' : 'password'" v-model="passwordClaveActual" class="input-field" />
          <button @click="verClaveActual = !verClaveActual" type="button" class="eye-icon">
            <svg v-if="verClaveActual" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 4.5C7 4.5 2.73 7.61 0 12c.76 1.48 1.77 2.8 2.99 3.92L19.01 4.98A13.43 13.43 0 0012 4.5zM22 12c-2.73-4.39-7-7.5-12-7.5-1.92 0-3.76.5-5.38 1.4L20.62 18.6A13.43 13.43 0 0022 12zM12 9c-1.66 0-3 1.34-3 3s1.34 3 3 3 3-1.34 3-3-1.34-3-3-3z"/>
            </svg>
            <svg v-else xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 4.5c5 0 9.27 3.11 12 7.5-2.73 4.39-7 7.5-12 7.5S2.73 16.39 0 12c2.73-4.39 7-7.5 12-7.5zm0 13c3.04 0 5.5-2.46 5.5-5.5S15.04 6.5 12 6.5 6.5 8.96 6.5 12 8.96 17.5 12 17.5zM12 9c1.66 0 3 1.34 3 3s-1.34 3-3 3-3-1.34-3-3 1.34-3 3-3z"/>
            </svg>
          </button>
        </div>
        <button @click="verificarPasswordClave" class="button button--continue">Verificar</button>
      </div>

      <div v-else-if="pasoClave === 2" class="form-step form-step--success">
        <label class="label">Nueva contraseña:</label>
        <div class="input-group">
          <input :type="verClave ? 'text' : 'password'" v-model="nuevaClave1" class="input-field" />
          <button @click="verClave = !verClave" type="button" class="eye-icon">
            <svg v-if="verClave" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 4.5C7 4.5 2.73 7.61 0 12c.76 1.48 1.77 2.8 2.99 3.92L19.01 4.98A13.43 13.43 0 0012 4.5zM22 12c-2.73-4.39-7-7.5-12-7.5-1.92 0-3.76.5-5.38 1.4L20.62 18.6A13.43 13.43 0 0022 12zM12 9c-1.66 0-3 1.34-3 3s1.34 3 3 3 3-1.34 3-3-1.34-3-3-3z"/>
            </svg>
            <svg v-else xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 4.5c5 0 9.27 3.11 12 7.5-2.73 4.39-7 7.5-12 7.5S2.73 16.39 0 12c2.73-4.39 7-7.5 12-7.5zm0 13c3.04 0 5.5-2.46 5.5-5.5S15.04 6.5 12 6.5 6.5 8.96 6.5 12 8.96 17.5 12 17.5zM12 9c1.66 0 3 1.34 3 3s-1.34 3-3 3-3-1.34-3-3 1.34-3 3-3z"/>
            </svg>
          </button>
        </div>
        <div class="password-criteria">
          <p :class="{'valid': hasUppercase}"><span>✔</span> Falta una mayúscula (A–Z)</p>
          <p :class="{'valid': hasLowercase}"><span>✔</span> Falta una minúscula (a–z)</p>
          <p :class="{'valid': hasNumber}"><span>✔</span> Falta un número (0–9)</p>
          <p :class="{'valid': hasSymbol}"><span>✔</span> Falta un símbolo (!@#$ etc.)</p>
          <p :class="{'valid': isMinLength}"><span>✔</span> Mínimo 8 caracteres</p>
        </div>
        
        <label class="label">Repite la contraseña:</label>
        <div class="input-group">
          <input :type="verClave ? 'text' : 'password'" v-model="nuevaClave2" class="input-field" />
          <button @click="verClave = !verClave" type="button" class="eye-icon">
            <svg v-if="verClave" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 4.5C7 4.5 2.73 7.61 0 12c.76 1.48 1.77 2.8 2.99 3.92L19.01 4.98A13.43 13.43 0 0012 4.5zM22 12c-2.73-4.39-7-7.5-12-7.5-1.92 0-3.76.5-5.38 1.4L20.62 18.6A13.43 13.43 0 0022 12zM12 9c-1.66 0-3 1.34-3 3s1.34 3 3 3 3-1.34 3-3-1.34-3-3-3z"/>
            </svg>
            <svg v-else xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 4.5c5 0 9.27 3.11 12 7.5-2.73 4.39-7 7.5-12 7.5S2.73 16.39 0 12c2.73-4.39 7-7.5 12-7.5zm0 13c3.04 0 5.5-2.46 5.5-5.5S15.04 6.5 12 6.5 6.5 8.96 6.5 12 8.96 17.5 12 17.5zM12 9c1.66 0 3 1.34 3 3s-1.34 3-3 3-3-1.34-3-3 1.34-3 3-3z"/>
            </svg>
          </button>
        </div>
        <button @click="confirmarClave" class="button button--continue">Cambiar</button>
      </div>
    </div>

    <div v-if="modo === 'celular'" class="form-section fade-in">
      <div v-if="pasoCelular === 1" class="form-step">
        <label class="label">Ingresa tu contraseña actual:</label>
        <div class="input-group">
          <input :type="verClaveCelular ? 'text' : 'password'" v-model="passwordCelular" class="input-field" />
          <button @click="verClaveCelular = !verClaveCelular" type="button" class="eye-icon">
            <svg v-if="verClaveCelular" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 4.5C7 4.5 2.73 7.61 0 12c.76 1.48 1.77 2.8 2.99 3.92L19.01 4.98A13.43 13.43 0 0012 4.5zM22 12c-2.73-4.39-7-7.5-12-7.5-1.92 0-3.76.5-5.38 1.4L20.62 18.6A13.43 13.43 0 0022 12zM12 9c-1.66 0-3 1.34-3 3s1.34 3 3 3 3-1.34 3-3-1.34-3-3-3z"/>
            </svg>
            <svg v-else xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 4.5c5 0 9.27 3.11 12 7.5-2.73 4.39-7 7.5-12 7.5S2.73 16.39 0 12c2.73-4.39 7-7.5 12-7.5zm0 13c3.04 0 5.5-2.46 5.5-5.5S15.04 6.5 12 6.5 6.5 8.96 6.5 12 8.96 17.5 12 17.5zM12 9c1.66 0 3 1.34 3 3s-1.34 3-3 3-3-1.34-3-3 1.34-3 3-3z"/>
            </svg>
          </button>
        </div>
        <button @click="continuarCelular" class="button button--continue">Continuar</button>
      </div>
      <div v-else-if="pasoCelular === 2" class="form-step">
        <label class="label">Nuevo número de celular:</label>
        <input type="tel" v-model="nuevoCelular" class="input-field" />
        <button @click="actualizarCelular" class="button button--continue">Actualizar Celular</button>
      </div>
    </div>

    <div v-if="modo === 'olvideClave'" class="form-section fade-in">
      <div v-if="cargando" class="loading-container">
        <div class="spinner"></div>
        <p class="loading-text">Enviando código de recuperación...</p>
      </div>

      <div v-else-if="pasoOlvideClave === 1" class="form-step">
        <p class="info-text">Enviamos un código de verificación a tu correo **{{ enmascararCorreo(correoUsuario) }}**.</p>
        <label class="label">Ingresa el código recibido:</label>
        <input type="text" v-model="codigoOlvideClave" class="input-field" />
        <button @click="confirmarCodigo" class="button button--continue">Verificar código</button>
        <button @click="reenviarCodigoOlvideClave" class="button--resend" :disabled="contadorOlvideClave > 0">
          {{ contadorOlvideClave > 0 ? `Reenviar código (${contadorOlvideClave}s)` : 'Reenviar código' }}
        </button>
      </div>

      <div v-else-if="pasoOlvideClave === 2" class="form-step form-step--success">
        <label class="label">Nueva contraseña:</label>
        <div class="input-group">
          <input :type="verClaveOlvide ? 'text' : 'password'" v-model="nuevaClaveOlvide1" class="input-field" />
          <button @click="verClaveOlvide = !verClaveOlvide" type="button" class="eye-icon">
            <svg v-if="verClaveOlvide" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 4.5C7 4.5 2.73 7.61 0 12c.76 1.48 1.77 2.8 2.99 3.92L19.01 4.98A13.43 13.43 0 0012 4.5zM22 12c-2.73-4.39-7-7.5-12-7.5-1.92 0-3.76.5-5.38 1.4L20.62 18.6A13.43 13.43 0 0022 12zM12 9c-1.66 0-3 1.34-3 3s1.34 3 3 3 3-1.34 3-3-1.34-3-3-3z"/>
            </svg>
            <svg v-else xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 4.5c5 0 9.27 3.11 12 7.5-2.73 4.39-7 7.5-12 7.5S2.73 16.39 0 12c2.73-4.39 7-7.5 12-7.5zm0 13c3.04 0 5.5-2.46 5.5-5.5S15.04 6.5 12 6.5 6.5 8.96 6.5 12 8.96 17.5 12 17.5zM12 9c1.66 0 3 1.34 3 3s-1.34 3-3 3-3-1.34-3-3 1.34-3 3-3z"/>
            </svg>
          </button>
        </div>
        <label class="label">Repite la contraseña:</label>
        <div class="input-group">
          <input :type="verClaveOlvide ? 'text' : 'password'" v-model="nuevaClaveOlvide2" class="input-field" />
          <button @click="verClaveOlvide = !verClaveOlvide" type="button" class="eye-icon">
            <svg v-if="verClaveOlvide" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 4.5C7 4.5 2.73 7.61 0 12c.76 1.48 1.77 2.8 2.99 3.92L19.01 4.98A13.43 13.43 0 0012 4.5zM22 12c-2.73-4.39-7-7.5-12-7.5-1.92 0-3.76.5-5.38 1.4L20.62 18.6A13.43 13.43 0 0022 12zM12 9c-1.66 0-3 1.34-3 3s1.34 3 3 3 3-1.34 3-3-1.34-3-3-3z"/>
            </svg>
            <svg v-else xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 4.5c5 0 9.27 3.11 12 7.5-2.73 4.39-7 7.5-12 7.5S2.73 16.39 0 12c2.73-4.39 7-7.5 12-7.5zm0 13c3.04 0 5.5-2.46 5.5-5.5S15.04 6.5 12 6.5 6.5 8.96 6.5 12 8.96 17.5 12 17.5zM12 9c1.66 0 3 1.34 3 3s-1.34 3-3 3-3-1.34-3-3 1.34-3 3-3z"/>
            </svg>
          </button>
        </div>
        <button @click="confirmarNuevaClaveOlvide" class="button button--continue">Actualizar Contraseña</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, watch } from 'vue';
import Swal from 'sweetalert2';
import { useRouter } from 'vue-router';
import { useUsuarios } from '@/stores/usuario';

const router = useRouter();
const usuariosStore = useUsuarios();
const documento = usuariosStore.usuario?.documento || '0';
const correoUsuario = usuariosStore.usuario?.correo;

const API_BASE_URL = 'http://localhost:8000';

const modo = ref('');
const password = ref('');
const pasoCorreo = ref(1);
const pasoClave = ref(1);
const verClaveCorreo = ref(false);
const verClave = ref(false);
const verClaveActual = ref(false);
const verClaveCelular = ref(false);

const hasUppercase = ref(false);
const hasLowercase = ref(false);
const hasNumber = ref(false);
const hasSymbol = ref(false);
const isMinLength = ref(false);

const nuevoCorreo = ref('');
const codigoCorreo = ref('');
const contadorCorreo = ref(0);
let intervaloCorreo = null;

const passwordClaveActual = ref('');
const nuevaClave1 = ref('');
const nuevaClave2 = ref('');

const pasoCelular = ref(1);
const passwordCelular = ref('');
const nuevoCelular = ref('');

const pasoOlvideClave = ref(0);
const codigoOlvideClave = ref('');
const nuevaClaveOlvide1 = ref('');
const nuevaClaveOlvide2 = ref('');
const verClaveOlvide = ref(false);
const contadorOlvideClave = ref(0);
let intervaloOlvideClave = null;
const cargando = ref(false);

const resetear = () => {
  modo.value = '';
  pasoCorreo.value = 1;
  pasoClave.value = 1;
  pasoCelular.value = 1;
  pasoOlvideClave.value = 0;
  
  password.value = '';
  nuevoCorreo.value = '';
  codigoCorreo.value = '';
  
  passwordClaveActual.value = '';
  nuevaClave1.value = '';
  nuevaClave2.value = '';
  
  passwordCelular.value = '';
  nuevoCelular.value = '';
  
  codigoOlvideClave.value = '';
  nuevaClaveOlvide1.value = '';
  nuevaClaveOlvide2.value = '';
  
  verClaveCorreo.value = false;
  verClaveActual.value = false;
  verClaveCelular.value = false;
  verClave.value = false;
  verClaveOlvide.value = false;
  
  hasUppercase.value = false;
  hasLowercase.value = false;
  hasNumber.value = false;
  hasSymbol.value = false;
  isMinLength.value = false;
  
  clearInterval(intervaloCorreo);
  clearInterval(intervaloOlvideClave);
  contadorCorreo.value = 0;
  contadorOlvideClave.value = 0;
  cargando.value = false;
};

const resetear2 = () => {
  router.push('/actualizar_perfil');
};

const confirmarOlvideClave = async () => {
  const result = await Swal.fire({
    title: '¿Estás seguro?',
    text: "Se enviará un código de recuperación a tu correo electrónico para que puedas restablecer tu contraseña.",
    icon: 'warning',
    showCancelButton: true,
    confirmButtonColor: '#3085d6',
    cancelButtonColor: '#d33',
    confirmButtonText: 'Sí, continuar',
    cancelButtonText: 'No, cancelar'
  });

  if (result.isConfirmed) {
    await iniciarOlvideClave();
  }
};

const iniciarOlvideClave = async () => {
  modo.value = 'olvideClave';
  
  if (!correoUsuario) {
    Swal.fire('Error', 'No se encontró el correo del usuario para la recuperación de contraseña.', 'error');
    return;
  }
  
  await solicitarCodigo(correoUsuario);
};

const verificarPasswordCorreo = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/confirmar_contraseña`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        documento: documento,
        contraseña_actual: password.value,
      }),
    });
    
    const data = await response.json();
    
    if (response.ok) {
      Swal.fire({
        title: '¡Perfecto!',
        text: data.mensaje,
        icon: 'success',
        timer: 2000,
        showConfirmButton: false,
      });
      pasoCorreo.value = 2;
    } else {
      Swal.fire('Error', data.detail || 'Contraseña incorrecta', 'error');
    }
  } catch (error) {
    console.error('Error al conectar con el backend:', error);
    Swal.fire('Error', 'No se pudo conectar con el servidor para confirmar la contraseña. Por favor, verifica que el backend esté funcionando y la URL sea correcta.', 'error');
  }
};

const enviarCodigoCorreo = async () => {
  if (!nuevoCorreo.value) {
    Swal.fire('Error', 'Por favor, ingresa un nuevo correo electrónico.', 'error');
    return;
  }

  try {
    const response = await fetch(`${API_BASE_URL}/solicitar_codigo_cambio_correo`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        documento: documento,
        nuevo_correo: nuevoCorreo.value,
      }),
    });

    const data = await response.json();

    if (response.ok) {
      Swal.fire('¡Enviado!', `Código de verificación enviado a ${nuevoCorreo.value}`, 'success');
      pasoCorreo.value = 3;
      iniciarTimerCorreo();
    } else {
      Swal.fire('Error', data.detail || 'Error al enviar el código de verificación.', 'error');
    }
  } catch (error) {
    console.error('Error al conectar con el backend:', error);
    Swal.fire('Error', 'No se pudo conectar con el servidor. Por favor, verifica que el backend esté funcionando.', 'error');
  }
};

const confirmarCorreo = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/confirmar_cambio_correo`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        documento: documento,
        nuevo_correo: nuevoCorreo.value,
        codigo: codigoCorreo.value,
      }),
    });

    const data = await response.json();

    if (response.ok) {
      Swal.fire('¡Éxito!', data.mensaje, 'success');
      usuariosStore.actualizarPropiedad('correo', nuevoCorreo.value);
      resetear();
    } else {
      Swal.fire('Error', data.detail || 'Código incorrecto o expirado.', 'error');
    }
  } catch (error) {
    console.error('Error al conectar con el backend:', error);
    Swal.fire('Error', 'No se pudo conectar con el servidor. Por favor, verifica que el backend esté funcionando.', 'error');
  }
};

const reenviarCodigoCorreo = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/solicitar_codigo_cambio_correo`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        documento: documento,
        nuevo_correo: nuevoCorreo.value,
      }),
    });

    const data = await response.json();
    if (response.ok) {
      Swal.fire('¡Reenviado!', data.mensaje, 'info');
      iniciarTimerCorreo();
    } else {
      Swal.fire('Error', data.detail || 'Error al reenviar el código.', 'error');
    }
  } catch (error) {
    console.error('Error al conectar con el backend:', error);
    Swal.fire('Error', 'No se pudo conectar con el servidor. Por favor, verifica que el backend esté funcionando.', 'error');
  }
};

const iniciarTimerCorreo = () => {
  contadorCorreo.value = 120;
  clearInterval(intervaloCorreo);
  intervaloCorreo = setInterval(() => {
    contadorCorreo.value--;
    if (contadorCorreo.value <= 0) clearInterval(intervaloCorreo);
  }, 1000);
};

const validatePasswordStrength = (password) => {
  hasUppercase.value = /[A-Z]/.test(password);
  hasLowercase.value = /[a-z]/.test(password);
  hasNumber.value = /[0-9]/.test(password);
  hasSymbol.value = /[!@#$%^&*()_+\-=\[\]{};':"\\|,.<>\/?~` ]/.test(password);
  isMinLength.value = password.length >= 8;
};

watch(nuevaClave1, (newVal) => {
  validatePasswordStrength(newVal);
});

const verificarPasswordClave = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/confirmar_contraseña`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        documento: documento,
        contraseña_actual: passwordClaveActual.value,
      }),
    });
    
    const data = await response.json();
    
    if (response.ok) {
      Swal.fire({
        title: '¡Perfecto!',
        text: data.mensaje,
        icon: 'success',
        timer: 2000,
        showConfirmButton: false,
      });
      pasoClave.value = 2;
      validatePasswordStrength(nuevaClave1.value);
    } else {
      Swal.fire('Error', data.detail || 'Error al confirmar la contraseña actual', 'error');
    }
  }
  catch (error) {
    console.error('Error al conectar con el backend:', error);
    Swal.fire('Error', 'No se pudo conectar con el servidor para confirmar la contraseña. Por favor, verifica que el backend esté funcionando y la URL sea correcta.', 'error');
  }
};

const confirmarClave = async () => {
  if (nuevaClave1.value !== nuevaClave2.value) {
    Swal.fire('Error', 'Las contraseñas nuevas no coinciden.', 'error');
    return;
  }
  
  validatePasswordStrength(nuevaClave1.value);
  if (!hasUppercase.value || !hasLowercase.value || !hasNumber.value || !hasSymbol.value || !isMinLength.value) {
    Swal.fire('Error', 'La nueva contraseña no cumple con todos los requisitos de seguridad. Revisa las indicaciones.', 'error');
    return;
  }
  
  try {
    const response = await fetch(`${API_BASE_URL}/actualizar_contraseña_nueva`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        documento: documento,
        contraseña_nueva: nuevaClave1.value,
      }),
    });
    
    const data = await response.json();
    
    if (response.ok) {
      Swal.fire('¡Éxito!', data.mensaje, 'success');
      resetear();
    } else {
      Swal.fire('Error', data.detail || 'Error al actualizar la contraseña', 'error');
    }
  } catch (error) {
    console.error('Error al conectar con el backend:', error);
    Swal.fire('Error', 'No se pudo conectar con el servidor para actualizar la contraseña. Por favor, verifica que el backend esté funcionando y la URL sea correcta.', 'error');
  }
};

const continuarCelular = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/confirmar_contraseña`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        documento: documento,
        contraseña_actual: passwordCelular.value,
      }),
    });
    
    const data = await response.json();
    
    if (response.ok) {
      Swal.fire({
        title: '¡Perfecto!',
        text: data.mensaje,
        icon: 'success',
        timer: 2000,
        showConfirmButton: false,
      });
      pasoCelular.value = 2;
    } else {
      Swal.fire('Error', data.detail || 'Contraseña incorrecta al confirmar para actualizar celular', 'error');
    }
  } catch (error) {
    console.error('Error al conectar con el backend:', error);
    Swal.fire('Error', 'No se pudo conectar con el servidor para confirmar la contraseña del celular.', 'error');
  }
};

const actualizarCelular = async () => {
  if (!nuevoCelular.value.trim()) {
    Swal.fire('Advertencia', 'Por favor, ingresa el nuevo número de celular.', 'warning');
    return;
  }
  
  if (!correoUsuario) {
    Swal.fire('Error', 'No se pudo obtener el correo del usuario para actualizar el celular.', 'error');
    return;
  }
  
  try {
    const response = await fetch(`${API_BASE_URL}/usuario/actualizar-celular?correo=${correoUsuario}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
      body: new URLSearchParams({
        celular: nuevoCelular.value,
      }).toString(),
    });
    
    const data = await response.json();
    
    if (response.ok) {
      Swal.fire('¡Éxito!', data.message, 'success');
      usuariosStore.actualizarPropiedad('celular', nuevoCelular.value);
      resetear();
    } else {
      Swal.fire('Error', data.detail || 'Error al actualizar el número de celular', 'error');
    }
  } catch (error) {
    console.error('Error al conectar con el backend:', error);
    Swal.fire('Error', 'No se pudo conectar con el servidor para actualizar el celular.', 'error');
  }
};

const solicitarCodigo = async (correo) => {
  cargando.value = true;
  try {
    const response = await fetch(`${API_BASE_URL}/solicitar_codigo`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        correo: correo,
      }),
    });

    const data = await response.json();

    if (response.ok) {
      Swal.fire({
        icon: 'info',
        title: 'Código Enviado',
        text: data.mensaje,
      });
      pasoOlvideClave.value = 1;
      iniciarTimerOlvideClave();
    } else {
      Swal.fire('Error', data.detail || 'Error al solicitar el código.', 'error');
    }
  } catch (error) {
    console.error('Error al conectar con el backend:', error);
    Swal.fire('Error', 'No se pudo conectar con el servidor.', 'error');
  } finally {
    cargando.value = false;
  }
};

const confirmarCodigo = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/verificar_codigo_recuperacion`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        correo: correoUsuario,
        codigo: codigoOlvideClave.value,
      }),
    });
    
    const data = await response.json();
    
    if (response.ok) {
      Swal.fire({
        title: 'Código Correcto',
        text: 'Ahora puedes establecer tu nueva contraseña.',
        icon: 'success',
        timer: 2000,
        showConfirmButton: false,
      });
      pasoOlvideClave.value = 2;
    } else {
      const errorMessage = data.detail && Array.isArray(data.detail) && data.detail[0]?.msg ? data.detail[0].msg : data.detail || 'Error al verificar el código.';
      Swal.fire('Error', errorMessage, 'error');
    }
  } catch (error) {
    console.error('Error al conectar con el backend:', error);
    Swal.fire('Error', 'No se pudo conectar con el servidor para verificar el código.', 'error');
  }
};

const confirmarNuevaClaveOlvide = async () => {
  if (nuevaClaveOlvide1.value !== nuevaClaveOlvide2.value) {
    Swal.fire('Error', 'Las contraseñas no coinciden.', 'error');
    return;
  }
  
  validatePasswordStrength(nuevaClaveOlvide1.value);
  if (!hasUppercase.value || !hasLowercase.value || !hasNumber.value || !hasSymbol.value || !isMinLength.value) {
    Swal.fire('Error', 'La nueva contraseña no cumple con todos los requisitos de seguridad. Revisa las indicaciones.', 'error');
    return;
  }
  
  try {
    const response = await fetch(`${API_BASE_URL}/recuperar_contraseña`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        correo: correoUsuario,
        codigo: codigoOlvideClave.value,
        contraseña_nueva: nuevaClaveOlvide1.value,
      }),
    });
    
    const data = await response.json();
    
    if (response.ok) {
      Swal.fire('¡Éxito!', data.mensaje, 'success');
      resetear();
    } else {
      const errorMessage = data.detail && Array.isArray(data.detail) && data.detail[0]?.msg ? data.detail[0].msg : data.detail || 'Error al actualizar la contraseña.';
      Swal.fire('Error', errorMessage, 'error');
    }
  } catch (error) {
    console.error('Error al conectar con el backend:', error);
    Swal.fire('Error', 'No se pudo conectar con el servidor para actualizar la contraseña.', 'error');
  }
};

const reenviarCodigoOlvideClave = () => {
  solicitarCodigo(correoUsuario);
};

const iniciarTimerOlvideClave = () => {
  contadorOlvideClave.value = 120;
  clearInterval(intervaloOlvideClave);
  intervaloOlvideClave = setInterval(() => {
    contadorOlvideClave.value--;
    if (contadorOlvideClave.value <= 0) clearInterval(intervaloOlvideClave);
  }, 1000);
};

function irAInformacionPerfil() {
  router.push({ name: 'informacion_perfil' })
}

const enmascararCorreo = (correo) => {
  if (!correo) return '';
  const [nombre, dominio] = correo.split('@');
  if (!dominio) return correo;

  const nombreEnmascarado = nombre.length > 3 ? nombre.substring(0, 3) + '****' : nombre.substring(0, 1) + '****';
  return `${nombreEnmascarado}@${dominio}`;
};

onMounted(() => {
  document.body.style.background = `
    radial-gradient(ellipse at 20% 30%, rgba(218, 165, 32, 0.12) 0%, transparent 50%),
    radial-gradient(ellipse at 80% 20%, rgba(128, 128, 128, 0.1) 0%, transparent 45%),
    radial-gradient(ellipse at 60% 70%, rgba(218, 165, 32, 0.08) 0%, transparent 40%),
    radial-gradient(ellipse at 30% 80%, rgba(169, 169, 169, 0.06) 0%, transparent 35%),
    linear-gradient(to bottom right, #121212, #2a2a2a)
  `;

  const spaceContainer = document.createElement('div');
  spaceContainer.style.cssText = `
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: -1;
  `;

  const numberOfGoldStars = 45;
  for (let i = 0; i < numberOfGoldStars; i++) {
    const star = document.createElement('div');
    const size = Math.random() * 3 + 1;
    const x = Math.random() * 100;
    const y = Math.random() * 100;
    const opacity = Math.random() * 0.8 + 0.3;
    const delay = Math.random() * 4;
    const duration = Math.random() * 3 + 3;
    
    star.style.cssText = `
      position: absolute;
      left: ${x}%;
      top: ${y}%;
      width: ${size}px;
      height: ${size}px;
      background: radial-gradient(circle, 
        rgba(218, 165, 32, ${opacity}) 0%, 
        rgba(255, 215, 0, ${opacity * 0.7}) 30%,
        rgba(218, 165, 32, ${opacity * 0.4}) 70%, 
        transparent 100%
      );
      border-radius: 50%;
      box-shadow: 0 0 ${size * 2}px rgba(218, 165, 32, ${opacity * 0.3});
      animation: goldTwinkle ${duration}s ease-in-out infinite;
      animation-delay: ${delay}s;
    `;
    spaceContainer.appendChild(star);
  }

  const numberOfSilverStars = 30;
  for (let i = 0; i < numberOfSilverStars; i++) {
    const star = document.createElement('div');
    const size = Math.random() * 2 + 0.5;
    const x = Math.random() * 100;
    const y = Math.random() * 100;
    const opacity = Math.random() * 0.6 + 0.2;
    const delay = Math.random() * 5;
    const duration = Math.random() * 4 + 4;
    
    star.style.cssText = `
      position: absolute;
      left: ${x}%;
      top: ${y}%;
      width: ${size}px;
      height: ${size}px;
      background: radial-gradient(circle, 
        rgba(192, 192, 192, ${opacity}) 0%, 
        rgba(128, 128, 128, ${opacity * 0.6}) 50%, 
        transparent 100%
      );
      border-radius: 50%;
      box-shadow: 0 0 ${size * 1.5}px rgba(192, 192, 192, ${opacity * 0.2});
      animation: silverTwinkle ${duration}s ease-in-out infinite;
      animation-delay: ${delay}s;
    `;
    spaceContainer.appendChild(star);
  }

  const numberOfDust = 60;
  for (let i = 0; i < numberOfDust; i++) {
    const dust = document.createElement('div');
    const size = Math.random() * 1 + 0.3;
    const x = Math.random() * 100;
    const y = Math.random() * 100;
    const opacity = Math.random() * 0.4 + 0.1;
    const delay = Math.random() * 8;
    
    dust.style.cssText = `
      position: absolute;
      left: ${x}%;
      top: ${y}%;
      width: ${size}px;
      height: ${size}px;
      background: rgba(169, 169, 169, ${opacity});
      border-radius: 50%;
      animation: dustFloat 8s linear infinite;
      animation-delay: ${delay}s;
    `;
    spaceContainer.appendChild(dust);
  }

  const numberOfGlints = 5;
  for (let i = 0; i < numberOfGlints; i++) {
    const glint = document.createElement('div');
    const x = Math.random() * 100;
    const y = Math.random() * 100;
    const delay = Math.random() * 10;
    
    glint.style.cssText = `
      position: absolute;
      left: ${x}%;
      top: ${y}%;
      border-radius: 2px;
      opacity: 0;
      animation: glintFlash 12s ease-in-out infinite;
      animation-delay: ${delay}s;
    `;
    spaceContainer.appendChild(glint);
  }

  if (!document.getElementById('advancedSpaceStyle')) {
    const style = document.createElement('style');
    style.id = 'advancedSpaceStyle';
    style.textContent = `
      @keyframes goldTwinkle {
        0%, 100% { opacity: 0.3; transform: scale(1); }
        25% { opacity: 0.8; transform: scale(1.3); }
        50% { opacity: 1; transform: scale(1.5); }
        75% { opacity: 0.6; transform: scale(1.1); }
      }
      
      @keyframes silverTwinkle {
        0%, 100% { opacity: 0.2; transform: scale(1); }
        33% { opacity: 0.6; transform: scale(1.2); }
        66% { opacity: 0.8; transform: scale(1.1); }
      }
      
      @keyframes dustFloat {
        0%, 100% { opacity: 0.1; }
        50% { opacity: 0.4; }
      }
      
      @keyframes glintFlash {
        0%, 90%, 100% { opacity: 0; transform: scale(1); }
        5% { opacity: 1; transform: scale(1.2) rotate(45deg); }
        10% { opacity: 0.7; transform: scale(1) rotate(45deg); }
      }
    `;
    document.head.appendChild(style);
  }

  document.body.appendChild(spaceContainer);
  spaceContainer.id = 'advancedSpaceEffect';
});

onUnmounted(() => {
  document.body.style.background = "";
  const container = document.getElementById('advancedSpaceEffect');
  const style = document.getElementById('advancedSpaceStyle');
  if (container) container.remove();
  if (style) style.remove();
});
</script>
<style scoped>
/*
  Contenedor Principal
  ---
  Estilo de la tarjeta principal que contiene todo el contenido.
  Ajustamos el tamaño, los bordes y las sombras para un look premium.
*/
.security-container {
  max-width: 900px;
  width: 100%;
  margin: 3rem auto;
  padding: 2.5rem;
  background-color: #1a1a1a;
  color: #f5f5f5;
  border-radius: 18px;
  box-shadow: 0 12px 40px rgba(0, 0, 0, 0.4);
  border: 1px solid #333;
  font-family: 'Inter', sans-serif;
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
  position: relative; /* Necesario para los botones de navegación */
}

/*
  Botones de navegación
  ---
  Contenedor para los botones de la esquina superior.
*/
.navigation-buttons {
  display: flex;
  justify-content: space-between;
  width: 100%;
  position: absolute;
  top: 1.5rem;
  left: 0;
  padding: 0 2.5rem;
  box-sizing: border-box;
}

/*
  Encabezado
  ---
  Estilos para el título principal y el subtítulo.
*/
.title {
  font-size: 2.25rem;
  font-weight: 700;
  text-align: center;
  color: #bfa136;
  text-shadow: 0 0 10px #e0c45b;
  margin-bottom: 0.5rem;
}

.subtitle {
  font-size: 1rem;
  text-align: center;
  color: #f5f5f5;
  margin-bottom: 2rem;
}

/*
  Botones
  ---
  Estilos generales para todos los botones, con variaciones para cada tipo.
*/
.button-group {
  display: flex;
  flex-direction: column; /* Botones uno debajo del otro */
  gap: 1rem;
}

.button {
  padding: 0.75rem 1.5rem;
  border-radius: 12px;
  border: none;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease-in-out;
  border: 1px solid #bfa136;
  background-color: transparent;
  color: #bfa136;
  width: 100%; /* Ocupan todo el ancho */
  text-align: center;
}

.button:hover {
  background-color: #bfa136;
  color: #1a1a1a;
  box-shadow: 0 6px 15px rgba(191, 161, 54, 0.5);
  transform: translateY(-2px);
}

.button:disabled {
  background-color: #333;
  color: #666;
  border-color: #444;
  cursor: not-allowed;
  box-shadow: none;
  transform: none;
}

.button--back {
  padding: 0.5rem 1rem;
  background-color: #333;
  color: #ccc;
  border: 1px solid #555;
  width: auto;
}

.button--back-white {
  padding: 0.5rem 1rem;
  background-color: #1a1a1a;
  color: #f5f5f5;
  border: 1px solid #d4af37;
  border-radius: 8px;
  width: auto;
  transition: all 0.3s ease;
}

.button--back-white:hover {
  background-color: #d4af37;
  color: #1a1a1a;
  box-shadow: 0 4px 12px rgba(212, 175, 55, 0.6);
  transform: translateY(-1px);
}


.button--cancelar {
  padding: 0.5rem 1rem;
  background-color: #660000;
  color: #ffcccc;
  border: 1px solid #990000;
  width: auto;
}

.button--forgot {
  background-color: #220000;
  color: #ff4444;
  border-color: #ff4444;
}

.button--forgot:hover {
  background-color: #ff4444;
  color: #f5f5f5;
}

.button--info {
  background-color: transparent;
  color: #3a5ad9;
  border: 2px solid #3a5ad9;
  border-radius: 8px;
  padding: 0.5rem 1.2rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.button--info:hover {
  background-color: #3a5ad9;
  color: #ffffff;
  box-shadow: 0 4px 12px rgba(58, 90, 217, 0.4);
  transform: translateY(-2px);
}


.button--continue {
  background-color: #bfa136;
  color: #1a1a1a;
  border: none;
  width: 100%;
  margin-top: 1rem;
}

.button--continue:hover {
  background-color: #e0c45b;
}

.button--resend {
  background: none;
  border: none;
  font-size: 0.8rem;
  text-decoration: underline;
  color: #aaa;
  cursor: pointer;
  margin-top: 0.5rem;
  padding: 0;
  align-self: center;
}

.button--resend:disabled {
  color: #444;
  text-decoration: none;
}

/*
  Secciones del Formulario
  ---
  Estilos para las diferentes partes del formulario (correo, clave, etc.).
*/
.form-section {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
  padding: 1.5rem;
  border: 1px solid #333;
  border-radius: 12px;
  background-color: #111;
  box-shadow: inset 0 0 10px rgba(0, 0, 0, 0.3);
}

.form-step {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

/*
  Campos de Entrada (Inputs)
  ---
  Estilo de los campos de texto, con enfoque en la seguridad visual.
*/
.input-group {
  position: relative;
  width: 100%;
}

.input-field {
  width: 100%;
  padding: 0.8rem 2.8rem 0.8rem 1rem;
  border: 1px solid #444;
  border-radius: 8px;
  background-color: #2a2a2a;
  color: #f5f5f5;
  transition: border 0.3s ease, box-shadow 0.3s ease;
}

.input-field:focus {
  border-color: #bfa136;
  box-shadow: 0 0 0 2px rgba(191, 161, 54, 0.3);
  background-color: #333;
  outline: none;
}

.label {
  font-weight: 500;
  color: #ccc;
  font-size: 0.9rem;
}

.eye-icon {
  position: absolute;
  right: 0.75rem;
  top: 50%;
  transform: translateY(-50%);
  background: none;
  border: none;
  cursor: pointer;
  padding: 0.5rem;
}

.eye-icon svg {
  width: 24px;
  height: 24px;
  color: #888;
  transition: color 0.3s ease;
}

.eye-icon:hover svg {
  color: #bfa136;
}

/*
  Indicadores de Contraseña
  ---
  Estilo para las reglas de contraseña, con validación visual.
*/
.password-criteria {
  font-size: 0.85rem;
  color: #ff6666;
  list-style: none;
  margin: 0;
  padding: 0.5rem 0;
}

.password-criteria p {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 0.25rem;
  transition: color 0.3s ease;
}

.password-criteria p.valid {
  color: #76ff03; /* Verde brillante para validado */
}

/*
  Animaciones
  ---
  Efectos de transición para una experiencia de usuario fluida.
*/
.fade-in {
  animation: fadeIn 0.5s ease-in-out;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/*
  Contenedor de Carga
  ---
  Estilo para el spinner y el mensaje de carga.
*/
.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 200px;
  text-align: center;
}

.spinner {
  width: 50px;
  height: 50px;
  border: 4px solid rgba(255, 255, 255, 0.1);
  border-top-color: #bfa136;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

.loading-text {
  margin-top: 20px;
  font-size: 1.2rem;
  color: #aaa;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.info-text {
  background-color: #222;
  border: 1px solid #bfa136;
  padding: 1rem;
  border-radius: 8px;
  font-size: 0.9rem;
  color: #eee;
  text-align: center;
}

/* Media Queries para responsividad */
@media (max-width: 768px) {
  .security-container {
    width: 95%;
    padding: 1.5rem;
    margin: 1rem auto;
  }
  .title {
    font-size: 1.8rem;
  }
  .button-group {
    flex-direction: column;
    gap: 0.75rem;
  }
  .button {
    width: 100%;
    font-size: 0.9rem;
    padding: 0.6rem 1.2rem;
  }
  .navigation-buttons {
    flex-direction: column;
    gap: 0.5rem;
    position: static;
    padding: 0;
    margin-bottom: 1.5rem;
    align-items: stretch; /* Se agregó para alinear los botones a lo ancho */
  }
  .button--back,
  .button--cancelar,
  .button--back-white {
    width: 100%;
    margin: 0;
  }
}
</style>