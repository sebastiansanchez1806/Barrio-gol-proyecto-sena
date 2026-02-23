import { defineStore } from "pinia";
import axios from "axios";

export const useUsuarios = defineStore("usuario", {
  state: () => ({
    usuario: {
      id: "",
      documento: "",
      nombreUsuario: "",
      correo: "",
      ciudad: "",
      descripcion: "",
      fechaNacimiento: "",
      celular: "",
      Edad: "",
      posicion: "",
      fileInput: "",
      equipo_tiene: 0,
      esLider: false,
      isLoggedIn: false,
    },
  }),
  actions: {
<<<<<<< HEAD:Frond-end/Barrio/src/stores/usuario.js
    // Acción principal al cargar o loguear al usuario
    async setUsuario(userData) {
      Object.assign(this.usuario, userData);

      if (this.usuario.equipo_tiene !== 0) {
        await this._verificarSiEsLider(this.usuario.documento);
      } else {
        this.usuario.esLider = false;
      }
    },

    // 🎯 ACTUALIZADO: Ahora es síncrono para expulsión
=======

    async setUsuario(userData) {
      Object.assign(this.usuario, userData);
      this.usuario.isLoggedIn = true;

      if (this.usuario.equipo_tiene !== 0) {
        try {
          // Añadimos withCredentials para que esta petición 
          const response = await axios.get(
            `http://127.0.0.1:8000/es_lider/${this.usuario.documento}`,
            { withCredentials: true }
          );
          this.usuario.esLider = response.data.esLider;
        } catch (error) {
          console.error("Error al verificar si el usuario es líder:", error);
          this.usuario.esLider = false;
        }
      }
    },

    // Acción para limpiar todo al salir
    cerrarSesion() {
      this.$reset(); // Pinia tiene esta función mágica para volver al estado inicial
    },

>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/stores/usuario.js
    actualizarEquipo(equipo_tiene) {
      this.usuario.equipo_tiene = equipo_tiene;

      // Si el equipo_tiene es 0 (expulsado/dejó el equipo):
      if (equipo_tiene === 0) {
        this.usuario.esLider = false;
        // ✅ Retorna inmediatamente sin async
        return;
      }

      // Si se une a un equipo, verifica si es líder (sin await)
      this._verificarSiEsLider(this.usuario.documento);
    },
    
    // 🆕 Acción específica para expulsión que fuerza persistencia
    expulsarDelEquipo() {
      console.log("🔴 EXPULSIÓN: Actualizando store...", {
        antes: { 
          equipo_tiene: this.usuario.equipo_tiene, 
          esLider: this.usuario.esLider 
        },
      });
      
      this.usuario.equipo_tiene = 0;
      this.usuario.esLider = false;
      
      console.log("✅ Store actualizado:", {
        despues: { 
          equipo_tiene: this.usuario.equipo_tiene, 
          esLider: this.usuario.esLider 
        },
      });
      
      // La persistencia se activa automáticamente por pinia-plugin-persistedstate
    },

    // 🔒 Acción privada para la lógica de verificación de líder
    async _verificarSiEsLider(documento) {
      try {
        const response = await axios.get(
          `http://127.0.0.1:8000/es_lider/${documento}`
        );
        this.usuario.esLider = response.data.esLider;
      } catch (error) {
        console.error("Error al verificar si el usuario es líder:", error);
        this.usuario.esLider = false;
      }
    },

    // Acción para actualizar una propiedad específica del usuario
    actualizarPropiedad(propiedad, valor) {
      if (this.usuario.hasOwnProperty(propiedad)) {
        this.usuario[propiedad] = valor;
      }
    },


    async logout() {
      try {
        // 1. Llamar al backend para borrar la cookie
        await axios.post("http://127.0.0.1:8000/salir", {}, { withCredentials: true });
      } catch (error) {
        console.error("Error al borrar cookie en el back:", error);
      } finally {
        sessionStorage.clear()
        // 2. Limpiar el estado de Pinia sin importar si el back falló
        this.$reset();
      }
    }
  },
<<<<<<< HEAD:Frond-end/Barrio/src/stores/usuario.js
  persist: true,
=======
  persist: {
    storage: sessionStorage, // Recomendado usar sessionStorage para que al cerrar el navegador se limpie por seguridad
  },
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/stores/usuario.js
});