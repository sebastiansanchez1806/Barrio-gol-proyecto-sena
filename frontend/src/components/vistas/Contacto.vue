<template>
  <router-link to="/actualizar_perfil" class="boton-volver">
    <button>Volver</button>
  </router-link>
  <section class="contacto_contact1">
    <h1 id="contacto_contact">Contáctanos</h1>

    <div class="contacto_gente">
      <form @submit.prevent="enviarFormulario">
      
        <label class="contacto_camp">
          <p>Nombre:</p>
          <input class="contacto_input" v-model="insertar.nombre" type="text" placeholder="Digite su nombre" required readonly />
        </label>

        <label class="contacto_camp">
          <p>Correo:</p>
          <input class="contacto_input" :value="correoEnmascarado" type="text" readonly />
          <input type="hidden" v-model="insertar.email" />
        </label>

        <label class="contacto_camp">
          <p>Celular:</p>
          <input class="contacto_input" v-model="insertar.celular" type="text" placeholder="Digite su celular" required readonly />
        </label>

        <input type="hidden" v-model="insertar.documento" />
   

        <label class="contacto_camp_cont">
          ¿Cuál es el motivo de tu contacto?
          <select class="contacto_select" v-model="insertar.queja_reclamo_quest" name="opciones" required>
            <option value="" disabled>Selecciona una opción</option>
            <option value="Queja">Queja</option>
            <option value="Reclamo">Reclamo</option>
            <option value="Inquietud">Inquietud</option>
          </select>
        </label>
  

        <label class="contacto_camp">
          <p>Razón:</p>
          <textarea 
            id="contacto_comentario" 
            class="contacto_textarea" 
            v-model="insertar.comentario" 
            rows="1" 
            placeholder="Escribe tu mensaje (Mínimo 10 Caracteres)" 
            minlength="10" 
            required 
            @input="autoResizeTextarea">
          </textarea>
        </label>
        <input type="hidden" v-model="insertar.fecha_radicacion" />
        <button class="contacto_boton" type="submit">Enviar</button>
      </form>
    </div>
  </section>
</template>

<script>
import { useUsuarios } from '@/stores/usuario';
import axios from 'axios';
import Swal from 'sweetalert2';
<<<<<<< HEAD:Frond-end/Barrio/src/components/Contacto.vue
import Headerapp from './Headerapp.vue';
=======
import Headerapp from '../layout/Headerapp.vue';

>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/Contacto.vue
export default {
  components: {
    Headerapp
  },
  data() {
    return {
      insertar: {
        nombre: '',
        email: '',
        celular: '',
        documento: '',
        queja_reclamo_quest: '',
        comentario: '',
        fecha_radicacion: new Date().toISOString().slice(0, 10)
      }
    };
  },
  created() {
    const usuariosStore = useUsuarios();
    this.insertar.nombre = usuariosStore.usuario.nombreUsuario;
    this.insertar.email = usuariosStore.usuario.correo;
    this.insertar.celular = usuariosStore.usuario.celular;
    this.insertar.documento = usuariosStore.usuario.documento;
  },
  computed: {
    correoEnmascarado() {
      const correo = this.insertar.email;
      const [local, dominio] = correo.split("@");
      if (!local || !dominio) return "";
      const inicio = local.slice(0, 2);
      const fin = local.slice(-2);
      const oculto = "*".repeat(Math.max(1, local.length - 4));
      return `${inicio}${oculto}${fin}@${dominio}`;
    }
  },
  methods: {
    async enviarFormulario() {
      const result = await Swal.fire({
        title: '¿Estás seguro?',
        text: 'Una vez enviado, no podrás editar tu mensaje. Nos pondremos en contacto contigo lo antes posible por medio de tu correo, WhatsApp o teléfono.',
        icon: 'info',
        showCancelButton: true,
        confirmButtonColor: '#3085d6',
        cancelButtonColor: '#d33',
        confirmButtonText: 'Sí, enviar mensaje',
        cancelButtonText: 'Cancelar'
      });

      if (result.isConfirmed) {
        try {
          const response = await axios.post('http://localhost:8000/pqrs', {
            documento_usuario: this.insertar.documento,
            tipo: this.insertar.queja_reclamo_quest,
            comentario: this.insertar.comentario,
            fecha_radicacion: this.insertar.fecha_radicacion
          });

          console.log("Datos enviados:", this.insertar);
          console.log("Respuesta de la API:", response.data);

          Swal.fire({
            title: '¡Mensaje Enviado!',
            text: 'Agradecemos tu paciencia. Nos comunicaremos contigo lo antes posible.',
            icon: 'success'
          });

          this.$router.push({ name: 'actualizar_perfil' });
          this.resetFormulario();

        } catch (error) {
          console.error("Error al enviar el mensaje:", error);
          Swal.fire({
            title: 'Error',
            text: 'Hubo un error al enviar tu mensaje. Por favor, inténtalo de nuevo.',
            icon: 'error'
          });
        }
      }
    },
    resetFormulario() {
      this.insertar = {
        nombre: '',
        email: '',
        celular: '',
        documento: '',
        queja_reclamo_quest: '',
        comentario: '',
        fecha_radicacion: new Date().toISOString().slice(0, 10)
      };
      this.$nextTick(() => {
        const textarea = this.$el.querySelector('#contacto_comentario');
        if (textarea) {
          textarea.style.height = 'auto';
        }
      });
    },
    autoResizeTextarea(event) {
      const textarea = event.target;
      textarea.style.height = 'auto'; 
      textarea.style.height = (textarea.scrollHeight) + 'px'; 
    }
  }
};
</script>

<style scoped>
/* Mobile First - Estilos para pantallas pequeñas (320px o menos) */
.contacto_contact1 {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-top: 10%;
  color: white;
}

#contacto_contact {
  font-family: Impact, Haettenschweiler, 'Arial Narrow Bold', sans-serif;
  font-size: 30px;
  background-image: url('https://static.vecteezy.com/system/resources/thumbnails/000/549/015/small/vector-apr-2018-19.jpg');
  background-size: cover;
  color: transparent;
  background-clip: text;
  -webkit-background-clip: text;
  text-shadow: 2px 2px 2px rgba(0, 0, 0, 0.158);
  text-align: center;
}

.contacto_gente {
  background-color: rgb(0, 0, 0);
  border: 5px solid rgb(255, 255, 255);
  padding: 30px; 
  border-radius: 8px;
  box-shadow: 0px 0px 10px rgba(0, 0, 0, 0.5);
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 90%;
  max-width: 400px;
  margin: 0 auto;
}

/* Alineación de los campos dentro del formulario */
.contacto_camp, .contacto_camp_cont {
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 100%;
  margin-bottom: 25px; 
}

.contacto_input {
  width: 100%;
  padding: 10px; 
  background-color: #333;
  color: antiquewhite;
  border: 1px solid #555;
  border-radius: 5px;
  text-align: center;
  box-sizing: border-box;
  transition: all 0.3s ease; 
}

.contacto_input:read-only {
  background-color: #222;
  color: #999;
  border-color: #444;
  cursor: not-allowed; 
}

.contacto_input:focus {
  outline: none;
  border-color: rgb(255, 221, 0);
  box-shadow: 0 0 5px rgba(255, 221, 0, 0.5);
}

.contacto_select {
  width: 100%;
  height: 45px; 
  background-color: #333;
  color: antiquewhite;
  border: 1px solid #555;
  border-radius: 5px;
  text-align: center;
  font-size: 1em;
  box-sizing: border-box;
  cursor: pointer;
  transition: border-color 0.3s ease, box-shadow 0.3s ease;
}

.contacto_select:hover {
  border-color: rgb(255, 221, 0);
}

.contacto_select:focus {
  outline: none;
  border-color: rgb(255, 221, 0);
  box-shadow: 0 0 5px rgba(255, 221, 0, 0.5);
}

.contacto_textarea {
  width: 100%;
  min-height: 80px; 
  padding: 10px; 
  background-color: #333;
  color: antiquewhite;
  border: 1px solid #555;
  border-radius: 5px;
  text-align: center;
  overflow: hidden;
  resize: none;
  box-sizing: border-box;
  transition: all 0.3s ease;
}

.contacto_textarea:focus {
  outline: none;
  border-color: rgb(255, 221, 0);
  box-shadow: 0 0 5px rgba(255, 221, 0, 0.5);
}

.contacto_boton {
  background-image: url('https://static.vecteezy.com/system/resources/thumbnails/000/549/015/small/vector-apr-2018-19.jpg');
  background-size: cover;
  border: none;
  padding: 12px 24px; 
  cursor: pointer;
  border-radius: 20px;
  font-size: 1.2em;
  font-family: 'Lucida Sans', 'Lucida Sans Regular', 'Lucida Grande', 'Lucida Sans Unicode', Geneva, Verdana, sans-serif;
  color: black;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.contacto_boton:hover {
  transform: scale(1.05);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.4);
}

.contacto_boton:active {
  transform: scale(1);
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
}

.boton-volver {
  text-decoration: none;
  margin-top: 30px; 
  display: block;
  text-align: center;
}

/* Estilo mejorado para el botón Volver */
.boton-volver button {
  background: none;
  color: rgb(255, 221, 0);
  padding: 10px 20px; 
  border: 2px solid rgb(255, 221, 0);
  border-radius: 5px;
  font-size: 1em;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
}

.boton-volver button:hover {
  background-color: rgb(255, 221, 0);
  color: black;
  transform: translateY(-2px);
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
}

/* Media Queries para Tablets (481px a 768px) */
@media (min-width: 481px) {
  #contacto_contact {
    font-size: 40px;
  }
}

/* Media Queries para PC (769px o más) */
@media (min-width: 769px) {
  #contacto_contact {
    font-size: 50px;
  }

  .contacto_gente {
    padding: 40px; 
    max-width: 550px; 
  }

  .contacto_input,
  .contacto_select,
  .contacto_textarea {
    width: 400px; 
    padding: 12px; 
  }

  /* Alineación del botón Volver a la izquierda en PC */
  .boton-volver {
    text-align: left;
    margin-left: 40px; 
    margin-top: 40px; 
  }
}
</style>