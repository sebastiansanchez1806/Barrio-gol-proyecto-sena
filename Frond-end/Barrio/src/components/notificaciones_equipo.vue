<template>
  <div>
    <button class="bell-button" @click="openModal" aria-label="Abrir notificaciones">
      <svg class="bell-icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">
        <path
          fill="#FFD700"
          d="M12 2a4 4 0 00-4 4v1.26C6.57 8.17 5 9.91 5 12v3l-1 1v1h16v-1l-1-1v-3c0-2.09-1.57-3.83-3-4.74V6a4 4 0 00-4-4zm0 18a2.5 2.5 0 002.45-2h-4.9A2.5 2.5 0 0012 20z"
        />
      </svg>
    </button>

    <div class="modal-overlay" v-if="modalVisible" @click.self="closeModal">
      <div class="modal-content">
        <button class="close-button" @click="closeModal" aria-label="Cerrar modal">
          &times;
        </button>

        <div class="notifications-container">
          <div class="notifications-header">
            <h2 class="header-title">
              <svg class="header-icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">
                <path
                  fill="currentColor"
                  d="M12 2a4 4 0 00-4 4v1.26C6.57 8.17 5 9.91 5 12v3l-1 1v1h16v-1l-1-1v-3c0-2.09-1.57-3.83-3-4.74V6a4 4 0 00-4-4zm0 18a2.5 2.5 0 002.45-2h-4.9A2.5 2.5 0 0012 20z"
                />
              </svg>
              Notificaciones del Equipo
            </h2>
          </div>

          <div 
            class="notifications-list" 
            ref="notificationsList" 
            @scroll.passive="handleScroll"
          >
            <div v-if="notifications.length === 0 && !cargando" class="no-notifications">
              Este equipo aún no tiene notificaciones. ✨
            </div>

            <div
              v-else
              v-for="notification in notifications"
              :key="notification.id"
              class="notification-item"
            >
              <div class="notification-content">
                <div class="notification-message">
                  <span
                    @click="goToProfile(notification.documento)"
                    class="user-name clickable"
                    >{{ notification.user }}</span
                  >
                  <span
                    class="description-text clickable"
                    @click="showFecha(notification)"
                    >{{ notification.descripcion }}</span
                  >
                  <div
                    v-if="
                      selectedNotification &&
                      selectedNotification.id === notification.id
                    "
                    class="selected-notification-details"
                  >
                    <strong>Fecha y hora:</strong>
                    {{ formatFechaColombia(selectedNotification.fecha) }}
                  </div>
                </div>
              </div>
            </div>

            <div v-if="cargando" class="loading-indicator">
                Cargando más notificaciones...
            </div>
            
            <div v-if="!hayMas && notifications.length > 0 && !cargando" class="end-of-list">
                Fin de la lista.
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { useUsuarios } from '@/stores/usuario';
import axios from 'axios';

// Definir una constante local para el límite de paginación
const NOTIFICACIONES_POR_PAGINA = 20;

export default {
  name: 'NotificationsModal',

  data() {
    return {
      modalVisible: false,
      notifications: [],
      selectedNotification: null,
      
      // 🚨 Variables para Scroll Infinito 🚨
      skip: 0,
      limit: NOTIFICACIONES_POR_PAGINA,
      hayMas: true, // Indica si hay más páginas para cargar
      cargando: false, // Previene múltiples llamadas a la API
    };
  },

  methods: {
    /** Abre el modal, resetea la paginación y carga la primera página */
    openModal() {
      this.modalVisible = true;
      // 🚨 Resetear el estado para una nueva carga 🚨
      this.notifications = [];
      this.skip = 0;
      this.hayMas = true;
      this.cargando = false;
      this.fetchNotifications();
    },

    /** Cierra el modal */
    closeModal() {
      this.modalVisible = false;
      this.selectedNotification = null; 
    },

    /** Alterna la visibilidad de la fecha y hora de una notificación */
    showFecha(notification) {
      if (
        this.selectedNotification &&
        this.selectedNotification.id === notification.id
      ) {
        this.selectedNotification = null;
      } else {
        this.selectedNotification = notification;
      }
    },

    /** Formatea la fecha a formato de Colombia (Fecha y hora normal 12h) */
    formatFechaColombia(fechaISO) {
      if (!fechaISO) return '';
      const fecha = new Date(fechaISO);
      return fecha.toLocaleString('es-CO', {
        timeZone: 'America/Bogota',
        year: 'numeric',
        month: 'short', 
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit',
        hour12: true, 
      });
    },

    /** Navega al perfil del usuario */
    goToProfile(documento) {
      this.closeModal(); 
      this.$router.push({ name: 'perfiles', params: { documento } });
    },

    /** 🚨 Maneja el evento de scroll para cargar más datos 🚨 */
    handleScroll() {
      if (!this.modalVisible || !this.hayMas || this.cargando) {
        return; 
      }

      const listEl = this.$refs.notificationsList;
      if (listEl) {
        // Distancia del borde inferior al borde visible
        const distanceToBottom = listEl.scrollHeight - listEl.scrollTop - listEl.clientHeight;
        
        // Cargar la siguiente página cuando falten 100px o menos para el final
        if (distanceToBottom < 100) {
          this.fetchNotifications();
        }
      }
    },

    /** 🚨 Obtiene las notificaciones del equipo desde la API 🚨 */
    async fetchNotifications() {
      if (!this.hayMas || this.cargando) {
        return;
      }

      const movistore = useUsuarios();
      const idEquipo = movistore.usuario?.equipo_tiene;

      if (!idEquipo) {
        console.warn('El usuario no tiene un equipo asignado.');
        this.notifications = [];
        this.hayMas = false; 
        return;
      }

      this.cargando = true; // Activar indicador

      try {
        const response = await axios.get(
          `http://localhost:8000/equipos/${idEquipo}/notificaciones`,
          {
            params: {
              skip: this.skip, // Enviar el offset
              limit: this.limit, // Enviar el límite
            }
          }
        );

        const data = response.data;
        
        // Mapear y añadir las nuevas notificaciones
        const nuevasNotificaciones = data.notificaciones.map((n) => ({
          id: n.id,
          user: n.usuario?.nombre || 'Usuario desconocido',
          descripcion: n.descripcion,
          fecha: n.fecha,
          documento: n.usuario?.documento, 
        }));
        
        // Añadir al array existente
        this.notifications.push(...nuevasNotificaciones);

        // Actualizar el estado de paginación
        this.hayMas = data.hay_mas; // Indicador del backend
        this.skip += nuevasNotificaciones.length; // Aumentar el offset

      } catch (error) {
        console.error('Error al obtener notificaciones del equipo:', error);
        // Mostrar error solo si fue la primera carga
        if(this.skip === 0) {
            this.notifications = [];
        }
        this.hayMas = false; 
      } finally {
        this.cargando = false; // Desactivar indicador
      }
    },
  },
};
</script>

<style scoped>
/* Base de la Campanita */
.bell-button {
  background: none;
  border: none;
  cursor: pointer;
  position: relative;
  transition: transform 0.3s ease, color 0.3s ease;
  color: #ffd700; /* Dorado */
  padding: 8px; /* Pequeño padding para área de click */
}

.bell-button:hover {
  transform: scale(1.1) rotate(5deg);
  color: #ffa500; /* Dorado-naranja */
}

.bell-icon {
  width: 30px; /* Tamaño ligeramente ajustado */
  height: 30px;
}

/* Overlay del Modal */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.75); /* Fondo más oscuro */
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  transition: background-color 0.3s ease;
}

/* Contenido del Modal (Escritorio) */
.modal-content {
  background: #1e1e1e; /* Fondo del modal */
  padding: 0;
  border-radius: 12px;
  width: 90%;
  max-width: 450px;
  position: relative;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
  border: 1px solid #333333; /* Bordes */
  overflow: hidden;
  min-height: 250px;
  animation: fadeInDown 0.3s ease-out; /* Animación de entrada */
}

/* Animación para la entrada del modal */
@keyframes fadeInDown {
  from {
    opacity: 0;
    transform: translateY(-20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Botón de Cerrar */
.close-button {
  position: absolute;
  top: 15px;
  right: 15px;
  background: transparent;
  border: none;
  font-size: 2.5rem;
  color: #ffffff; /* Texto principal */
  cursor: pointer;
  z-index: 1100;
  line-height: 1;
  transition: color 0.2s ease;
}

.close-button:hover {
  color: #ffd700;
}

/* Contenedor de Notificaciones */
.notifications-container {
  color: #ffffff;
  display: flex;
  flex-direction: column; 
  height: 100%; 
}

/* Encabezado */
.notifications-header {
  background: linear-gradient(135deg, #2b2b2b, #1e1e1e); /* Degradado sutil */
  border-bottom: 2px solid #ffd700;
  padding: 16px 20px;
  display: flex;
  align-items: center;
  flex-shrink: 0; 
}

.header-title {
  margin: 0;
  color: #ffffff;
  font-size: 1.5rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  gap: 10px;
}

.header-icon {
  width: 24px;
  height: 24px;
  color: #ffd700;
}

/* Lista de Notificaciones */
.notifications-list {
  /* En escritorio, usamos un max-height fijo */
  max-height: 450px;
  overflow-y: auto;
  background: #121212; /* Fondo muy oscuro */
  flex-grow: 1; 
}

/* Scrollbar estilizado */
.notifications-list::-webkit-scrollbar {
  width: 8px;
}
.notifications-list::-webkit-scrollbar-track {
  background: #1e1e1e;
}
.notifications-list::-webkit-scrollbar-thumb {
  background: #ffd700;
  border-radius: 4px;
}

/* Item de Notificación */
.notification-item {
  display: flex;
  align-items: flex-start;
  padding: 14px 20px;
  border-bottom: 1px solid #333333;
  transition: background 0.2s ease;
  background: #121212;
}

.notification-item:hover {
  background: #2b2b2b; /* Oscuro al hover */
}

/* Contenido de la Notificación */
.notification-content {
  flex: 1;
  font-size: 0.95rem; /* Tamaño base en escritorio */
}

.notification-message {
  line-height: 1.5;
}

.clickable {
  cursor: pointer;
  user-select: none;
}

.user-name {
  color: #ffd700;
  font-weight: 600;
  margin-right: 6px;
  text-decoration: none;
  transition: color 0.2s ease, text-decoration 0.2s ease;
}

.user-name:hover {
  color: #ffa500;
  text-decoration: underline;
}

.description-text {
  color: #ffffff;
  transition: color 0.2s ease;
}

.description-text:hover {
  color: #aaaaaa; /* Texto secundario */
}

/* Detalles de Notificación (Fecha) */
.selected-notification-details {
  margin-top: 8px;
  padding: 8px;
  background: #2a2a2a;
  border-left: 3px solid #ffd700;
  border-radius: 4px;
  font-size: 0.85rem;
  color: #aaaaaa;
  animation: fadeIn 0.3s ease-out;
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
    to {
    opacity: 1;
  }
}

/* Sin Notificaciones */
.no-notifications {
  padding: 40px 20px;
  text-align: center;
  color: #aaaaaa;
  font-style: italic;
}

/* Indicador de Carga y Fin de Lista */
.loading-indicator {
    padding: 15px 20px;
    text-align: center;
    font-size: 0.9rem;
    color: #ffd700; /* Color para destacar la carga */
    background: #2b2b2b;
    font-weight: 600;
    border-top: 1px solid #333333;
}

.end-of-list {
    padding: 15px 20px;
    text-align: center;
    font-size: 0.9rem;
    color: #aaaaaa;
}

/*
  =======================================================
  ✅ ADAPTACIÓN RESPONSIVE (MÓVILE) 📱
  =======================================================
*/
@media (max-width: 650px) {
  
  /* Ajustes de posición del Modal (asumiendo header fijo de 60px) */
  .modal-overlay {
    top: 60px; 
    align-items: flex-start;
    height: calc(100% - 60px); 
  }

  .modal-content {
    border-radius: 0;
    width: 100%;
    height: 100%; 
    max-width: 100%;
    box-shadow: none;
    animation: slideInUpMobile 0.3s ease-out; 
  }

  @keyframes slideInUpMobile {
    from {
      transform: translateY(100%);
    }
    to {
      transform: translateY(0);
    }
  }

  /* Reducción general de tamaños para mobile */
  .notifications-header {
    padding: 12px 16px;
  }

  .header-title {
    font-size: 1.2rem;
  }
  
  /* Scroll en Mobile */
  .notifications-container {
    height: 100%; 
  }

  .notifications-list {
    /* Calculamos la altura restante: 100% del contenedor - la altura del header (aprox 50px) */
    height: calc(100% - 50px); 
    max-height: none; 
    flex-grow: 1;
  }
  
  /* Tamaño de mensajes */
  .notification-content {
    font-size: 1rem;
  }

  .notification-item {
    padding: 10px 16px;
  }
  
  .bell-icon {
    width: 24px; 
    height: 24px;
  }
  
  .close-button {
    top: 10px;
    right: 10px;
    font-size: 2rem;
  }

  .selected-notification-details {
    font-size: 0.8rem;
  }
}
</style>