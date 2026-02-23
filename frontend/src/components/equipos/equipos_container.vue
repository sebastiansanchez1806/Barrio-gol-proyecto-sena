<template>
  <div class="epic-container">
    <div class="epic-header">
      <div class="header-glow"></div>
      <h1 class="title-epic">
        <span class="title-icon">⚔️</span>
        Zona de Equipos
        <span class="title-icon">⚔️</span>
      </h1>
      <p class="subtitle-epic">
        <br />Escoge tu equipo y conviértete en leyenda.
      </p>
    </div>

    <div class="contenido">
      <div class="search-epic-container" v-if="teams.length > 0">
        <div class="search-wrapper">
          <div class="search-icon">🔍</div>
          <input
            v-model="buscadorteams"
            type="text"
            placeholder="Buscar por nombre, ID, capitán o ciudad..."
            class="search-epic"
          />
          <div class="search-glow"></div>
        </div>
      </div>

      <div class="teams-battlefield">
        <div class="teams-grid">
          <div
            v-for="(team, index) in filtradordeequipos"
            :key="index"
            class="team-card-epic"
            :style="{ animationDelay: `${index * 0.1}s` }"
          >
            <div class="card-glow"></div>
            <div class="card-shine"></div>

            <div class="card-content-wrapper">
              <div class="card-left">
                <div class="team-rank">
                  <span class="rank-badge">ID #{{ team.Id_team }}</span>
                </div>
                <div class="logo-container">
                  <img
                    :src="getImagenUrl(team.logoTeam)"
                    class="team-logo-epic"
                    alt="Logo del equipo"
                  />
                  <div class="logo-ring"></div>
                </div>
                <button @click="openRequisitosModal(team)" class="btn-requisitos-icon" title="Ver requisitos">
                  <span class="btn-icon">requisitos</span>
                </button>
              </div>
              

              <div class="card-center">
                <h3 class="team-name-epic">{{ team.nombreteam }}</h3>
                <div class="team-leader">
                  <span class="leader-icon">👑</span>
                  <span class="leader-name">{{ team.capitanteam }}</span>
                  <span class="leader-location"> ({{ team.location }})</span>
                </div>
                <div class="team-description-short">{{ team.Descripcion }}</div>
              </div>

              <div class="card-right">
                <div class="team-stats-horizontal">
                  <div class="stat-item-horizontal">
                    <span class="stat-icon-horizontal">⭐</span>
                    <div class="stat-value-horizontal">{{ team.nivel }}</div>
                    <div class="stat-label-horizontal">NIVEL</div>
                  </div>
                  <div class="stat-item-horizontal">
                    <span class="stat-icon-horizontal">🏆</span>
                    <div class="stat-value-horizontal">{{ team.puntos }}</div>
                    <div class="stat-label-horizontal">PUNTOS</div>
                  </div>
                  <div class="stat-item-horizontal">
                    <span class="stat-icon-horizontal">👥</span>
                    <div class="stat-value-horizontal">{{ team.numeropeople }}</div>
                    <div class="stat-label-horizontal">MIEMBROS</div>
                  </div>
                </div>
                <div class="card-actions-horizontal">
                  <button @click="verEquipo(team.Id_team)" class="btn-epic btn-inspect-horizontal">
                    <span class="btn-icon">🔍</span>INSPECTAR
                    <div class="btn-glow-secondary"></div>
                  </button>
                  <button
                    @click="confirmarAccion(team)"
                    class="btn-epic"
                    :class="{'btn-join-horizontal': !hasSentRequest(team.Id_team), 'btn-cancel-horizontal': hasSentRequest(team.Id_team)}"
                  >
                    <span class="btn-icon">⚡</span>
                    {{ hasSentRequest(team.Id_team) ? 'CANCELAR' : 'UNIRSE' }}
                    <div class="btn-glow"></div>
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div v-if="teams.length === 0" class="empty-battlefield">
          <div class="empty-icon">⚔️</div>
          <h3 class="empty-title">EL CAMPO DE EQUIPOS ESTÁ VACÍO</h3>
          <p class="empty-subtitle">Cargando equipos...</p>
          <div class="loading-dots">
            <span></span>
            <span></span>
            <span></span>
          </div>
        </div>
      </div>
    </div>

    <div v-if="showRequisitosModal && selectedTeam" class="modal-overlay" @click.self="closeRequisitosModal">
      <div class="modal-content">
        <div class="modal-header">
          <span class="header-icon">📜</span>
          <h2 class="modal-title">Requisitos de {{ selectedTeam.nombreteam }}</h2>
          <button class="modal-close-btn" @click="closeRequisitosModal">
            <span class="close-icon">✖️</span>
          </button>
        </div>
        <div class="modal-body">
          <p class="requisitos-intro">
            {{ selectedTeam.requisitos_join }}
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
<<<<<<< HEAD:Frond-end/Barrio/src/components/equipos_container.vue
import { ref, onMounted, computed, onUnmounted } from "vue";
import Swal from "sweetalert2";
import axios from "axios";
import { useUsuarios } from "@/stores/usuario";
import { useRouter } from "vue-router";
=======
import { ref, onMounted, computed, onUnmounted} from 'vue';
import Swal from 'sweetalert2';
import axios from 'axios';
import { useUsuarios } from '@/stores/usuario';
import Headerapp from '../layout/Headerapp.vue';
import Componente from './equipo_lider.vue';
import { useRouter } from 'vue-router';
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/equipos/equipos_container.vue

export default {
  setup() {
    const router = useRouter();
    const teams = ref([]);
    const buscadorteams = ref("");
    const usuarios = useUsuarios();
    const solicitudesEstado = ref({});
    const showRequisitosModal = ref(false);
    const selectedTeam = ref(null);
    let pollingInterval = null;

    const verEquipo = (id) => {
      router.push({ name: "inspeccion_equipo", params: { id } });
    };

    const getImagenUrl = (path) => `http://127.0.0.1:8000/${path}`;

    const hasSentRequest = (id_equipo) => {
      return solicitudesEstado.value[id_equipo]?.estado === 'enviada';
    };

    const confirmarAccion = async (team) => {
      if (hasSentRequest(team.Id_team)) {
        await cancelarSolicitud(team);
      } else {
        await confirmarSolicitud(team);
      }
    };

    const confirmarSolicitud = async (team) => {
      const result = await Swal.fire({
        title: "⚔️ UNIRSE AL COMBATE",
        html: `
          <div style="text-align: center; color: #fff;">
            <div style="font-size: 1.2em; margin-bottom: 15px; color: #FFD700;">
              <strong>${team.nombreteam}</strong>
            </div>
            <div style="margin-bottom: 15px;">
              🛡️ Líder: <strong>${team.capitanteam}</strong><br>
              📍 Ciudad: <strong>${team.location}</strong><br>
              🏆 Puntos: <strong>${team.puntos}</strong><br>
              ⭐ Nivel: <strong>${team.nivel}</strong><br>
              👥 Miembros: <strong>${team.numeropeople}</strong>
            </div>
            <div style="color: #FFA500; font-weight: bold; margin-top: 20px;">
              ¿Estás listo para unirte a esta épica batalla?
            </div>
            <div style="color: #ccc; font-size: 0.9em; margin-top: 10px;">
              Tu solicitud será enviada al líder y deberás esperar su aprobación
            </div>
          </div>
        `,
        icon: "question",
        showCancelButton: true,
        confirmButtonText: "⚡ ENVIAR SOLICITUD",
        cancelButtonText: "🛡️ CANCELAR",
        background: "#1a1a1a",
        color: "#fff",
        confirmButtonColor: "#FFD700",
        cancelButtonColor: "#666",
        customClass: {
          popup: "epic-swal",
          title: "epic-swal-title",
          confirmButton: "epic-confirm-btn",
          cancelButton: "epic-cancel-btn",
        },
      });

      if (result.isConfirmed) {
        await enviarSolicitud(team.Id_team);
      }
    };

    const enviarSolicitud = async (id_equipo) => {
      try {
        const documento_usuario = usuarios.usuario.documento;

        Swal.fire({
          title: "⚔️ ENVIANDO SOLICITUD",
          html: "Preparando tu petición de batalla...",
          background: "#1a1a1a",
          color: "#fff",
          allowOutsideClick: false,
          didOpen: () => {
            Swal.showLoading();
          },
        });

        const response = await axios.post(
          `http://localhost:8000/equipos/${id_equipo}/solicitar_union`,
          { documento_usuario: documento_usuario }
        );

        await Swal.fire({
          title: "⚡ SOLICITUD ENVIADA",
          html: `
            <div style="color: #fff; text-align: center;">
              <div style="font-size: 1.1em; color: #00FF00; margin-bottom: 15px;">
                ${response.data.mensaje}
              </div>
              <div style="color: #FFD700; font-weight: bold;">
                🛡️ El líder revisará tu solicitud
              </div>
              <div style="color: #ccc; margin-top: 10px;">
                Mantente alerta, guerrero. Tu destino se decidirá pronto...
              </div>
            </div>
          `,
          icon: "success",
          background: "#1a1a1a",
          color: "#fff",
          confirmButtonColor: "#FFD700",
          confirmButtonText: "⚔️ ENTENDIDO",
        });

        solicitudesEstado.value[id_equipo] = {
          estado: 'enviada',
          id_solicitud: response.data.id_solicitud,
        };

      } catch (error) {
        const errorMessage =
          error.response?.data?.detail || "No se pudo procesar la solicitud";

        await Swal.fire({
          title: "💀 FALLO EN LA BATALLA",
          html: `
            <div style="color: #fff; text-align: center;">
              <div style="color: #FF4444; margin-bottom: 15px;">
                ${errorMessage}
              </div>
              <div style="color: #ccc;">
                Inténtalo nuevamente, valiente guerrero
              </div>
            </div>
          `,
          icon: "error",
          background: "#1a1a1a",
          color: "#fff",
          confirmButtonColor: "#FF4444",
          confirmButtonText: "🛡️ REINTENTAR",
        });
        console.error(error);
      }
    };

    const cancelarSolicitud = async (team) => {
      const result = await Swal.fire({
        title: "🛡️ CANCELAR SOLICITUD",
        html: `
          <div style="text-align: center; color: #fff;">
            ¿Estás seguro de que quieres cancelar tu solicitud para unirte a <strong>${team.nombreteam}</strong>?
          </div>
        `,
        icon: "warning",
        showCancelButton: true,
        confirmButtonText: "Sí, Cancelar",
        cancelButtonText: "No, Mantener",
        background: "#1a1a1a",
        color: "#fff",
        confirmButtonColor: "#dc3545",
        cancelButtonColor: "#6c757d",
        customClass: {
          popup: "epic-swal",
          title: "epic-swal-title",
        },
      });

      if (result.isConfirmed) {
        try {
          const documento_usuario = usuarios.usuario.documento;
          const id_solicitud = solicitudesEstado.value[team.Id_team].id_solicitud;

          Swal.fire({
            title: "⚔️ CANCELANDO",
            html: "Revocando tu solicitud...",
            background: "#1a1a1a",
            color: "#fff",
            allowOutsideClick: false,
            didOpen: () => {
              Swal.showLoading();
            },
          });

          await axios.delete(
            `http://localhost:8000/solicitudes/${id_solicitud}/cancelar`,
            { params: { documento_usuario: documento_usuario } }
          );

          await Swal.fire({
            title: "✅ CANCELADA",
            html: `
              <div style="color: #fff; text-align: center;">
                Tu solicitud ha sido cancelada con éxito.
              </div>
            `,
            icon: "success",
            background: "#1a1a1a",
            color: "#fff",
            confirmButtonColor: "#FFD700",
            confirmButtonText: "Entendido",
          });

          solicitudesEstado.value[team.Id_team] = { estado: 'no_enviada' };

        } catch (error) {
          console.error("Error al cancelar la solicitud:", error);
          Swal.fire({
            title: "💀 ERROR",
            text: error.response?.data?.detail || "No se pudo cancelar la solicitud.",
            icon: "error",
            background: "#1a1a1a",
            color: "#fff",
            confirmButtonColor: "#FF4444",
            confirmButtonText: "Cerrar",
          });
        }
      }
    };

    const verificarEstadoSolicitud = async (id_equipo, documento) => {
      try {
        const response = await axios.get(
          `http://localhost:8000/equipos/${id_equipo}/estado_solicitud`,
          { params: { documento_usuario: documento } }
        );
        solicitudesEstado.value[id_equipo] = response.data;
      } catch (error) {
        console.error("Error al verificar estado de solicitud:", error);
      }
    };

    const fetchTeams = async () => {
      try {
        const response = await axios.get("http://localhost:8000/listarteams");
        teams.value = response.data;
        const documento = usuarios.usuario.documento;
        if (documento) {
          for (const team of teams.value) {
            await verificarEstadoSolicitud(team.Id_team, documento);
          }
        }
      } catch (error) {
        console.error("Error al obtener los equipos:", error);
      }
    };

    const verificarEstadoEquipo = async () => {
      try {
        const documento = usuarios.usuario.documento;
        if (!documento) return;

        const response = await axios.get(
          `http://localhost:8000/usuarios/${documento}/estado_equipo`
        );
        const equipoId = response.data.equipo_tiene;

        if (equipoId && equipoId !== 0) {
          clearInterval(pollingInterval);
          usuarios.setUsuario({
            ...usuarios.usuario,
            equipo_tiene: equipoId,
          });
          router.push({ name: "equipo_miembro" });
        }
      } catch (error) {
        console.error("Error al verificar el estado del equipo:", error);
      }
    };

    const openRequisitosModal = (team) => {
      selectedTeam.value = team;
      showRequisitosModal.value = true;
    };

    const closeRequisitosModal = () => {
      showRequisitosModal.value = false;
      selectedTeam.value = null;
    };

    onMounted(() => {
      fetchTeams();
      pollingInterval = setInterval(verificarEstadoEquipo, 5000);
    });

    onUnmounted(() => {
      clearInterval(pollingInterval);
    });

    const filtradordeequipos = computed(() => {
      if (buscadorteams.value.trim() === "") return teams.value;

      const searchTerm = buscadorteams.value.toLowerCase();

      return teams.value.filter((equipo) => {
        const matchName = equipo.nombreteam.toLowerCase().includes(searchTerm);
        const matchId = equipo.Id_team.toString().includes(searchTerm);
        const matchCapitan = equipo.capitanteam.toLowerCase().includes(searchTerm);
        const matchLocation = equipo.location.toLowerCase().includes(searchTerm);

        return matchName || matchId || matchCapitan || matchLocation;
      });
    });

    return {
      teams,
      buscadorteams,
      getImagenUrl,
      filtradordeequipos,
      confirmarAccion,
      verEquipo,
      hasSentRequest,
      solicitudesEstado,
      showRequisitosModal,
      openRequisitosModal,
      closeRequisitosModal,
      selectedTeam,
    };
  },
};
</script>

<style scoped>
/*
 * NUEVO ESTILO: Botón de icono para requisitos
 */
.rank-badge {
    display: flex;
    align-items: center;
    gap: 10px;
}
.btn-requisitos-icon {
    background: transparent;
    border: 2px solid orange;
    color: orange;
    font-size: 1rem;
    font-weight: bold;
    padding: 5px 10px;
    border-radius: 8px;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(255, 165, 0, 0.3);
}

.btn-requisitos-icon:hover {
    background: orange;
    color: black;
    transform: scale(1.1) rotate(5deg);
    box-shadow: 0 6px 20px rgba(255, 165, 0, 0.5);
}

.btn-requisitos-icon .btn-icon {
    margin-right: 8px; /* separación entre icono y texto */
}

/*
 * Estilos del modal - (Actualizados para cortar el texto)
 */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.8);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  backdrop-filter: blur(8px);
  animation: fadeIn 0.3s ease-out;
}

.modal-content {
  background: linear-gradient(145deg, rgba(13, 13, 13, 0.98), rgba(0, 0, 0, 0.95));
  border: 2px solid #8b4513;
  border-radius: 20px;
  max-width: 600px;
  width: 90%;
  max-height: 80vh;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  position: relative;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.7), 0 0 25px rgba(139, 69, 19, 0.5);
  animation: modalSlideIn 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}

.modal-header {
  padding: 1.5rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 2px solid #333;
  position: relative;
}

.modal-header::before {
  content: "";
  position: absolute;
  bottom: -2px;
  left: 0;
  width: 100%;
  height: 2px;
  background: linear-gradient(90deg, transparent, #d4af37, transparent);
  animation: headerGlow 2s ease-in-out infinite;
}

.header-icon {
  font-size: 2rem;
  color: #ffd700;
  margin-right: 1rem;
}

.modal-title {
  font-size: 1.8rem;
  font-weight: 800;
  color: #d4af37;
  text-shadow: 0 0 10px rgba(212, 175, 55, 0.5);
  flex-grow: 1;
}

.modal-close-btn {
  background: none;
  border: none;
  font-size: 1.5rem;
  color: #aaa;
  cursor: pointer;
  transition: all 0.3s ease;
  padding: 0.5rem;
}

.modal-close-btn:hover {
  color: #fff;
  transform: rotate(90deg);
  text-shadow: 0 0 10px #fff;
}

.modal-body {
  padding: 2rem;
  overflow-y: auto;
  flex-grow: 1;
  color: #ccc;
  line-height: 1.6;
  font-size: 1rem;
}

.modal-body::-webkit-scrollbar {
  width: 10px;
}

.modal-body::-webkit-scrollbar-track {
  background: #1a1a1a;
  border-radius: 10px;
}

.modal-body::-webkit-scrollbar-thumb {
  background-color: #4a4a4a;
  border-radius: 10px;
  border: 2px solid #1a1a1a;
}

.modal-body::-webkit-scrollbar-thumb:hover {
  background-color: #6a6a6a;
}

/* ⚠️ NUEVO CÓDIGO PARA CORTAR TEXTO ⚠️ */
.requisitos-intro {
  /* Propiedades para cortar texto largo en una sola línea */
  white-space: nowrap; /* Evita que el texto se envuelva en la siguiente línea */
  overflow: hidden; /* Oculta el texto que se desborda del contenedor */
  text-overflow: ellipsis; /* Muestra puntos suspensivos (...) donde el texto se corta */
}

/* Si quieres que se corte en varias líneas, usa esto en su lugar: */
/* .requisitos-intro {
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
  text-overflow: ellipsis;
} */

.requisitos-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.requisito-item {
  padding: 0.8rem 0;
  border-bottom: 1px dashed #444;
  display: flex;
  align-items: center;
  transition: transform 0.2s ease, color 0.2s ease;
}

.requisito-item:last-child {
  border-bottom: none;
}

.requisito-item:hover {
  transform: translateX(5px);
  color: #fff;
}

.list-icon {
  color: #ffd700;
  margin-right: 10px;
  font-size: 1.2rem;
}

/*
 * Animaciones del modal
 */
@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

@keyframes modalSlideIn {
  from {
    transform: translateY(-50px) scale(0.9);
    opacity: 0;
  }
  to {
    transform: translateY(0) scale(1);
    opacity: 1;
  }
}

@keyframes headerGlow {
  0%, 100% {
    width: 0;
  }
  50% {
    width: 100%;
  }
}
/*
 * Otros estilos ya existentes
 */
.btn-cancel-horizontal {
  background: #dc3545;
  border: 1px solid #dc3545;
  color: #fff;
  box-shadow: 0 6px 20px rgba(220, 53, 69, 0.4);
}

.btn-cancel-horizontal:hover {
  transform: translateY(-2px);
  background: linear-gradient(135deg, #b02131 0%, #dc3545 100%);
  box-shadow: 0 8px 25px rgba(220, 53, 69, 0.6);
}

/* Estilos generales y animaciones (sin cambios) */
.epic-container {
  min-height: 100vh;
  position: relative;
  overflow-x: hidden;
}

.epic-container::before {
  content: "";
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: radial-gradient(
    circle at 20% 50%,
    rgba(139, 69, 19, 0.1) 0%,
    transparent 60%
  ),
    radial-gradient(
      circle at 80% 20%,
      rgba(160, 82, 45, 0.08) 0%,
      transparent 65%
    ),
    radial-gradient(
      circle at 40% 80%,
      rgba(101, 67, 33, 0.06) 0%,
      transparent 70%
    );
  pointer-events: none;
  z-index: 0;
}

.epic-header {
  text-align: center;
  padding: 3rem 0;
  position: relative;
  z-index: 2;
}

.header-glow {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 300px;
  height: 100px;
  background: radial-gradient(
    ellipse,
    rgba(139, 69, 19, 0.2) 0%,
    transparent 70%
  );
  filter: blur(20px);
  z-index: -1;
}

.title-epic {
  font-size: 3.5rem;
  font-weight: 900;
  color: #d4af37;
  text-shadow: 0 0 15px rgba(212, 175, 55, 0.6),
    0 0 30px rgba(212, 175, 55, 0.3), 2px 2px 4px rgba(0, 0, 0, 0.8);
  margin-bottom: 1rem;
  letter-spacing: 3px;
  animation: titlePulse 3s ease-in-out infinite;
}

.title-icon {
  display: inline-block;
  animation: iconSpin 4s linear infinite;
  margin: 0 15px;
}

.subtitle-epic {
  font-size: 1.2rem;
  color: #b8860b;
  text-shadow: 0 0 8px rgba(184, 134, 11, 0.4);
  font-weight: 600;
  letter-spacing: 1px;
}

.search-epic-container {
  display: flex;
  justify-content: center;
  margin-bottom: 3rem;
  z-index: 2;
  position: relative;
}

.search-wrapper {
  position: relative;
  width: 100%;
  max-width: 600px;
}

.search-epic {
  width: 100%;
  padding: 18px 60px 18px 50px;
  font-size: 1.1rem;
  background: rgba(13, 13, 13, 0.95);
  border: 2px solid #8b4513;
  border-radius: 25px;
  color: #fff;
  backdrop-filter: blur(10px);
  transition: all 0.3s ease;
  box-shadow: 0 0 15px rgba(139, 69, 19, 0.3),
    inset 0 0 20px rgba(0, 0, 0, 0.7);
}

.search-epic:focus {
  outline: none;
  border-color: #d4af37;
  box-shadow: 0 0 20px rgba(212, 175, 55, 0.4),
    0 0 35px rgba(212, 175, 55, 0.2), inset 0 0 20px rgba(0, 0, 0, 0.7);
  transform: scale(1.02);
}

.search-epic::placeholder {
  color: #999;
}

.search-icon {
  position: absolute;
  left: 20px;
  top: 50%;
  transform: translateY(-50%);
  font-size: 1.2rem;
  color: #d4af37;
  z-index: 3;
}

.search-glow {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 100%;
  height: 100%;
  background: linear-gradient(
    45deg,
    transparent,
    rgba(255, 215, 0, 0.1),
    transparent
  );
  border-radius: 25px;
  opacity: 0;
  transition: opacity 0.3s ease;
  pointer-events: none;
}

.search-epic:focus + .search-glow {
  opacity: 1;
}

.teams-battlefield {
  padding: 0 2rem;
  z-index: 2;
  position: relative;
}

.teams-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(700px, 1fr));
  gap: 2rem;
  max-width: 1400px;
  margin: 0 auto;
}

/* Tarjetas de equipo épicas - Nuevo diseño */
.team-card-epic {
  background: linear-gradient(145deg, rgba(13, 13, 13, 0.98), rgba(0, 0, 0, 0.95));
  border: 2px solid rgba(139, 69, 19, 0.4);
  border-radius: 20px;
  padding: 2rem;
  position: relative;
  overflow: hidden;
  backdrop-filter: blur(10px);
  transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  animation: cardFadeIn 0.6s ease-out forwards;
  opacity: 0;
  transform: translateY(30px);
}

.team-card-epic:hover {
  transform: translateY(-10px) scale(1.02);
  border-color: #8b4513;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4),
    0 0 25px rgba(139, 69, 19, 0.3), inset 0 0 30px rgba(139, 69, 19, 0.08);
}

.card-glow {
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(
    circle,
    rgba(139, 69, 19, 0.08) 0%,
    transparent 70%
  );
  opacity: 0;
  transition: opacity 0.3s ease;
  pointer-events: none;
}

.team-card-epic:hover .card-glow {
  opacity: 1;
}

.card-shine {
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(
    90deg,
    transparent,
    rgba(255, 255, 255, 0.1),
    transparent
  );
  transition: left 0.6s ease;
}

.team-card-epic:hover .card-shine {
  left: 100%;
}

/* Contenido de la tarjeta - NUEVO LAYOUT */
.card-content-wrapper {
  display: flex;
  flex-direction: row;
  justify-content: space-between;
  align-items: center;
  gap: 2rem;
}

.card-left {
  display: flex;
  flex-direction: column;
  align-items: center;
  min-width: 120px;
}

.card-center {
  flex-grow: 1;
  text-align: left;
}

.card-right {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 1.5rem;
  min-width: 200px;
}

.logo-container {
  position: relative;
  margin-bottom: 1rem;
}

.team-logo-epic {
  width: 80px;
  height: 80px;
  object-fit: cover;
  border-radius: 50%;
  border: 3px solid #8b4513;
  box-shadow: 0 0 15px rgba(139, 69, 19, 0.4);
  transition: transform 0.3s ease;
}

.team-card-epic:hover .team-logo-epic {
  transform: scale(1.1);
}

.logo-ring {
  position: absolute;
  top: -5px;
  left: -5px;
  right: -5px;
  bottom: -5px;
  border: 2px solid transparent;
  border-radius: 50%;
  background: linear-gradient(45deg, #8b4513, #d4af37, #8b4513) border-box;
  mask: linear-gradient(#fff 0 0) padding-box, linear-gradient(#fff 0 0);
  mask-composite: subtract;
  animation: ringRotate 4s linear infinite;
}

.rank-badge {
  background: linear-gradient(45deg, #8b4513, #d4af37);
  color: #000;
  padding: 8px 16px;
  border-radius: 20px;
  font-weight: 800;
  font-size: 0.9rem;
  text-shadow: none;
  box-shadow: 0 4px 15px rgba(139, 69, 19, 0.4);
}

.team-name-epic {
  font-size: 2rem;
  font-family: Cambria, Cochin, Georgia, Times, "Times New Roman", serif;
  font-weight: 800;
  color: #d4af37;
  text-shadow: 0 0 12px rgba(212, 175, 55, 0.5);
  margin-bottom: 0.5rem;
  text-align: left;
  letter-spacing: 1px;
}

.team-leader {
  color: #ccc;
  font-size: 1rem;
  margin-bottom: 1rem;
}

.leader-icon {
  color: #ffd700;
  margin-right: 5px;
}

.leader-name {
  font-weight: bold;
  color: #fff;
}

.leader-location {
  font-size: 0.9em;
  color: #b8860b;
}

.team-description-short {
  color: #ccc;
  line-height: 1.5;
  font-size: 0.9rem;
  max-height: 4.5em; /* 3 líneas */
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
}

.team-stats-horizontal {
  display: flex;
  justify-content: space-around;
  width: 100%;
  gap: 1rem;
}

.stat-item-horizontal {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding: 10px;
  background: rgba(139, 69, 19, 0.15);
  border-radius: 12px;
  flex: 1;
}

.stat-icon-horizontal {
  font-size: 1.5rem;
  margin-bottom: 5px;
}

.stat-value-horizontal {
  font-size: 1.2rem;
  font-weight: 800;
  color: #ffd700;
}

.stat-label-horizontal {
  font-size: 0.8rem;
  color: #b8860b;
  font-weight: 600;
  letter-spacing: 1px;
}

.card-actions-horizontal {
  display: flex;
  flex-direction: column;
  gap: 0.8rem;
  width: 100%;
}

.btn-epic {
  flex: 1;
  min-width: 160px;
  padding: 12px 15px;
  border: none;
  border-radius: 12px;
  font-weight: 700;
  font-size: 0.9rem;
  letter-spacing: 1px;
  cursor: pointer;
  position: relative;
  overflow: hidden;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
}

.btn-join-horizontal {
  background: linear-gradient(45deg, #ffd700, #ffa500);
  color: #000;
  text-shadow: none;
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.4);
}

.btn-join-horizontal:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.6);
}

.btn-inspect-horizontal {
  background: linear-gradient(45deg, #666, #999);
  color: #fff;
  box-shadow: 0 6px 20px rgba(102, 102, 102, 0.3);
}

.btn-inspect-horizontal:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(102, 102, 102, 0.5);
  background: linear-gradient(45deg, #777, #aaa);
}

.btn-icon {
  font-size: 1.1rem;
}

.btn-glow,
.btn-glow-secondary,
.btn-glow-tertiary {
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(
    90deg,
    transparent,
    rgba(255, 255, 255, 0.2),
    transparent
  );
  transition: left 0.6s ease;
}

.btn-epic:hover .btn-glow,
.btn-epic:hover .btn-glow-secondary,
.btn-epic:hover .btn-glow-tertiary {
  left: 100%;
}

.empty-battlefield {
  text-align: center;
  padding: 4rem 2rem;
  color: #fff;
}

.empty-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
  animation: iconPulse 2s ease-in-out infinite;
}

.empty-title {
  font-size: 2rem;
  color: #ffd700;
  margin-bottom: 1rem;
  font-weight: 800;
  letter-spacing: 2px;
}

.empty-subtitle {
  font-size: 1.1rem;
  color: #ccc;
  margin-bottom: 2rem;
}

.loading-dots {
  display: flex;
  justify-content: center;
  gap: 10px;
}

.loading-dots span {
  width: 12px;
  height: 12px;
  background: #ffd700;
  border-radius: 50%;
  animation: dotPulse 1.5s ease-in-out infinite;
}

.loading-dots span:nth-child(2) {
  animation-delay: 0.3s;
}

.loading-dots span:nth-child(3) {
  animation-delay: 0.6s;
}

@keyframes titlePulse {
  0%,
  100% {
    transform: scale(1);
  }
  50% {
    transform: scale(1.05);
  }
}

@keyframes iconSpin {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}

@keyframes iconPulse {
  0%,
  100% {
    transform: scale(1);
    opacity: 0.8;
  }
  50% {
    transform: scale(1.2);
    opacity: 1;
  }
}

@keyframes cardFadeIn {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes ringRotate {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}

@keyframes dotPulse {
  0%,
  100% {
    transform: scale(1);
    opacity: 0.5;
  }
  50% {
    transform: scale(1.5);
    opacity: 1;
  }
}

:global(.epic-swal) {
  border: 2px solid #ffd700 !important;
  box-shadow: 0 0 30px rgba(255, 215, 0, 0.5) !important;
}

:global(.epic-swal-title) {
  color: #ffd700 !important;
  font-weight: 800 !important;
  text-shadow: 0 0 15px rgba(255, 215, 0, 0.6) !important;
}

:global(.epic-confirm-btn) {
  background: linear-gradient(45deg, #ffd700, #ffa500) !important;
  color: #000 !important;
  font-weight: 700 !important;
  border: none !important;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.4) !important;
}

:global(.epic-cancel-btn) {
  background: #666 !important;
  font-weight: 700 !important;
  border: none !important;
}

/* Responsive */
@media (max-width: 768px) {
  .title-epic {
    font-size: 2.5rem;
  }
  .teams-grid {
    grid-template-columns: 1fr;
    padding: 0 1rem;
  }
  .team-card-epic {
    padding: 1.5rem;
  }
  .card-content-wrapper {
    flex-direction: column;
    text-align: center;
    gap: 1.5rem;
  }
  .card-left, .card-center, .card-right {
    align-items: center;
    min-width: unset;
  }
  .team-name-epic, .team-leader, .team-description-short {
    text-align: center;
  }
  .card-actions-horizontal {
    flex-direction: column;
    justify-content: center;
  }
  .team-stats-horizontal {
    flex-wrap: wrap;
    gap: 0.5rem;
  }
  .stat-item-horizontal {
    flex: none;
    min-width: 90px;
    padding: 8px;
  }
}

@media (max-width: 480px) {
  .epic-header {
    padding: 2rem 0;
  }
  .title-epic {
    font-size: 2rem;
  }
  .search-epic {
    padding: 15px 50px 15px 45px;
    font-size: 1rem;
  }
  .team-name-epic {
    font-size: 1.5rem;
  }
}
</style>