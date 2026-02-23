<template>
  <div v-if="showResults" class="modal">
    <div class="modal-content">
      <div class="particles-container">
        <div v-for="i in 50" :key="i" class="particle" :style="getParticleStyle(i)"></div>
      </div>
      
      <div class="light-rays">
        <div v-for="i in 8" :key="i" class="light-ray" :style="{ transform: `rotate(${i * 45}deg)` }"></div>
      </div>

      <button class="close-button" @click="goToComponent">
        <span>✕</span>
      </button>
      
      <div class="creator-header">
        <div class="creator-info">
          <div class="creator-logo-container">
            <img v-if="processedCreatorLogo" :src="processedCreatorLogo" alt="Logo Creador" class="creator-logo" />
            <div v-else class="creator-sparkle">✦</div>
          </div>
          <div class="creator-details">
            <span class="creator-label">Organizado por</span>
            <router-link :to="`/perfiles/${documento}`" class="creator-name">
              {{ creatorName }}
              <span v-if="isMyDocument" class="user-tag">Tú</span>
            </router-link>
          </div>
        </div>
        <div class="header-buttons">
          <button v-if="userIsLeaderOfParticipatingTeam" class="report-button-header" @click="openReportModal" title="Reportar Partido">
            <i class="fas fa-flag"></i>
            <span>Reportar</span>
          </button>
          <button class="info-button" @click="modalInfoVisible = true" title="Información del Partido">
            <i class="fas fa-info-circle"></i>
          </button>
        </div>
      </div>

      <h2 class="result_fin">
        <span class="title-glow">Resultados Finales</span>
        <span class="party-name">"{{ nombrepartido }}"</span>
      </h2>

      <div class="result-container">
        <div v-if="isMatchTied" class="tie-result">
          <div class="tie-header">
            <h3 class="tie-title">¡EMPATE ÉPICO!</h3>
          </div>
          
          <div class="tie-teams">
            <div class="tie-team team-left">
              <div class="team-glow">
                <router-link :to="`/inspeccion_equipo/${teamA.id}`" class="winner-name">
                  <img :src="teamAWinnerLogo" alt="Logo equipo A" class="team-logo-tie" />
                </router-link>
              </div>
              <div class="team-info">
                <router-link :to="`/inspeccion_equipo/${teamA.id}`" class="winner-name">
                  <p class="winner-name">{{ teamA.name }}</p>
                </router-link>
                <div class="score-container">
                  <span class="score-number">{{ teamA.score }}</span>
                  <span v-if="isUserTeam(teamA.id)" class="team-tag">Tu Equipo</span>
                </div>
              </div>
            </div>
            
            <div class="vs-container">
              <span class="vs-text">VS</span>
              <div class="energy-orb"></div>
            </div>
            
            <div class="tie-team team-right">
              <div class="team-glow">
                <router-link :to="`/inspeccion_equipo/${teamB.id}`" class="winner-name">
                  <img :src="teamBWinnerLogo" alt="Logo equipo B" class="team-logo-tie" />
                </router-link>
              </div>
              <div class="team-info">
                <router-link :to="`/inspeccion_equipo/${teamB.id}`" class="winner-name">
                  <p class="winner-name">{{ teamB.name }}</p>
                </router-link>
                <div class="score-container">
                  <span class="score-number">{{ teamB.score }}</span>
                  <span v-if="isUserTeam(teamB.id)" class="team-tag">Tu Equipo</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div v-else class="battle-result-horizontal">
          
          <div class="winner-section-horizontal">
            <div class="winner-crown">👑</div>
            <div class="victory-aura">
              <div class="golden-rings">
                <div v-for="i in 3" :key="i" class="golden-ring" :style="{ animationDelay: `${i * 0.5}s` }"></div>
              </div>
              
              <div class="winner-content">
                <div class="winner-badge">
                   <span v-if="isUserTeam(isTeamAWinner ? teamA.id : teamB.id)" class="team-tag-position team-tag">Tu Equipo</span>
                  <span class="winner-text">🏆 CAMPEÓN</span>
                </div>
                
                <div class="winner-logo-container">
                  <router-link :to="`/inspeccion_equipo/${isTeamAWinner ? teamA.id : teamB.id}`">
                    <div class="victory-burst"></div>
                    <img :src="isTeamAWinner ? teamAWinnerLogo : teamBWinnerLogo" 
                         alt="Logo Ganador" 
                         class="winner-logo" />
                  </router-link>
                  <div class="golden-sparkles">
                    <div v-for="i in 12" :key="i" class="sparkle" :style="getSparkleStyle(i)">✦</div>
                  </div>
                </div>
                
                <div class="winner-info">
                  <h3 class="winner-name">{{ isTeamAWinner ? teamA.name : teamB.name }}</h3>
                  <div class="winner-score">
                    <span class="score-number">{{ isTeamAWinner ? teamA.score : teamB.score }}</span>
                    <span class="score-label">GOLES</span>
                  </div>
                </div>
                
                <div class="trophy-container">
                  <img src="../assets/imagenes/balondeoro.png" alt="Trofeo" class="trophy-img" />
                  <div class="trophy-glow"></div>
                </div>
              </div>
            </div>
          </div>

          <div class="battle-divider-vertical">
            <div class="vs-epic">
              <span class="vs-text-large">VS</span>
              <div class="lightning-vertical">⚡</div>
              <div class="energy-beam"></div>
            </div>
          </div>

          <div class="loser-section-horizontal">
            <div class="defeat-atmosphere">
              <div class="rain-drops">
                <div v-for="i in 15" :key="i" class="rain-drop" :style="getRainStyle(i)"></div>
              </div>
              
              <div class="loser-content">
                <div class="defeat-badge">
                   <span v-if="isUserTeam(!isTeamAWinner ? teamA.id : teamB.id)" class="team-tag-position team-tag">Tu Equipo</span>
                  <span class="defeat-text">💀 DERROTADO</span>
                </div>
                
                <div class="loser-logo-container">
                  <div class="defeat-shadow"></div>
                  <router-link :to="`/inspeccion_equipo/${!isTeamAWinner ? teamA.id : teamB.id}`">
                    <img :src="!isTeamAWinner ? teamAWinnerLogo : teamBWinnerLogo" 
                         alt="Logo Perdedor" 
                         class="loser-logo" />
                  </router-link>
                  <div class="broken-pieces">
                    <div v-for="i in 6" :key="i" class="piece" :style="getPieceStyle(i)"></div>
                  </div>
                </div>
                
                <div class="loser-info">
                  <h3 class="loser-name">{{ !isTeamAWinner ? teamA.name : teamB.name }}</h3>
                  <div class="loser-score">
                    <span class="score-number">{{ !isTeamAWinner ? teamA.score : teamB.score }}</span>
                    <span class="score-label">GOLES</span>
                  </div>
                </div>
                
                <div class="defeat-gif">
                  <img src="../assets/imagenes/perdedor_gol.png" alt="Derrota" class="defeat-img" />
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <div v-if="modalInfoVisible" class="modal-info">
    <div class="modal-content-info">
      <button class="close-button" @click="modalInfoVisible = false">✕</button>
      <div class="modal-info-header">
        <h2>Información del Partido</h2>
      </div>

      <ul>
        <div class="match-container">
          <li class="match-item">
            <img :src="processedLogoMatch" alt="Logo del Partido" class="match-logo" />
          </li>
          <li class="match-name">{{ nombrepartido }}</li>
        </div>
        <li><strong>Hora:</strong> {{ hora }}</li>
        <li><strong>Día:</strong> {{ dia }}</li> 
        <li><strong>Lugar:</strong> {{ lugar }}</li>
        <li><strong>Tipo:</strong> {{ tipo_futbol }}</li>
        <li><strong>Apuesta:</strong> {{ apuesta }}</li>
      </ul>
    </div>
  </div>

  <div v-if="reportModalVisible" class="modal-report">
    <div class="modal-content-report">
      <div class="report-header">
        <div class="report-icon">
          <i class="fas fa-flag"></i>
        </div>
        <h2>Reportar Partido</h2>
        <button class="close-button-report" @click="closeReportModal">
          <i class="fas fa-times"></i>
        </button>
      </div>
      
      <div class="report-body">
        <div class="leader-info">
          <div class="leader-badge">
            <i class="fas fa-crown"></i>
            <span>Líder del Equipo</span>
          </div>
          <p class="team-name">{{ myTeamName }}</p>
        </div>
        
        <div class="form-group">
          <label for="reportReason">
            <i class="fas fa-edit"></i>
            Motivo de reporte
          </label>
          <textarea 
            id="reportReason" 
            v-model="reportReason" 
            rows="6" 
            placeholder="Describe detalladamente el problema ocurrido durante el partido (mínimo 20 caracteres)..." 
            class="report-textarea"
          ></textarea>
          <div class="character-counter">
            <span :class="{ 'text-danger': reportReason.length < 20, 'text-success': reportReason.length >= 20 }">
              {{ reportReason.length }}/20 caracteres mínimos
            </span>
          </div>
        </div>
        
        <div class="report-footer">
          <p class="report-note">
            <i class="fas fa-info-circle"></i>
            Por favor, no envíe reportes de manera reiterada ni realice envíos masivos; esto puede ser considerado spam y conllevar la suspensión de su cuenta. Su reporte será revisado por nuestro equipo de moderación.
          </p>
          <button class="send-report-button" @click="confirmReport" :disabled="!reportReason.trim() || reportReason.trim().length < 20">
            <i class="fas fa-paper-plane"></i>
            Enviar Reporte
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import { useUsuarios } from '@/stores/usuario';
import { computed, ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import Swal from 'sweetalert2';

export default {
  setup() {
    const route = useRoute();
    const router = useRouter();
    const usuarioStore = useUsuarios();

    const modalInfoVisible = ref(false);
    const reportModalVisible = ref(false);
    const reportReason = ref('');

    const nombrepartido = ref('');
    const hora = ref('');
    const dia = ref('');
    const lugar = ref('');
    const tipo_futbol = ref('');
    const apuesta = ref('');
    const logomatch = ref('');
    const creatorName = ref('');
    const creatorLogo = ref('');
    const documento = ref('');

    const teamA = ref({ name: '', logo: '', score: 0, id: null });
    const teamB = ref({ name: '', logo: '', score: 0, id: null });

    const showResults = computed(() => teamA.value.score >= 0 && teamB.value.score >= 0);
    const isTeamAWinner = computed(() => teamA.value.score > teamB.value.score);
    const isMatchTied = computed(() => teamA.value.score === teamB.value.score);

    const isMyDocument = computed(() => usuarioStore.usuario.documento === documento.value);
    const userIsLeader = computed(() => usuarioStore.usuario.esLider);
    const userTeamId = computed(() => usuarioStore.usuario.equipo_tiene);
    const partidoId = computed(() => route.params.id);

    function isUserTeam(teamId) {
      return userTeamId.value === teamId;
    }

    const userIsLeaderOfParticipatingTeam = computed(() => {
      return userIsLeader.value && (isUserTeam(teamA.value.id) || isUserTeam(teamB.value.id));
    });

    const myTeamName = computed(() => {
      if (isUserTeam(teamA.value.id)) return teamA.value.name;
      if (isUserTeam(teamB.value.id)) return teamB.value.name;
      return '';
    });

    const processedLogoMatch = computed(() => logomatch.value ? `http://127.0.0.1:8000/${logomatch.value}` : '');
    const processedCreatorLogo = computed(() => creatorLogo.value ? `http://127.0.0.1:8000/${creatorLogo.value}` : '');
    const teamAWinnerLogo = computed(() => teamA.value.logo ? `http://127.0.0.1:8000/${teamA.value.logo}` : '');
    const teamBWinnerLogo = computed(() => teamB.value.logo ? `http://127.0.0.1:8000/${teamB.value.logo}` : '');

    function getParticleStyle(index) {
      const colors = ['#FFD700', '#FFA500', '#FFFFFF', '#C0C0C0'];
      return {
        left: Math.random() * 100 + '%',
        animationDelay: Math.random() * 5 + 's',
        background: colors[Math.floor(Math.random() * colors.length)]
      };
    }

    function getSparkleStyle(index) {
      const angle = (index * 30) + Math.random() * 30;
      const distance = 80 + Math.random() * 40;
      return {
        transform: `rotate(${angle}deg) translateY(-${distance}px)`,
        animationDelay: Math.random() * 2 + 's'
      };
    }

    function getRainStyle(index) {
      return {
        left: Math.random() * 100 + '%',
        animationDelay: Math.random() * 3 + 's',
        animationDuration: (2 + Math.random() * 2) + 's'
      };
    }

    function getPieceStyle(index) {
      const angle = Math.random() * 360;
      const distance = 30 + Math.random() * 50;
      return {
        transform: `rotate(${angle}deg) translateY(-${distance}px)`,
        animationDelay: (index * 0.1) + 's'
      };
    }

    async function fetchResultados() {
      try {
        const id = partidoId.value;
        if (!id) {
            console.error("ID del partido no encontrado en la ruta.");
            return;
        }
        const response = await axios.get(`http://localhost:8000/resultado_detallado/${id}`);
        const data = response.data;

        nombrepartido.value = data.nombre_partido;
        documento.value = data.creador.documento;
        creatorLogo.value = data.creador.logo;
        creatorName.value = data.creador.nombre;

        if (data.resultado === "Empate") {
          teamA.value = {
            id: data.equipos[0].id,
            name: data.equipos[0].nombre,
            logo: data.equipos[0].logo,
            score: data.equipos[0].goles,
          };
          teamB.value = {
            id: data.equipos[1].id,
            name: data.equipos[1].nombre,
            logo: data.equipos[1].logo,
            score: data.equipos[1].goles,
          };
        } else {
          teamA.value = {
            id: data.ganador.id,
            name: data.ganador.nombre,
            logo: data.ganador.logo,
            score: data.ganador.goles,
          };
          teamB.value = {
            id: data.perdedor.id,
            name: data.perdedor.nombre,
            logo: data.perdedor.logo,
            score: data.perdedor.goles,
          };
        }
      } catch (error) {
        console.error("Error al obtener resultados:", error);
      }
    }

    async function fetchPartidoInfo() {
      const id = partidoId.value;
      if (!id) {
          console.error("ID del partido no encontrado en la ruta.");
          return;
      }
      try {
        const response = await axios.get(`http://127.0.0.1:8000/partido/${id}`);
        const data = response.data;
        nombrepartido.value = data.name;
        logomatch.value = data.logomatch;
        hora.value = data.hora;
        dia.value = data.dia;
        lugar.value = data.lugar;
        tipo_futbol.value = data.tipo_futbol;
        apuesta.value = data.apuesta;

        teamA.value.id = data.equipo_a.id;
        teamB.value.id = data.equipo_b.id;

        creatorName.value = data.creador.nombre;
        documento.value = data.creador.documento;
      } catch (error) {
        console.error("Error al obtener los datos del partido:", error);
      }
    }

    function goToComponent() {
      const origenRuta = route.query.from;
      if (origenRuta === 'finalizar_partido') {
        router.push({ name: 'partidos_creados' });
      } else {
        router.go(-1);
      }
    }

    function openReportModal() {
      reportModalVisible.value = true;
    }

    function closeReportModal() {
      reportModalVisible.value = false;
      reportReason.value = '';
    }

    async function confirmReport() {
      if (!reportReason.value.trim()) {
        Swal.fire({
          title: 'Motivo requerido',
          text: 'Por favor, describe el motivo del reporte antes de enviarlo.',
          icon: 'warning',
          confirmButtonColor: '#FFC107',
          confirmButtonText: 'Entendido',
          background: '#1a1a1a',
          color: '#fff',
          customClass: {
            popup: 'swal-dark-theme'
          }
        });
        return;
      }

      // Validar que tenga mínimo 20 caracteres
      if (reportReason.value.trim().length < 20) {
        Swal.fire({
          title: 'Descripción muy corta',
          text: 'El motivo del reporte debe tener mínimo 20 caracteres describiendo tu problema.',
          icon: 'warning',
          confirmButtonColor: '#FFC107',
          confirmButtonText: 'Entendido',
          background: '#1a1a1a',
          color: '#fff',
          customClass: {
            popup: 'swal-dark-theme'
          }
        });
        return;
      }

      const result = await Swal.fire({
        title: '¿Estás seguro?',
        text: '¿Deseas enviar este reporte? Esta acción no se puede deshacer.',
        icon: 'question',
        showCancelButton: true,
        confirmButtonColor: '#FF6B6B',
        cancelButtonColor: '#6C757D',
        confirmButtonText: 'Sí, enviar reporte',
        cancelButtonText: 'Cancelar',
        background: '#1a1a1a',
        color: '#fff',
        customClass: {
          popup: 'swal-dark-theme'
        }
      });

      if (result.isConfirmed) {
        await sendReport();
      }
    }

    async function sendReport() {
      try {
        const id = partidoId.value;
        const parsedId = parseInt(id);

        if (isNaN(parsedId)) {
          console.error("ID de partido no válido. No se puede enviar el reporte.");
          await Swal.fire({
            title: 'Error',
            text: 'No se pudo obtener el ID del partido. Inténtalo de nuevo más tarde.',
            icon: 'error',
            confirmButtonColor: '#FF6B6B',
            confirmButtonText: 'Entendido',
            background: '#1a1a1a',
            color: '#fff',
            customClass: {
              popup: 'swal-dark-theme'
            }
          });
          return;
        }

        // 🟢 CORRECCIÓN CLAVE: Convertir explícitamente a string el documento
        const payload = {
          documento_reporta: String(usuarioStore.usuario.documento), // Forzar a string
          id_equipo_reporta: Number(usuarioStore.usuario.equipo_tiene), // Forzar a number
          id_partido_reportado: parsedId, // Ya es number
          motivo: String(reportReason.value.trim()) // Forzar a string y trim
        };

        console.log("Payload a enviar:", payload);
        console.log("Tipo de 'documento_reporta':", typeof payload.documento_reporta, "con valor:", payload.documento_reporta);
        console.log("Tipo de 'id_equipo_reporta':", typeof payload.id_equipo_reporta, "con valor:", payload.id_equipo_reporta);
        console.log("Tipo de 'id_partido_reportado':", typeof payload.id_partido_reportado, "con valor:", payload.id_partido_reportado);
        console.log("Tipo de 'motivo':", typeof payload.motivo, "con valor:", payload.motivo);

        // 🟢 CORRECCIÓN ADICIONAL: Añadir headers explícitos
        const response = await axios.post('http://localhost:8000/reportar_partido/', payload, {
          headers: {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
          }
        });

        if (response.status === 201) {
          closeReportModal();
          await Swal.fire({
            title: 'Reporte Enviado',
            text: 'Guarda todas las pruebas posibles. Nos comunicaremos contigo en cualquier momento. ¡Paciencia!',
            icon: 'success',
            confirmButtonColor: '#4CAF50',
            confirmButtonText: 'Entendido',
            background: '#1a1a1a',
            color: '#fff',
            customClass: {
              popup: 'swal-dark-theme'
            }
          });
        }
      } catch (error) {
        console.error("Error al enviar el reporte:", error.response ? error.response.data : error.message);
        let errorMessage = 'No se pudo enviar el reporte. Inténtalo nuevamente.';
        
        // 🟢 MANEJO MEJORADO DE ERRORES
        if (error.response) {
          if (error.response.status === 422) {
            console.error("Error de validación 422:", error.response.data);
            if (error.response.data.detail && Array.isArray(error.response.data.detail)) {
              const validationErrors = error.response.data.detail.map(err => `${err.loc?.join('.')}: ${err.msg}`).join(', ');
              errorMessage = `Error de validación: ${validationErrors}`;
            } else if (error.response.data.detail) {
              errorMessage = error.response.data.detail;
            }
          } else if (error.response.data && error.response.data.detail) {
            errorMessage = error.response.data.detail;
          }
        }

        await Swal.fire({
          title: 'Error',
          text: errorMessage,
          icon: 'error',
          confirmButtonColor: '#FF6B6B',
          confirmButtonText: 'Entendido',
          background: '#1a1a1a',
          color: '#fff',
          customClass: {
            popup: 'swal-dark-theme'
          }
        });
      }
    }

    onMounted(() => {
      fetchResultados();
      fetchPartidoInfo();
    });

    return {
      modalInfoVisible,
      reportModalVisible,
      reportReason,
      nombrepartido,
      hora,
      dia,
      lugar,
      tipo_futbol,
      apuesta,
      teamA,
      teamB,
      creatorName,
      creatorLogo,
      documento,
      showResults,
      isTeamAWinner,
      isMatchTied,
      isMyDocument,
      isUserTeam,
      userIsLeaderOfParticipatingTeam,
      myTeamName,
      processedLogoMatch,
      processedCreatorLogo,
      teamAWinnerLogo,
      teamBWinnerLogo,
      getParticleStyle,
      getSparkleStyle,
      getRainStyle,
      getPieceStyle,
      goToComponent,
      openReportModal,
      closeReportModal,
      confirmReport,
      sendReport,
    };
  },
};
</script>
<style scoped>
/* ESTILOS BASE */
.modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 50%, #1a1a1a 100%);
  display: flex;
  justify-content: center;
  align-items: flex-start;
  z-index: 1000;
  overflow-y: auto;
  padding: 20px 0;
  box-sizing: border-box;
}

.modal-content {
  position: relative;
  width: 95%;
  max-width: 1200px;
  min-height: calc(100vh - 40px);
  max-height: none;
  background: radial-gradient(ellipse at center, rgba(0,0,0,0.9) 0%, rgba(0,0,0,0.95) 100%);
  border: 3px solid #FFD700;
  border-radius: 20px;
  padding: 30px;
  box-shadow: 
    0 0 50px rgba(255, 215, 0, 0.5),
    inset 0 0 30px rgba(255, 215, 0, 0.1);
  overflow: visible;
  margin: auto;
  box-sizing: border-box;
  display: flex;
  flex-direction: column;
}

/* HEADER CON BOTONES */
.creator-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding: 15px;
  background: linear-gradient(45deg, rgba(255, 215, 0, 0.1), rgba(255, 165, 0, 0.05));
  border: 1px solid rgba(255, 215, 0, 0.3);
  border-radius: 15px;
  backdrop-filter: blur(5px);
  flex-shrink: 0;
}

.header-buttons {
  display: flex;
  gap: 10px;
  align-items: center;
}

.report-button-header {
  display: flex;
  align-items: center;
  gap: 8px;
  background: linear-gradient(135deg, #FF6B6B, #FF4757);
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 20px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 2px 10px rgba(255, 107, 107, 0.3);
  font-size: 0.9rem;
}

.report-button-header:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 20px rgba(255, 107, 107, 0.4);
  background: linear-gradient(135deg, #FF5252, #FF3742);
}

.info-button {
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #e2e24a, #bdab35);
  color: white;
  border: none;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  font-size: 1.2rem;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 2px 10px #e2df4a4d;
}

.info-button:hover {
  transform: translateY(-2px) scale(1.1);
  box-shadow: 0 4px 20px rgb(248, 153, 1);
}

/* MODAL DE REPORTE MEJORADO ULTRA RESPONSIVO */
.modal-report {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.85);
  backdrop-filter: blur(5px);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1001;
  animation: fadeIn 0.3s ease-out;
  padding: 15px;
  box-sizing: border-box;
  overflow-y: auto;
}

.modal-content-report {
  background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%);
  border: 2px solid #FF6B6B;
  border-radius: 15px;
  width: 100%;
  max-width: 550px;
  max-height: 95vh;
  overflow-y: auto;
  position: relative;
  box-shadow: 
    0 15px 50px rgba(0, 0, 0, 0.6),
    0 0 25px rgba(255, 107, 107, 0.2);
  animation: slideUp 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94);
  margin: auto;
}

.report-header {
  background: linear-gradient(135deg, #FF6B6B, #FF4757);
  padding: 20px 15px;
  color: white;
  position: sticky;
  top: 0;
  display: flex;
  align-items: center;
  gap: 12px;
  z-index: 10;
  border-radius: 13px 13px 0 0;
}

.report-icon {
  background: rgba(255, 255, 255, 0.15);
  width: 45px;
  height: 45px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.3rem;
  flex-shrink: 0;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
}

.report-header h2 {
  margin: 0;
  font-size: 1.6rem;
  font-weight: 700;
  flex: 1;
  line-height: 1.2;
}

.close-button-report {
  position: absolute;
  top: 12px;
  right: 12px;
  background: rgba(255, 255, 255, 0.1);
  border: none;
  color: white;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
  font-size: 1rem;
  backdrop-filter: blur(10px);
}

.close-button-report:hover {
  background: rgba(255, 255, 255, 0.2);
  transform: rotate(90deg) scale(1.1);
}

.report-body {
  padding: 25px 20px;
  color: white;
}

.leader-info {
  background: linear-gradient(135deg, rgba(255, 215, 0, 0.08), rgba(255, 165, 0, 0.04));
  border: 1px solid rgba(255, 215, 0, 0.25);
  border-radius: 12px;
  padding: 18px 15px;
  margin-bottom: 22px;
  text-align: center;
}

.leader-badge {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  color: #FFD700;
  font-weight: 600;
  margin-bottom: 8px;
  font-size: 1rem;
}

.leader-badge i {
  font-size: 1.1rem;
}

.team-name {
  font-size: 1.25rem;
  font-weight: 700;
  color: #FFD700;
  margin: 0;
  text-shadow: 0 0 8px rgba(255, 215, 0, 0.3);
  word-break: break-word;
}

.form-group {
  margin-bottom: 20px;
}

.form-group label {
  display: flex;
  align-items: center;
  gap: 6px;
  color: #E0E0E0;
  font-weight: 600;
  margin-bottom: 8px;
  font-size: 1rem;
}

.form-group label i {
  font-size: 0.9rem;
  color: #FF6B6B;
}

.report-textarea {
  width: 100%;
  background: rgba(0, 0, 0, 0.4);
  border: 2px solid rgba(255, 255, 255, 0.1);
  border-radius: 10px;
  color: white;
  padding: 12px;
  resize: vertical;
  min-height: 100px;
  font-family: inherit;
  font-size: 0.95rem;
  line-height: 1.4;
  transition: all 0.3s ease;
  box-sizing: border-box;
}

.report-textarea:focus {
  outline: none;
  border-color: #FF6B6B;
  box-shadow: 0 0 0 2px rgba(255, 107, 107, 0.15);
  background: rgba(0, 0, 0, 0.5);
}

.report-textarea::placeholder {
  color: rgba(255, 255, 255, 0.4);
  font-style: italic;
  font-size: 0.9rem;
}

.character-counter {
  margin-top: 6px;
  text-align: right;
  font-size: 0.8rem;
}

.text-danger {
  color: #ff6b6b;
}

.text-success {
  color: #4CAF50;
}

.report-footer {
  display: flex;
  flex-direction: column;
  gap: 15px;
  align-items: center;
}

.report-note {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  color: rgba(255, 255, 255, 0.7);
  font-size: 0.85rem;
  text-align: left;
  background: rgba(74, 144, 226, 0.08);
  padding: 12px;
  border-radius: 8px;
  border-left: 3px solid #4A90E2;
  line-height: 1.4;
}

.report-note i {
  margin-top: 2px;
  flex-shrink: 0;
  color: #4A90E2;
  font-size: 0.9rem;
}

.send-report-button {
  display: flex;
  align-items: center;
  gap: 8px;
  background: linear-gradient(135deg, #4CAF50, #45A049);
  color: white;
  border: none;
  padding: 12px 25px;
  border-radius: 20px;
  font-weight: 600;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 3px 12px rgba(76, 175, 80, 0.3);
  min-width: 150px;
  justify-content: center;
}

.send-report-button:hover:not(:disabled) {
  transform: translateY(-1px);
  box-shadow: 0 5px 20px rgba(76, 175, 80, 0.4);
  background: linear-gradient(135deg, #45A049, #3D8B40);
}

.send-report-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  transform: none;
  box-shadow: 0 2px 8px rgba(76, 175, 80, 0.2);
}

.send-report-button i {
  font-size: 0.9rem;
}

/* SWEETALERT2 CUSTOM STYLES */
.swal-dark-theme {
  border-radius: 15px !important;
  border: 2px solid #FFD700 !important;
}

/* PARTÍCULAS DE FONDO */
.particles-container {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 0;
}

.particle {
  position: absolute;
  width: 4px;
  height: 4px;
  border-radius: 50%;
  animation: float 5s infinite ease-in-out;
}

@keyframes float {
  0%, 100% { transform: translateY(100vh) rotate(0deg); opacity: 0; }
  10% { opacity: 1; }
  90% { opacity: 1; }
  100% { transform: translateY(-20px) rotate(360deg); opacity: 0; }
}

/* RAYOS DE LUZ */
.light-rays {
  position: absolute;
  top: 50%;
  left: 50%;
  width: 200px;
  height: 200px;
  transform: translate(-50%, -50%);
  pointer-events: none;
  z-index: 0;
}

.light-ray {
  position: absolute;
  top: 50%;
  left: 50%;
  width: 2px;
  height: 100px;
  background: linear-gradient(to top, transparent, rgba(255, 215, 0, 0.3), transparent);
  transform-origin: bottom center;
  animation: rotate 8s linear infinite;
}

@keyframes rotate {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

/* BOTÓN CERRAR */
.close-button {
  position: absolute;
  top: 15px;
  right: 15px;
  background: linear-gradient(45deg, #FFD700, #FFA500);
  color: #000;
  border: none;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  font-size: 20px;
  font-weight: bold;
  cursor: pointer;
  z-index: 10;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.4);
}

.close-button:hover {
  transform: scale(1.1);
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.6);
}

/* ESTILOS PARA EL LOGO DEL CREADOR Y LA ETIQUETA 'TÚ' */
.creator-info {
  display: flex;
  align-items: center;
  gap: 15px;
}

.creator-logo-container {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  overflow: hidden;
  background-color: var(--color-dorado, #FFD700);
  display: flex;
  justify-content: center;
  align-items: center;
  position: relative;
  flex-shrink: 0;
}

.creator-logo {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border: 2px solid #FFD700;
  animation: creatorGlow 3s infinite;
}

@keyframes creatorGlow {
  0%, 100% { box-shadow: 0 0 10px rgba(255, 215, 0, 0.5); }
  50% { box-shadow: 0 0 20px rgba(255, 215, 0, 0.8); }
}

.creator-sparkle {
  color: #FFD700;
  font-size: 1.5rem;
  animation: sparkle 2s infinite;
}

@keyframes sparkle {
  0%, 100% { opacity: 0.7; transform: scale(1); }
  50% { opacity: 1; transform: scale(1.2); }
}

.creator-details {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  min-width: 0;
}

.creator-label {
  font-size: 0.9rem;
  color: #C0C0C0;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.creator-name {
  font-size: 1.3rem;
  color: #FFD700;
  font-weight: bold;
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.6);
  text-decoration: none;
  cursor: pointer;
  transition: all 0.3s ease;
  word-break: break-word;
}

.creator-name:hover {
  color: #fffacd;
  text-decoration: underline;
  text-shadow: 0 0 15px rgba(255, 255, 200, 0.8);
}

.user-tag {
  background-color: var(--color-azul, #fadf7d);
  color: var(--color-blanco, #000000);
  font-weight: bold;
  text-shadow: 
    -1px -1px 0 rgba(255, 255, 255, 0.392),
     1px -1px 0 rgba(255, 255, 255, 0.511),
    -1px  1px 0 rgba(255, 255, 255, 0.433),
     1px  1px 0 rgba(255, 255, 255, 0.36); 
  padding: 2px 6px;
  border-radius: 4px;
  margin-left: 8px;
  font-size: 0.8em;
  vertical-align: middle;
}

/* TÍTULO */
.result_fin {
  text-align: center;
  margin-bottom: 30px;
  color: #FFD700;
  font-size: 2.5rem;
  font-weight: bold;
  text-shadow: 0 0 20px rgba(255, 215, 0, 0.8);
  flex-shrink: 0;
}

.title-glow {
  display: block;
  animation: glow 2s ease-in-out infinite alternate;
}

.party-name {
  display: block;
  font-size: 1.2rem;
  color: #FFFFFF;
  margin-top: 10px;
  font-weight: normal;
}

@keyframes glow {
  from { text-shadow: 0 0 20px rgba(255, 215, 0, 0.8); }
  to { text-shadow: 0 0 30px rgba(255, 215, 0, 1), 0 0 40px rgba(255, 215, 0, 0.8); }
}

/* CONTAINER PRINCIPAL DE RESULTADOS */
.result-container {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  min-height: 0;
}

/* EMPATE */
.tie-result {
  text-align: center;
  padding: 40px 20px;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.tie-header {
  margin-bottom: 40px;
}

.tie-title {
  font-size: 3rem;
  color: #FFD700;
  text-shadow: 0 0 20px rgba(255, 215, 0, 0.8);
  margin-bottom: 20px;
  animation: pulse 2s infinite;
}

.tie-teams {
  display: flex;
  justify-content: space-around;
  align-items: center;
  gap: 40px;
  flex-wrap: wrap;
}

.tie-team {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 30px 20px;
  background: rgba(255, 215, 0, 0.1);
  border: 2px solid #FFD700;
  border-radius: 20px;
  animation: shimmer 3s infinite;
  min-width: 200px;
  flex: 1;
  max-width: 300px;
}

.team-glow {
  position: relative;
  margin-bottom: 20px;
}

.team-logo-tie {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  border: 3px solid #FFD700;
  animation: spin 4s linear infinite;
  object-fit: cover;
}

.team-info {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
}

.score-container {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.score-number {
  font-size: 2rem;
  font-weight: bold;
  color: #FFFFFF;
  text-shadow: 0 0 10px rgba(255, 255, 255, 0.8);
}

.vs-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
  flex-shrink: 0;
}

.vs-text {
  font-size: 3rem;
  font-weight: bold;
  color: #FFFFFF;
  text-shadow: 0 0 15px rgba(255, 255, 255, 0.8);
  animation: pulse 1.5s infinite;
}

.energy-orb {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  background: radial-gradient(circle, #FFD700, #FFA500);
  animation: energyPulse 2s infinite;
  box-shadow: 0 0 30px rgba(255, 215, 0, 0.8);
}

@keyframes energyPulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.2); }
}

/* BATALLA HORIZONTAL */
.battle-result-horizontal {
  display: flex;
  height: 100%;
  gap: 20px;
  align-items: stretch;
  min-height: 500px;
}

/* SECCIÓN GANADOR HORIZONTAL */
.winner-section-horizontal {
  flex: 1;
  position: relative;
  background: linear-gradient(135deg, rgba(255, 215, 0, 0.2) 0%, rgba(255, 165, 0, 0.1) 100%);
  border: 3px solid #FFD700;
  border-radius: 25px;
  padding: 30px 20px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  justify-content: center;
  box-shadow: 
    0 0 30px rgba(255, 215, 0, 0.4),
    inset 0 0 30px rgba(255, 215, 0, 0.1);
}

.winner-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
  z-index: 2;
  position: relative;
}

.winner-crown {
  position: absolute;
  top: 20px;
  left: 50%;
  transform: translateX(-50%);
  font-size: 3rem;
  animation: bounce 2s infinite;
  z-index: 3;
}

@keyframes bounce {
  0%, 20%, 50%, 80%, 100% { transform: translateX(-50%) translateY(0); }
  40% { transform: translateX(-50%) translateY(-10px); }
  60% { transform: translateX(-50%) translateY(-5px); }
}

.victory-aura {
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
  width: 100%;
}

.golden-rings {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  pointer-events: none;
  z-index: 0;
}

.golden-ring {
  position: absolute;
  border: 3px solid #FFD700;
  border-radius: 50%;
  animation: expandRing 3s infinite;
}

.golden-ring:nth-child(1) { width: 200px; height: 200px; }
.golden-ring:nth-child(2) { width: 300px; height: 300px; }
.golden-ring:nth-child(3) { width: 400px; height: 400px; }

@keyframes expandRing {
  0% { transform: translate(-50%, -50%) scale(0); opacity: 1; }
  100% { transform: translate(-50%, -50%) scale(1); opacity: 0; }
}

.winner-badge {
  background: linear-gradient(45deg, #FFD700, #FFA500);
  color: #000;
  padding: 12px 25px;
  margin-top: 50px;
  border-radius: 30px;
  font-weight: bold;
  font-size: 1.3rem;
  animation: glow 2s infinite alternate;
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.6);
  text-transform: uppercase;
  letter-spacing: 1px;
  position: relative;
}

.team-tag-position {
  position: absolute;
  top: -15px;
  left: 50%;
  transform: translateX(-50%);
  white-space: nowrap;
  z-index: 10;
}

.team-tag {
  background-color: var(--color-azul, #fddf7d);
  color: var(--color-blanco, #000000);
  font-weight: bold;
  border: solid black 2px;
  padding: 2px 8px;
  border-radius: 20px;
  font-size: 0.7em;
  text-transform: uppercase;
}

.winner-logo-container {
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.victory-burst {
  position: absolute;
  width: 200px;
  height: 200px;
  background: radial-gradient(circle, rgba(255, 215, 0, 0.4) 0%, transparent 70%);
  border-radius: 50%;
  animation: burst 2s infinite;
  z-index: 0;
}

@keyframes burst {
  0% { transform: scale(0.8); opacity: 1; }
  100% { transform: scale(1.5); opacity: 0; }
}

.winner-logo {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  border: 4px solid #FFD700;
  animation: victoryGlow 3s infinite;
  z-index: 2;
  object-fit: cover;
  position: relative;
}

@keyframes victoryGlow {
  0%, 100% { box-shadow: 0 0 20px rgba(255, 215, 0, 0.8); }
  50% { box-shadow: 0 0 40px rgba(255, 215, 0, 1), 0 0 60px rgba(255, 215, 0, 0.6); }
}

.golden-sparkles {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  pointer-events: none;
  z-index: 1;
}

.sparkle {
  position: absolute;
  color: #FFD700;
  font-size: 1.5rem;
  animation: sparkle 2s infinite;
}

.winner-info {
  text-align: center;
}

.winner-name {
  font-size: 2rem;
  color: #FFD700;
  text-shadow: 0 0 15px rgba(255, 215, 0, 0.8);
  margin-bottom: 10px;
  text-decoration: none;
  word-break: break-word;
}

.winner-score {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.score-label {
  font-size: 1rem;
  color: #C0C0C0;
}

.trophy-container {
  position: relative;
}

.trophy-img {
  width: 80px;
  height: 80px;
  animation: trophy 3s infinite;
}

@keyframes trophy {
  0%, 100% { transform: rotate(-5deg); }
  50% { transform: rotate(5deg); }
}

.trophy-glow {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 100px;
  height: 100px;
  background: radial-gradient(circle, rgba(255, 215, 0, 0.4) 0%, transparent 70%);
  border-radius: 50%;
  animation: trophyGlow 2s infinite;
}

@keyframes trophyGlow {
  0%, 100% { opacity: 0.5; transform: translate(-50%, -50%) scale(1); }
  50% { opacity: 1; transform: translate(-50%, -50%) scale(1.2); }
}

/* SEPARADOR VERTICAL */
.battle-divider-vertical {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: 0 15px;
  position: relative;
  flex-shrink: 0;
  min-width: 80px;
}

.vs-epic {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 15px;
  position: relative;
}

.vs-text-large {
  font-size: 4rem;
  font-weight: bold;
  color: #FFFFFF;
  text-shadow: 
    0 0 20px rgba(255, 255, 255, 0.8),
    0 0 40px rgba(255, 215, 0, 0.6);
  animation: vsGlow 2s infinite alternate;
  transform: rotate(-10deg);
}

@keyframes vsGlow {
  from { 
    text-shadow: 
      0 0 20px rgba(255, 255, 255, 0.8),
      0 0 40px rgba(255, 215, 0, 0.6);
  }
  to { 
    text-shadow: 
      0 0 30px rgba(255, 255, 255, 1),
      0 0 60px rgba(255, 215, 0, 0.8),
      0 0 80px rgba(255, 165, 0, 0.4);
  }
}

.lightning-vertical {
  font-size: 3rem;
  color: #87CEEB;
  animation: lightningFlash 0.5s infinite alternate;
}

@keyframes lightningFlash {
  from { 
    color: #87CEEB; 
    text-shadow: 0 0 20px #87CEEB; 
    transform: scale(1);
  }
  to { 
    color: #FFFFFF; 
    text-shadow: 0 0 40px #FFFFFF, 0 0 60px #87CEEB; 
    transform: scale(1.2);
  }
}

.energy-beam {
  width: 4px;
  height: 200px;
  background: linear-gradient(
    to bottom,
    transparent,
    rgba(135, 206, 235, 0.8),
    rgba(255, 255, 255, 0.9),
    rgba(135, 206, 235, 0.8),
    transparent
  );
  animation: energyFlow 1.5s infinite;
  border-radius: 2px;
}

@keyframes energyFlow {
  0%, 100% { opacity: 0.3; transform: scaleY(0.8); }
  50% { opacity: 1; transform: scaleY(1.2); }
}

/* SECCIÓN PERDEDOR HORIZONTAL */
.loser-section-horizontal {
  flex: 1;
  position: relative;
  background: linear-gradient(135deg, rgba(64, 64, 64, 0.4) 0%, rgba(32, 32, 32, 0.6) 100%);
  border: 3px solid #696969;
  border-radius: 25px;
  padding: 30px 20px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  justify-content: center;
  box-shadow: 
    0 0 20px rgba(0, 0, 0, 0.5),
    inset 0 0 30px rgba(0, 0, 0, 0.3);
}

.loser-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
  z-index: 2;
  position: relative;
}

.defeat-atmosphere {
  position: relative;
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100%;
  width: 100%;
}

.rain-drops {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 0;
}

.rain-drop {
  position: absolute;
  width: 2px;
  height: 20px;
  background: linear-gradient(to bottom, transparent, rgba(135, 206, 235, 0.6));
  animation: rain 3s linear infinite;
}

@keyframes rain {
  0% { transform: translateY(-20px); opacity: 0; }
  10% { opacity: 1; }
  100% { transform: translateY(100vh); opacity: 0; }
}

.defeat-badge {
  background: linear-gradient(45deg, #696969, #404040);
  color: #FFFFFF;
  padding: 12px 25px;
  border-radius: 30px;
  font-weight: bold;
  font-size: 1.3rem;
  opacity: 0.9;
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.6);
  text-transform: uppercase;
  letter-spacing: 1px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  position: relative;
}

.loser-logo-container {
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.defeat-shadow {
  position: absolute;
  width: 150px;
  height: 150px;
  background: radial-gradient(circle, rgba(0, 0, 0, 0.6) 0%, transparent 70%);
  border-radius: 50%;
  animation: shadow 3s infinite;
  z-index: 0;
}

@keyframes shadow {
  0%, 100% { transform: scale(0.8); opacity: 0.3; }
  50% { transform: scale(1.2); opacity: 0.6; }
}

.loser-logo {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  border: 4px solid #696969;
  filter: grayscale(50%);
  animation: defeat 4s infinite;
  z-index: 2;
  object-fit: cover;
  position: relative;
}

@keyframes defeat {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(0.95); }
}

.broken-pieces {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  pointer-events: none;
  z-index: 1;
}

.piece {
  position: absolute;
  width: 8px;
  height: 8px;
  background: #696969;
  animation: break 3s infinite;
}

@keyframes break {
  0% { opacity: 0; transform: scale(0); }
  20% { opacity: 1; transform: scale(1); }
  100% { opacity: 0; transform: scale(0) translateY(-50px); }
}

.loser-info {
  text-align: center;
}

.loser-name {
  font-size: 2rem;
  color: #C0C0C0;
  text-shadow: 0 0 10px rgba(192, 192, 192, 0.5);
  margin-bottom: 10px;
  opacity: 0.8;
  word-break: break-word;
}

.loser-score {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.defeat-gif {
  position: relative;
}

.defeat-img {
  width: 80px;
  height: 80px;
  filter: grayscale(30%);
  animation: sadness 3s infinite;
}

@keyframes sadness {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(5px); }
}

/* MODAL DE INFORMACIÓN */
.modal-info {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.7);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  animation: fadeIn 0.3s ease-out;
  padding: 20px;
  box-sizing: border-box;
  overflow-y: auto;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.modal-content-info {
  background-color: #1a1a1a;
  color: #f0f0f0;
  padding: 30px;
  border-radius: 12px;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.5);
  position: relative;
  width: 100%;
  max-width: 450px;
  max-height: 90vh;
  overflow-y: auto;
  transform: translateY(-20px);
  animation: slideIn 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94) forwards;
  border: 1px solid #333;
  margin: auto;
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateY(-50px) scale(0.9);
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

.modal-info-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.modal-content-info h2 {
  color: #ffd700;
  text-align: center;
  margin-bottom: 25px;
  font-size: 2.2em;
  text-shadow: 0 0 8px rgba(255, 215, 0, 0.4);
}

.modal-content-info ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.modal-content-info li {
  padding: 12px 0;
  border-bottom: 1px solid #444;
  display: flex;
  justify-content: space-between;
  align-items: center;
  transition: background-color 0.3s ease, transform 0.2s ease;
}

.modal-content-info li:last-child {
  border-bottom: none;
}

.modal-content-info li:hover {
  background-color: rgba(60, 60, 60, 0.3);
  transform: translateX(5px);
  border-radius: 4px;
}

.modal-content-info li strong {
  color: #d0d0d0;
  min-width: 80px;
}

.match-container {
  display: flex;
  align-items: center;
  gap: 1rem;
  background: linear-gradient(135deg, #111 0%, #222 100%);
  padding: 1rem 1.5rem;
  border-radius: 1rem;
  box-shadow: 0 0 15px rgba(255, 215, 0, 0.2);
  list-style: none;
  border: 1px solid rgba(255, 215, 0, 0.4);
  max-width: 400px;
  margin: auto;
  transition: transform 0.3s ease;
}

.match-container:hover {
  transform: scale(1.02);
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.5);
}

.match-logo {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  border: 2px solid #FFD700;
  object-fit: cover;
  background-color: #fff;
  flex-shrink: 0;
}

.match-name {
  font-size: 1.2rem;
  font-weight: bold;
  color: #FFD700;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  text-shadow: 1px 1px 2px black;
  word-break: break-word;
}

/* ANIMACIONES GENERALES */
@keyframes pulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.05); }
}

@keyframes shimmer {
  0%, 100% { box-shadow: 0 0 20px rgba(255, 215, 0, 0.3); }
  50% { box-shadow: 0 0 30px rgba(255, 215, 0, 0.6); }
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateY(50px) scale(0.9);
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

/* ===== RESPONSIVE DESIGN ULTRA MEJORADO ===== */

/* TABLET LANDSCAPE (1024px) */
@media (max-width: 1024px) {
  .modal-content {
    padding: 25px 20px;
  }
  
  .battle-result-horizontal {
    min-height: 450px;
  }
  
  .winner-section-horizontal,
  .loser-section-horizontal {
    padding: 25px 15px;
  }
  
  .vs-text-large {
    font-size: 3.5rem;
  }

  /* Modal de reporte para tablet */
  .modal-content-report {
    max-width: 480px;
  }

  .report-header {
    padding: 18px 15px;
  }

  .report-icon {
    width: 42px;
    height: 42px;
    font-size: 1.25rem;
  }

  .report-header h2 {
    font-size: 1.5rem;
  }
}

/* TABLET PORTRAIT (768px) */
@media (max-width: 768px) {
  .modal {
    padding: 10px 0;
  }
  
  .modal-content {
    width: 98%;
    min-height: calc(100vh - 20px);
    padding: 20px 15px;
    border-width: 2px;
  }
  
  .creator-header {
    flex-direction: column;
    gap: 15px;
    text-align: center;
    padding: 15px 10px;
  }

  .header-buttons {
    justify-content: center;
    width: 100%;
  }

  .report-button-header {
    font-size: 0.8rem;
    padding: 6px 12px;
  }

  .info-button {
    width: 35px;
    height: 35px;
    font-size: 1rem;
  }
  
  .battle-result-horizontal {
    flex-direction: column;
    gap: 20px;
    min-height: auto;
  }
  
  .battle-divider-vertical {
    flex-direction: row;
    padding: 15px 0;
    min-width: auto;
  }
  
  .energy-beam {
    width: 200px;
    height: 4px;
  }
  
  .vs-text-large {
    font-size: 2.5rem;
  }
  
  .lightning-vertical {
    font-size: 2rem;
  }
  
  .creator-info {
    flex-direction: column;
    gap: 10px;
  }
  
  .creator-details {
    align-items: center;
    text-align: center;
  }
  
  .creator-name {
    font-size: 1.1rem;
  }
  
  .winner-content,
  .loser-content {
    gap: 15px;
  }
  
  .tie-teams {
    flex-direction: column;
    gap: 30px;
  }
  
  .tie-team {
    min-width: auto;
    width: 100%;
    max-width: none;
    padding: 25px 15px;
  }
  
  .result_fin {
    font-size: 2rem;
    margin-bottom: 20px;
  }
  
  .title-glow {
    font-size: 2rem;
  }
  
  .party-name {
    font-size: 1rem;
  }
  
  .winner-name,
  .loser-name {
    font-size: 1.5rem;
  }
  
  .winner-logo,
  .loser-logo,
  .team-logo-tie {
    width: 90px;
    height: 90px;
  }
  
  .winner-crown {
    font-size: 2rem;
    top: 15px;
  }
  
  .winner-badge,
  .defeat-badge {
    font-size: 1rem;
    padding: 10px 20px;
    margin-top: 35px;
  }
  
  .tie-title {
    font-size: 2rem;
  }
  
  .vs-text {
    font-size: 2rem;
  }

  /* Modal de reporte responsive para tablet */
  .modal-content-report {
    width: 90%;
    max-width: 420px;
    margin: 15px;
    max-height: 92vh;
    border-radius: 12px;
  }

  .report-header {
    padding: 16px 12px;
    gap: 10px;
    border-radius: 10px 10px 0 0;
  }

  .report-icon {
    width: 40px;
    height: 40px;
    font-size: 1.2rem;
  }

  .report-header h2 {
    font-size: 1.4rem;
    line-height: 1.3;
  }

  .close-button-report {
    width: 30px;
    height: 30px;
    font-size: 0.9rem;
    top: 10px;
    right: 10px;
  }

  .report-body {
    padding: 20px 15px;
  }

  .leader-info {
    padding: 15px 12px;
    border-radius: 10px;
    margin-bottom: 18px;
  }

  .leader-badge {
    font-size: 0.95rem;
    gap: 5px;
  }

  .leader-badge i {
    font-size: 1rem;
  }

  .team-name {
    font-size: 1.15rem;
  }

  .form-group {
    margin-bottom: 18px;
  }

  .form-group label {
    font-size: 0.95rem;
    margin-bottom: 6px;
  }

  .form-group label i {
    font-size: 0.85rem;
  }

  .report-textarea {
    padding: 10px;
    min-height: 90px;
    font-size: 0.9rem;
    border-radius: 8px;
  }

  .report-textarea::placeholder {
    font-size: 0.85rem;
  }

  .character-counter {
    font-size: 0.75rem;
    margin-top: 5px;
  }

  .report-footer {
    gap: 12px;
  }

  .report-note {
    font-size: 0.8rem;
    padding: 10px;
    gap: 6px;
    line-height: 1.3;
  }

  .report-note i {
    font-size: 0.8rem;
  }

  .send-report-button {
    padding: 10px 20px;
    font-size: 0.95rem;
    gap: 6px;
    min-width: 140px;
    border-radius: 18px;
  }

  .send-report-button i {
    font-size: 0.8rem;
  }
  
  .modal-content-info {
    width: 90%;
    padding: 25px 20px;
    max-height: 85vh;
    border-radius: 10px;
  }
  
  .modal-content-info h2 {
    font-size: 1.8rem;
  }
  
  .match-container {
    padding: 0.8rem 1rem;
    gap: 0.8rem;
    max-width: none;
    border-radius: 0.8rem;
  }
  
  .match-logo {
    width: 50px;
    height: 50px;
  }
  
  .match-name {
    font-size: 1rem;
  }
}

/* MÓVIL GRANDE (480px) */
@media (max-width: 480px) {
  .modal-content {
    padding: 15px 10px;
  }
  
  .result_fin {
    font-size: 1.8rem;
  }
  
  .title-glow {
    font-size: 1.8rem;
  }
  
  .winner-name,
  .loser-name {
    font-size: 1.3rem;
  }
  
  .winner-logo,
  .loser-logo,
  .team-logo-tie {
    width: 80px;
    height: 80px;
  }
  
  .vs-text-large {
    font-size: 2rem;
  }
  
  .winner-badge,
  .defeat-badge {
    font-size: 0.9rem;
    padding: 8px 16px;
  }
  
  .tie-title {
    font-size: 1.8rem;
  }
  
  .creator-name {
    font-size: 1rem;
  }
  
  .creator-logo-container {
    width: 40px;
    height: 40px;
  }
  
  .score-number {
    font-size: 1.5rem;
  }
  
  .battle-result-horizontal {
    gap: 15px;
  }
  
  .winner-section-horizontal,
  .loser-section-horizontal {
    padding: 20px 10px;
  }

  /* Modal de reporte ultra responsivo para móvil */
  .modal-report {
    padding: 10px;
  }

  .modal-content-report {
    width: 95%;
    max-width: none;
    margin: 5px;
    max-height: 96vh;
    border-radius: 10px;
    border-width: 1px;
  }

  .report-header {
    padding: 14px 10px;
    gap: 8px;
    border-radius: 9px 9px 0 0;
  }

  .report-icon {
    width: 35px;
    height: 35px;
    font-size: 1.1rem;
  }

  .report-header h2 {
    font-size: 1.2rem;
    line-height: 1.2;
  }

  .close-button-report {
    width: 28px;
    height: 28px;
    font-size: 0.8rem;
    top: 8px;
    right: 8px;
  }

  .report-body {
    padding: 16px 12px;
  }

  .leader-info {
    padding: 12px 10px;
    border-radius: 8px;
    margin-bottom: 16px;
  }

  .leader-badge {
    font-size: 0.85rem;
    gap: 4px;
    margin-bottom: 6px;
  }

  .leader-badge i {
    font-size: 0.9rem;
  }

  .team-name {
    font-size: 1rem;
  }

  .form-group {
    margin-bottom: 16px;
  }

  .form-group label {
    font-size: 0.9rem;
    margin-bottom: 5px;
    gap: 4px;
  }

  .form-group label i {
    font-size: 0.8rem;
  }

  .report-textarea {
    padding: 8px;
    min-height: 80px;
    font-size: 0.85rem;
    border-radius: 6px;
    line-height: 1.3;
  }

  .report-textarea::placeholder {
    font-size: 0.8rem;
  }

  .character-counter {
    font-size: 0.7rem;
    margin-top: 4px;
  }

  .report-footer {
    gap: 10px;
  }

  .report-note {
    font-size: 0.75rem;
    padding: 8px;
    gap: 5px;
    line-height: 1.2;
    border-radius: 6px;
  }

  .report-note i {
    font-size: 0.75rem;
    margin-top: 1px;
  }

  .send-report-button {
    padding: 8px 16px;
    font-size: 0.85rem;
    gap: 5px;
    min-width: 120px;
    border-radius: 15px;
  }

  .send-report-button i {
    font-size: 0.75rem;
  }
  
  .modal-content-info {
    width: 95%;
    padding: 20px 15px;
    max-height: 90vh;
    border-radius: 8px;
  }
  
  .modal-content-info h2 {
    font-size: 1.6rem;
  }
  
  .match-container {
    padding: 0.6rem 0.8rem;
    gap: 0.6rem;
    border-radius: 0.6rem;
  }
  
  .match-logo {
    width: 45px;
    height: 45px;
  }

  .match-name {
    font-size: 0.9rem;
  }
}

/* MÓVIL PEQUEÑO (360px) */
@media (max-width: 360px) {
  .modal {
    padding: 5px 0;
  }

  .modal-content {
    width: 99%;
    padding: 12px 8px;
  }

  .result_fin {
    font-size: 1.6rem;
    margin-bottom: 15px;
  }

  .party-name {
    font-size: 0.9rem;
  }

  .creator-header {
    padding: 12px 8px;
    gap: 12px;
  }

  .report-button-header {
    font-size: 0.75rem;
    padding: 5px 10px;
    gap: 5px;
  }

  .info-button {
    width: 30px;
    height: 30px;
    font-size: 0.9rem;
  }

  /* Modal de reporte para móvil muy pequeño */
  .modal-report {
    padding: 8px;
  }

  .modal-content-report {
    width: 98%;
    margin: 2px;
    max-height: 97vh;
    border-radius: 8px;
  }

  .report-header {
    padding: 12px 8px;
    gap: 6px;
    border-radius: 7px 7px 0 0;
  }

  .report-icon {
    width: 32px;
    height: 32px;
    font-size: 1rem;
  }

  .report-header h2 {
    font-size: 1.1rem;
  }

  .close-button-report {
    width: 26px;
    height: 26px;
    font-size: 0.75rem;
    top: 6px;
    right: 6px;
  }

  .report-body {
    padding: 14px 10px;
  }

  .leader-info {
    padding: 10px 8px;
    margin-bottom: 14px;
  }

  .leader-badge {
    font-size: 0.8rem;
    margin-bottom: 5px;
  }

  .team-name {
    font-size: 0.95rem;
  }

  .form-group {
    margin-bottom: 14px;
  }

  .form-group label {
    font-size: 0.85rem;
    margin-bottom: 4px;
  }

  .report-textarea {
    padding: 6px;
    min-height: 70px;
    font-size: 0.8rem;
  }

  .character-counter {
    font-size: 0.65rem;
  }

  .report-note {
    font-size: 0.7rem;
    padding: 6px;
    line-height: 1.1;
  }

  .send-report-button {
    padding: 6px 12px;
    font-size: 0.8rem;
    min-width: 100px;
  }

  .winner-section-horizontal,
  .loser-section-horizontal {
    padding: 15px 8px;
  }

  .winner-logo,
  .loser-logo {
    width: 70px;
    height: 70px;
  }

  .winner-badge,
  .defeat-badge {
    font-size: 0.8rem;
    padding: 6px 12px;
  }

  .modal-content-info {
    width: 98%;
    padding: 16px 12px;
  }

  .modal-content-info h2 {
    font-size: 1.4rem;
  }

  .match-container {
    padding: 0.5rem 0.6rem;
    gap: 0.5rem;
  }

  .match-logo {
    width: 40px;
    height: 40px;
  }

  .match-name {
    font-size: 0.8rem;
  }
}

/* MEJORAS PARA SCROLL SUAVE */
.modal,
.modal-report,
.modal-info {
  -webkit-overflow-scrolling: touch;
}

.modal-content,
.modal-content-report,
.modal-content-info {
  scroll-behavior: smooth;
}

/* MEJORAS PARA ACCESIBILIDAD */
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}

/* MEJORAS PARA MODO OSCURO DEL SISTEMA */
@media (prefers-color-scheme: dark) {
  .modal {
    background: linear-gradient(135deg, #0a0a0a 0%, #1d1d1d 50%, #0a0a0a 100%);
  }
}

/* OPTIMIZACIONES PARA PANTALLAS TÁCTILES */
@media (hover: none) {
  .report-button-header:hover,
  .info-button:hover,
  .close-button-report:hover,
  .send-report-button:hover {
    transform: none;
  }

  .report-button-header:active {
    transform: scale(0.95);
  }

  .send-report-button:active:not(:disabled) {
    transform: scale(0.95);
  }
}
</style>