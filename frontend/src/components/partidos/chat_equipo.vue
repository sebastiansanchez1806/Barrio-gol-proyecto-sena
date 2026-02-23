<template>
  <section class="chat-section">
    <h2 class="vamoss2">Chat del Equipo</h2>
    
    <!-- DEBUG: Mostrar cantidad de mensajes -->
    <p style="color: white; background: red; padding: 10px;">
      🐛 DEBUG: {{ chats.length }} mensajes cargados | teamId: {{ teamId }}
    </p>
    
    <div class="chat-box" style="min-height: 200px; background: rgba(255,255,255,0.1);">
      <p v-if="chats.length === 0" style="color: white; padding: 20px;">
        No hay mensajes aún. ¡Sé el primero en escribir!
      </p>
      
      <div v-for="(message, index) in chatsInvertidos" :key="`${message.id || index}`" class="chat-message">
        <div class="message-header">
          <img :src="message.sender.profilePicture" alt="Foto de perfil" class="profile-pic" style="cursor:pointer"
            @click="verPerfil(message.sender.documento)" />
          <strong class="sender-name">{{ message.sender.nombre }}</strong>
          <span class="timestamp">{{ formatearFecha(message.timestamp) }}</span>
        </div>
        <p class="message-content">{{ message.content }}</p>
        <button class="report-icon-button" @click="abrirModalReporte(message)">
          &#9888;
        </button>
      </div>
    </div>
    <input v-model="newMessage" type="text" placeholder="Escribe un mensaje..." class="chat-input" @keyup.enter="sendMessage" />
    <button @click="sendMessage" class="button">Enviar</button>

    <!-- Modal de Reporte -->
    <div v-if="mostrarModalReporte" class="modal-overlay">
      <div class="modal-content4">
        <h3 class="modal-title">Reportar Mensaje</h3>

        <p class="modal-text">
          <strong>Mensaje:</strong> {{ mensajeSeleccionado?.content }}
        </p>

        <label for="motivo" class="modal-label">Motivo:</label>
        <select v-model="motivoReporte" id="motivo" class="modal-select">
          <option disabled value="">Selecciona un motivo</option>
          <option>Contenido ofensivo</option>
          <option>Spam</option>
          <option>Comportamiento inapropiado</option>
          <option>Otro</option>
        </select>

        <label for="comentario" class="modal-label">Comentario:</label>
        <textarea v-model="comentarioReporte" id="comentario" rows="4" class="modal-textarea"
          placeholder="Escribe un comentario..."></textarea>

        <div class="modal-buttons">
          <button @click="enviarReporte" class="modal-button modal-button-send">Enviar Reporte</button>
          <button @click="cerrarModalReporte" class="modal-button modal-button-cancel">Cancelar</button>
        </div>
      </div>
    </div>
  </section>
</template>

<script>
import { useUsuarios } from '@/stores/usuario';
import axios from 'axios';
import { io } from "socket.io-client";

export default {
  name: 'ChatEquipo',
  props: {
    teamId: {
      type: Number,
      required: true
    }
  },
  data() {
    return {
      chats: [],
      newMessage: "",
      mostrarModalReporte: false,
      mensajeSeleccionado: null,
      motivoReporte: "",
      comentarioReporte: "",
      socket: null,
      miDocumento: null
    };
  },
  computed: {
    chatsInvertidos() {
      console.log("🔄 Invirtiendo chats, total:", this.chats.length);
      return [...this.chats].reverse();
    }
  },
  watch: {
    teamId: {
      immediate: true,
      async handler(newTeamId, oldTeamId) {
        if (newTeamId && newTeamId > 0) {
          console.log("🔄 teamId cambió:", oldTeamId, "→", newTeamId);
          
          // Reconectar socket si cambió el equipo
          if (oldTeamId && oldTeamId !== newTeamId && this.socket) {
            this.socket.disconnect();
            this.chats = [];
          }
          
          if (!this.socket || !this.socket.connected) {
            this.conectarSocket();
          }
          
          await this.viewMessages();
        }
      }
    }
  },
  async mounted() {
    console.log("🚀 Componente Chat montado, teamId:", this.teamId);
    const movistore = useUsuarios();
    this.miDocumento = movistore.usuario.documento;
    
    // Verificar que los datos del usuario estén completos
    if (!movistore.usuario.nombre || !movistore.usuario.imagen) {
      console.warn("⚠️ Datos de usuario incompletos en el store:", movistore.usuario);
      // Aquí podrías recargar los datos del usuario si es necesario
    }
    
    console.log("👤 Usuario actual:", {
      documento: movistore.usuario.documento,
      nombre: movistore.usuario.nombre,
      imagen: movistore.usuario.imagen
    });
    
    // El watch se encargará de cargar los datos cuando teamId sea válido
  },
  unmounted() {
    if (this.socket) {
      this.socket.disconnect();
    }
  },
  methods: {
    formatearFecha(timestamp) {
      // Convertir "2025-10-13T04:06:03.252" a formato legible
      try {
        const fecha = new Date(timestamp);
        return fecha.toLocaleString('es-CO', {
          year: 'numeric',
          month: '2-digit',
          day: '2-digit',
          hour: '2-digit',
          minute: '2-digit'
        });
      } catch {
        return timestamp;
      }
    },

    getImagenUrl(path) {
      if (!path) return '';
      // Si ya tiene el dominio completo, devolverlo tal cual
      if (path.startsWith('http')) return path;
      return `http://127.0.0.1:8000/${path}`;
    },

    conectarSocket() {
      this.socket = io("http://localhost:8000", {
        path: "/socket.io/",
        transports: ["websocket", "polling"],
      });

      this.socket.on("connect", () => {
        console.log("🔗 Conectado al WebSocket con ID:", this.socket.id);
        this.socket.emit("joinRoom", this.teamId);
        console.log("🚪 Unido a sala del equipo:", this.teamId);
      });

      // Escuchar nuevos mensajes de OTROS usuarios
      this.socket.on("nuevoMensaje", (message) => {
        console.log("📩 Nuevo mensaje recibido:", message);
        
        // IGNORAR si el mensaje es tuyo (evita duplicados)
        if (message.sender?.documento === this.miDocumento) {
          console.log("⏭️ Mensaje propio ignorado (ya está en la lista)");
          return;
        }
        
        // Verificar que no exista ya (por timestamp y contenido)
        const exists = this.chats.some(
          (chat) => 
            chat.timestamp === message.timestamp && 
            chat.content === message.content &&
            chat.sender.documento === message.sender?.documento
        );

        if (!exists) {
          console.log("✅ Agregando nuevo mensaje al chat");
          this.chats.push({
            id: message.id || Date.now(),
            sender: {
              nombre: message.sender.nombre,
              profilePicture: this.getImagenUrl(message.sender.imagen),
              documento: message.sender.documento,
            },
            content: message.content,
            timestamp: message.timestamp,
          });
        }
      });

      this.socket.on("connect_error", (err) => {
        console.error("❌ Error de conexión:", err.message);
      });
    },

    async sendMessage() {
      const movistore = useUsuarios();

      if (this.newMessage.trim() !== "") {
        const contenidoMensaje = this.newMessage.trim();
        this.newMessage = ""; // Limpiar inmediatamente para UX

        const messageData = {
          team_id: this.teamId,
          sender: movistore.usuario.documento,
          content: contenidoMensaje,
        };

        try {
          console.log("📤 Enviando mensaje:", messageData);
          
          // Enviar al backend primero
          const response = await axios.post("http://localhost:8000/chat/send", messageData);
          console.log("✅ Respuesta del backend:", response.data);
          
          // Obtener datos del mensaje guardado (con info completa del usuario)
          // El backend debería devolver el mensaje completo con sender.nombre, sender.imagen, etc.
          
          // Si el backend NO devuelve el mensaje completo, hacer un GET para obtenerlo
          if (!response.data.sender || !response.data.sender.nombre) {
            console.log("⚠️ Backend no devolvió datos completos, recargando mensajes...");
            await this.viewMessages();
            return;
          }
          
          // Si el backend SÍ devuelve todo, agregarlo localmente
          const newMsg = {
            id: response.data.id || Date.now(),
            sender: {
              nombre: response.data.sender.nombre,
              profilePicture: this.getImagenUrl(response.data.sender.imagen),
              documento: response.data.sender.documento,
            },
            content: response.data.content || contenidoMensaje,
            timestamp: response.data.timestamp || new Date().toISOString(),
          };
          
          console.log("📝 Agregando mensaje:", newMsg);
          
          // Agregar al FINAL del array (los más recientes al final)
          this.chats.push(newMsg);
          
          // Notificar a otros usuarios
          this.socket.emit("sendMessage", {
            team_id: this.teamId,
            id: newMsg.id,
            timestamp: newMsg.timestamp,
            content: newMsg.content,
            sender: {
              nombre: response.data.sender.nombre,
              imagen: response.data.sender.imagen,
              documento: response.data.sender.documento
            }
          });
          
          // Scroll automático
          this.$nextTick(() => {
            const chatBox = document.querySelector('.chat-box');
            if (chatBox) {
              chatBox.scrollTop = 0; // Scroll arriba porque está invertido
            }
          });
        } catch (error) {
          console.error("❌ Error al enviar el mensaje:", error);
          alert("Error al enviar el mensaje");
          this.newMessage = contenidoMensaje; // Restaurar el mensaje
        }
      }
    },

    async viewMessages() {
      try {
        console.log("📡 Solicitando mensajes del equipo:", this.teamId);
        const response = await axios.get(`http://localhost:8000/chat/${this.teamId}`);
        console.log("📨 Respuesta completa del backend:", response.data);
        
        // Manejar diferentes estructuras de respuesta
        let messages = [];
        
        if (response.data.messages && Array.isArray(response.data.messages)) {
          messages = response.data.messages;
        } else if (Array.isArray(response.data)) {
          messages = response.data;
        } else {
          console.error("❌ Estructura de respuesta no reconocida");
          return;
        }

        console.log("📦 Mensajes extraídos:", messages);

        // IMPORTANTE: No invertir aquí, dejar en orden cronológico (más antiguos primero)
        this.chats = messages.map((message, index) => ({
          id: message.id || message.id_mensaje || index,
          sender: {
            nombre: message.sender?.nombre || message.nombre_usuario || "Usuario",
            profilePicture: this.getImagenUrl(
              message.sender?.imagen || message.imagen_usuario || message.profilePicture
            ),
            documento: message.sender?.documento || message.documento_usuario || "",
          },
          content: message.content || message.contenido || message.mensaje || "",
          timestamp: message.timestamp || message.fecha || message.fecha_envio || new Date().toISOString(),
        }));
        
        console.log("✅ Mensajes procesados (orden cronológico):", this.chats);
        console.log("📊 Total de mensajes cargados:", this.chats.length);
      } catch (error) {
        console.error("❌ Error al obtener los mensajes:", error);
        console.error("Detalles del error:", error.response?.data);
      }
    },

    abrirModalReporte(mensaje) {
      console.log("Mensaje seleccionado:", mensaje);
      this.mensajeSeleccionado = mensaje;
      this.mostrarModalReporte = true;
    },

    cerrarModalReporte() {
      this.mostrarModalReporte = false;
      this.mensajeSeleccionado = null;
      this.motivoReporte = "";
      this.comentarioReporte = "";
    },

    async enviarReporte() {
      if (!this.motivoReporte || !this.comentarioReporte) {
        alert("Por favor completa todos los campos.");
        return;
      }

      const movistore = useUsuarios();

      const reporte = {
        documento_reportante: movistore.usuario.documento,
        documento_reportado: this.mensajeSeleccionado.sender.documento,
        motivo: this.motivoReporte,
        comentario: this.comentarioReporte,
      };

      console.log("Datos enviados al backend:", reporte);

      try {
        const response = await axios.post("http://127.0.0.1:8000/reportar_usuario/", reporte, {
          headers: {
            "Content-Type": "application/x-www-form-urlencoded",
          },
        });
        alert(response.data.mensaje);
        this.cerrarModalReporte();
      } catch (error) {
        console.error("Error al enviar el reporte:", error.response?.data || error.message);
        alert("Hubo un error al enviar el reporte.");
      }
    },

    verPerfil(documento) {
      this.$router.push(`/perfiles/${documento}`);
    }
  }
};
</script>
<style scoped>
.chat-section {
  margin-top: 20px;
  padding: 30px;
  background: #000000;
  border-radius: 20px;
  border: 1px solid rgba(212, 175, 55, 0.2);
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
}

.vamoss2 {
  color: #ffffff;
  font-weight: bold;
  font-family: 'Times New Roman', Times, serif;
  font-size: 170%;
  text-align: center;
  letter-spacing: 2px;
  margin-bottom: 25px;
  position: relative;
}

.vamoss2::after {
  content: '';
  position: absolute;
  bottom: -10px;
  left: 50%;
  transform: translateX(-50%);
  width: 100px;
  height: 2px;
  background: #d4af37;
}

.chat-box {
  max-height: 320px;
  overflow-y: auto;
  margin-bottom: 20px;
  padding: 20px;
  background: #0a0a0a;
  border-radius: 15px;
  border: 1px solid rgba(212, 175, 55, 0.15);
}

.chat-box::-webkit-scrollbar {
  width: 8px;
}

.chat-box::-webkit-scrollbar-track {
  background: #000000;
  border-radius: 10px;
}

.chat-box::-webkit-scrollbar-thumb {
  background: #d4af37;
  border-radius: 10px;
  border: 2px solid #000000;
}

.chat-box::-webkit-scrollbar-thumb:hover {
  background: #ffd700;
}

.chat-message {
  background: #1a1a1a;
  border: 1px solid #333;
  border-left: 3px solid #d4af37;
  border-radius: 12px;
  padding: 18px;
  margin-bottom: 18px;
  color: #fff;
  position: relative;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
  transition: all 0.3s ease;
  cursor: pointer;
  width: 100%;
  word-wrap: break-word;
  white-space: pre-wrap;
  overflow-wrap: break-word;
}

.chat-message:hover {
  background: #222;
  border-left: 3px solid #ffd700;
  transform: translateX(3px);
  box-shadow: 0 4px 15px rgba(212, 175, 55, 0.2);
}

.message-header {
  display: flex;
  align-items: center;
  margin-bottom: 10px;
  gap: 12px;
}

.profile-pic {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid #d4af37;
  transition: all 0.3s ease;
}

.profile-pic:hover {
  transform: scale(1.1);
  border-color: #ffd700;
}

.sender-name {
  color: #d4af37;
  font-weight: bold;
  font-size: 1.05rem;
  margin-right: auto;
}

.timestamp {
  font-size: 0.8rem;
  color: #888;
  background: rgba(255, 255, 255, 0.05);
  padding: 4px 10px;
  border-radius: 10px;
}

.message-content {
  font-size: 1rem;
  color: #f5f5f5;
  line-height: 1.6;
  padding-left: 62px;
  position: relative;
  margin-left: 0;
}

.report-icon-button {
  position: absolute;
  top: 12px;
  right: 12px;
  background: transparent;
  border: 1px solid rgba(212, 175, 55, 0.3);
  color: #d4af37;
  font-size: 1.2rem;
  cursor: pointer;
  transition: all 0.3s ease;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.report-icon-button:hover {
  color: #ffd700;
  background: rgba(212, 175, 55, 0.1);
  transform: scale(1.1);
}

.chat-input {
  width: 100%;
  padding: 14px 18px;
  border-radius: 12px;
  margin-top: 15px;
  border: 1px solid rgba(212, 175, 55, 0.2);
  background: #1a1a1a;
  color: #fff;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.chat-input::placeholder {
  color: #666;
}

.chat-input:focus {
  outline: none;
  border-color: #d4af37;
  background: #222;
}

.button {
  background: #d4af37;
  color: #000;
  padding: 12px 28px;
  margin: 15px 0;
  border: none;
  border-radius: 10px;
  font-weight: bold;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s ease;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.button:hover {
  background: #ffd700;
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(212, 175, 55, 0.3);
}

.button:active {
  transform: translateY(0);
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.85);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 9999;
  backdrop-filter: blur(8px);
  animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.modal-content4 {
  background: #0a0a0a;
  padding: 40px;
  border-radius: 15px;
  max-width: 550px;
  width: 90%;
  border: 1px solid rgba(212, 175, 55, 0.3);
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.8);
  z-index: 10000;
  text-align: center;
  animation: modalSlideIn 0.4s ease;
}

@keyframes modalSlideIn {
  from {
    opacity: 0;
    transform: translateY(-30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.modal-title {
  color: #d4af37;
  font-size: 1.6rem;
  margin-bottom: 20px;
  font-weight: bold;
  text-transform: uppercase;
  letter-spacing: 2px;
}

.modal-text {
  color: #eaeaea;
  margin-bottom: 20px;
  padding: 15px;
  background: rgba(26, 26, 26, 0.6);
  border-radius: 10px;
  border: 1px solid rgba(212, 175, 55, 0.15);
  line-height: 1.6;
}

.modal-label {
  display: block;
  margin: 16px 0 8px;
  color: #d4af37;
  font-weight: bold;
  text-align: left;
  font-size: 1rem;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.modal-select,
.modal-textarea {
  width: 100%;
  padding: 12px;
  border-radius: 10px;
  border: 1px solid rgba(212, 175, 55, 0.2);
  background: #1a1a1a;
  color: #fff;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.modal-select:focus,
.modal-textarea:focus {
  border: 1px solid #d4af37;
  outline: none;
  background: #222;
}

.modal-textarea {
  resize: vertical;
  min-height: 100px;
  font-family: inherit;
}

.modal-buttons {
  display: flex;
  justify-content: space-between;
  gap: 15px;
  margin-top: 25px;
}

.modal-button {
  flex: 1;
  padding: 12px 20px;
  border-radius: 10px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 1rem;
  text-transform: uppercase;
  letter-spacing: 1px;
  border: none;
}

.modal-button-send {
  background: #d4af37;
  color: #000;
}

.modal-button-send:hover {
  background: #ffd700;
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(212, 175, 55, 0.3);
}

.modal-button-cancel {
  background: transparent;
  color: #ccc;
  border: 1px solid rgba(212, 175, 55, 0.3);
}

.modal-button-cancel:hover {
  background: rgba(212, 175, 55, 0.1);
  color: #fff;
  border-color: #d4af37;
}

.modal-button:active {
  transform: translateY(0);
}

/* Responsive Design */
@media (min-width: 320px) and (max-width: 480px) {
  .chat-section {
    margin-top: 0;
    padding: 20px;
    border-radius: 15px;
  }

  .vamoss2 {
    font-size: 140%;
    letter-spacing: 1px;
  }

  .chat-box {
    max-height: 300px;
    padding: 12px;
  }

  .chat-message {
    padding: 14px;
    margin-bottom: 15px;
  }

  .profile-pic {
    width: 45px;
    height: 45px;
  }

  .sender-name {
    font-size: 0.95rem;
  }

  .timestamp {
    display: none;
  }

  .message-content {
    font-size: 0.95rem;
    padding-left: 0;
    margin-left: 0;
  }

  .modal-content4 {
    padding: 25px;
    max-width: 95%;
  }

  .modal-title {
    font-size: 1.3rem;
  }

  .modal-buttons {
    flex-direction: column;
  }
}

@media (min-width: 481px) and (max-width: 600px) {
  .chat-section {
    margin-top: 0;
    padding: 20px;
  }

  .chat-box {
    max-height: 300px;
    padding: 15px;
  }

  .sender-name {
    font-size: 1rem;
  }

  .timestamp {
    display: none;
  }

  .message-content {
    padding-left: 0;
    margin-left: 0;
  }
}

@media (min-width: 601px) and (max-width: 768px) {
  .chat-section {
    margin-top: 10px;
    padding: 25px;
  }

  .chat-box {
    max-height: 310px;
  }

  .timestamp {
    font-size: 0.75rem;
  }

  .message-content {
    padding-left: 0;
    margin-left: 0;
  }
}

@media (min-width: 769px) and (max-width: 900px) {
  .chat-section {
    margin-top: 15px;
    padding: 28px;
  }

  .chat-box {
    max-height: 315px;
  }

  .message-content {
    padding-left: 62px;
  }
}
</style>