<template>

  <div class="team-page-container">
    <div class="team-container">
      <button class="back-button" @click="$router.go(-1)">Volver</button>

      <div class="team-header-section" v-if="equipo">
        <div class="team-logo-wrapper">
          <img
            :src="getImagenUrl(equipo.logoTeam)"
            alt="Logo del equipo"
            class="team-logo-image"
            @click="abrirModalLogo"
          />
        </div>
        <div class="team-info-wrapper">
          <h1 class="team-title">{{ equipo.nombreteam }}</h1>
          <div class="team-meta-info-container">
            <div class="team-meta-info">
              <span class="meta-item">ID: {{ equipo.Id_team }}</span>
              <span class="meta-item">
                <i class="fas fa-users"></i> {{ cantidadIntegrantes }} Miembros
              </span>
            </div>
            <div class="level-progress-display">
              <span class="level-label">Nivel {{ equipo.nivel }}</span>
              <div class="progress-bar-container">
                <div class="progress-bar">
                  <div
                    class="progress-fill"
                    :style="{ width: progresoPorcentaje + '%' }"
                  ></div>
                  <span class="progress-points">{{ equipo.puntos }}</span>
                </div>
              </div>
            </div>
          </div>
          <p class="team-description">{{ equipo.Descripcion }}</p>
          <button class="gallery-button" @click="verGaleria(equipo.Id_team)">
            Ver Galería
          </button>
        </div>
      </div>

      <div class="members-list-section" v-if="equipo">
        <h2 class="members-title">Miembros del Equipo</h2>
        <div
          class="members-grid"
          :class="{ 'single-member': cantidadIntegrantes === 1 }"
        >
          <div
            class="member-card leader-card"
            v-if="lider"
            @click="irADetalleMiembro(lider)"
          >
            <img :src="getImagenUrl(lider.logo)" class="member-image" />
            <p class="member-name">{{ lider.nombre }}</p>
            <span class="member-role leader-role">Líder</span>
          </div>

          <div
            v-for="(miembro, index) in miembros"
            :key="index"
            class="member-card"
            @click="irADetalleMiembro(miembro)"
          >
            <img :src="getImagenUrl(miembro.logo)" class="member-image" />
            <p class="member-name">{{ miembro.nombre }}</p>
            <span class="member-role member-role-tag">Miembro</span>
          </div>
        </div>
      </div>
    </div>
  </div>

  <div v-if="mostrarModal" class="modal-backdrop" @click="cerrarModal">
    <div class="modal-content">
      <img
        v-if="mostrarLogoGrande"
        :src="getImagenUrl(equipo.logoTeam)"
        class="large-logo-image"
        alt="Logo en tamaño grande"
      />
    </div>
  </div>
</template>

<script>
import axios from "axios";
import Headerapp from "../layout/Headerapp.vue";
import headermobile from "../layout/headermobile.vue";
export default {
  components: {
    Headerapp,
    headermobile,
  },
  name: "InspeccionarEquipo",
  data() {
    return {
      equipo: null,
      lider: null,
      miembros: [],
      cantidadIntegrantes: 0,
      mostrarModal: false,
      mostrarLogoGrande: false,
    };
  },
  async mounted() {
    this.obtenerEquipo();
  },
  computed: {
    progresoPorcentaje() {
      if (!this.equipo) return 0;

      const puntosActuales = this.equipo.puntos;
      let puntosBase = 0;
      let puntosMeta = 0;

      switch (this.equipo.nivel) {
        case 1:
          puntosBase = 0;
          puntosMeta = 500;
          break;
        case 2:
          puntosBase = 500;
          puntosMeta = 2000;
          break;
        case 3:
          puntosBase = 2000;
          puntosMeta = 5000;
          break;
        case 4:
          return 100;
        default:
          return 0;
      }

      if (puntosMeta === puntosBase) return 0;

      const progreso = ((puntosActuales - puntosBase) / (puntosMeta - puntosBase)) * 100;
      return Math.min(Math.round(progreso), 100);
    },
  },
  methods: {
    async obtenerEquipo() {
      try {
        const idEquipo = this.$route.params.id;
        const response = await axios.get(
          `http://127.0.0.1:8000/equipos/${idEquipo}/info`
        );
        this.equipo = response.data.equipo;
        this.lider = response.data.lider || null;
        this.miembros = response.data.miembros || [];
        this.cantidadIntegrantes =
          response.data.cantidad_integrantes ||
          (this.miembros.length + (this.lider ? 1 : 0));
      } catch (error) {
        console.error("Error obteniendo equipo:", error);
      }
    },
    verGaleria(id) {
      this.$router.push({ name: "GaleriaInsepccion", params: { id } });
    },
    getImagenUrl(path) {
      return path
        ? `http://127.0.0.1:8000/${path}`
        : "https://via.placeholder.com/150";
    },
    abrirModalLogo() {
      this.mostrarLogoGrande = true;
      this.mostrarModal = true;
    },
    cerrarModal() {
      this.mostrarModal = false;
    },
    irADetalleMiembro(miembro) {
      if (!miembro || !miembro.documento) {
        console.warn("El miembro no tiene documento:", miembro);
        return;
      }
      this.$router.push({
        name: "perfiles",
        params: {
          documento: miembro.documento,
        },
      });
    },
  },
};
</script>

<style scoped>
/* Estilos base (Mobile-First) */
header {
  margin-bottom: 10%;
}
.team-page-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  padding: 1rem;
}

.team-container {
  padding: 1.5rem;
  background: linear-gradient(145deg, #1f1f1f, #2a2a2a);
  color: #e0e0e0;
  width: 100%;
  border: 1px solid #333;
  border-radius: 16px;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.5);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  position: relative;
  overflow: hidden;
  margin: 1rem auto;
}

.back-button {
  position: absolute;
  top: 1rem;
  left: 1rem;
  background-color: transparent;
  color: #ffc107;
  border: 2px solid #ffc107;
  padding: 0.5rem 1rem;
  border-radius: 50px;
  font-weight: bold;
  cursor: pointer;
  font-size: 0.8rem;
  transition: all 0.3s ease;
  z-index: 10;
  box-shadow: 0 0 10px rgba(255, 193, 7, 0.3);
  text-transform: uppercase;
}

.team-header-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding-bottom: 1.5rem;
  border-bottom: 1px solid #333;
  margin-bottom: 1.5rem;
}

.team-logo-wrapper {
  position: relative;
  margin-bottom: 1rem;
  width: 120px;
  height: 120px;
}

.team-logo-image {
  width: 100%;
  height: 100%;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #ffc107;
  cursor: pointer;
  box-shadow: 0 0 15px rgba(255, 193, 7, 0.8);
  transition: transform 0.4s ease-in-out;
  animation: pulse-border 2s infinite;
}

.team-title {
  font-size: 2rem;
  margin: 0 0 0.5rem;
  font-weight: 700;
  color: #ffc107;
  letter-spacing: 1px;
  text-transform: uppercase;
  text-shadow: 2px 2px 8px rgba(0, 0, 0, 0.5);
}

/* Contenedor para la información de metadatos y nivel/puntos */
.team-meta-info-container {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 1rem;
    margin-bottom: 1rem;
}

.team-meta-info {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.9rem;
  color: #aaa;
}

.team-description {
  font-size: 1rem;
  line-height: 1.6;
  color: #ccc;
  text-align: center;
  margin-bottom: 1rem;
  padding: 0 0.5rem;
}

.gallery-button {
  background: linear-gradient(145deg, #1a1a1a, #2e2e2e);
  color: #ffc107;
  font-weight: bold;
  padding: 0.7rem 1.8rem;
  border: 2px solid #ffc107;
  border-radius: 50px;
  cursor: pointer;
  box-shadow: 0 0 10px rgba(255, 193, 7, 0.4);
  transition: all 0.3s ease;
  text-transform: uppercase;
  letter-spacing: 1px;
  position: relative;
  z-index: 20;
}

.members-list-section {
  text-align: center;
}

.members-title {
  font-size: 1.8rem;
  font-weight: 600;
  margin-bottom: 1.5rem;
  color: #ffc107;
  text-shadow: 1px 1px 5px rgba(0, 0, 0, 0.3);
  position: relative;
  display: inline-block;
}

.members-title::after {
  content: "";
  position: absolute;
  bottom: -5px;
  left: 50%;
  transform: translateX(-50%);
  width: 40px;
  height: 2px;
  background-color: #ffc107;
  border-radius: 5px;
}

.members-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(130px, 1fr));
  gap: 1rem;
  justify-content: center;
}

.members-grid.single-member {
  grid-template-columns: 1fr;
  max-width: 300px;
  margin: 0 auto;
}

.member-card {
  background: linear-gradient(160deg, #2b2b2b, #3b3b3b);
  padding: 1rem;
  border-radius: 16px;
  text-align: center;
  cursor: pointer;
  transition: all 0.4s ease;
  color: #e0e0e0;
  border: 1px solid #444;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.6);
  position: relative;
  overflow: hidden;
}

.leader-card {
  box-shadow: 0 0 15px rgba(255, 193, 7, 0.8);
}

.member-image {
  width: 70px;
  height: 70px;
  border-radius: 50%;
  object-fit: cover;
  margin-bottom: 0.5rem;
  border: 2px solid #ffc107;
  box-shadow: 0 0 10px rgba(255, 193, 7, 0.5);
  transition: transform 0.3s ease;
}

.member-name {
  font-weight: bold;
  margin: 0;
  color: white;
  font-size: 1rem;
  letter-spacing: 0.5px;
  text-transform: uppercase;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  max-width: 100%;
  transition: color 0.3s ease;
}

.member-role {
  font-size: 0.8rem;
  padding: 0.2rem 0.6rem;
  border-radius: 50px;
  margin-top: 0.5rem;
  font-weight: bold;
  display: inline-block;
  text-transform: uppercase;
  transition: transform 0.3s ease;
}

.leader-role {
  background: linear-gradient(145deg, #ffc107, #ffdb58);
  color: #121212;
}

.member-role-tag {
  background: linear-gradient(145deg, #444, #555);
  color: #e0e0e0;
}

.modal-backdrop {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.9);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 9999;
  cursor: pointer;
}

.modal-content {
  padding: 1rem;
  text-align: center;
  max-width: 90%;
  cursor: default;
}

.large-logo-image {
  max-width: 90%;
  max-height: 90vh;
  border-radius: 50%;
  border: 3px solid #ffc107;
  box-shadow: 0 0 15px #ffc107, 0 0 30px rgba(255, 193, 7, 0.6);
  animation: modal-pop 0.5s ease-out;
  object-fit: contain;
  aspect-ratio: 1 / 1;
}

/* --- Estilos para el nuevo diseño compacto --- */
.level-progress-display {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  width: 100%;
}

.level-label {
  font-size: 1.2rem; /* Tamaño más pequeño para que sea compacto */
  font-weight: bold;
  color: #ffc107;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.progress-bar-container {
  width: 100%;
}

.progress-bar {
  background-color: #444;
  border-radius: 50px;
  height: 20px; /* Altura más pequeña */
  overflow: hidden;
  box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.2);
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #ffc107, #ffdb58);
  transition: width 0.8s ease-in-out;
  border-radius: 50px;
  position: absolute;
  left: 0;
  top: 0;
  z-index: 1;
}

.progress-points {
  font-weight: bold;
  font-size: 0.9rem; /* Tamaño de fuente más pequeño */
  color: #fff;
  text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.7);
  z-index: 2;
  position: relative;
}

/* Animaciones */
@keyframes pulse-border {
  0%,
  100% {
    border-color: #ffc107;
  }
  50% {
    border-color: #ffdb58;
  }
}

@keyframes modal-pop {
  from {
    transform: scale(0.8);
    opacity: 0;
  }
  to {
    transform: scale(1);
    opacity: 1;
  }
}

/* Media Query para pantallas de PC (Desktop First) */
@media (min-width: 768px) {
  header {
    margin-bottom: 0;
  }
  .team-container {
    padding: 2.5rem 3rem;
    max-width: 1400px;
    min-width: 900px;
    border-radius: 24px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
  }

  .team-header-section {
    flex-direction: row;
    gap: 3rem;
    text-align: left;
    align-items: flex-start;
  }

  .team-title {
    text-align: left;
    font-size: 3rem;
  }

  .team-meta-info-container {
      flex-direction: row;
      justify-content: flex-start;
      align-items: center;
      gap: 2rem;
  }

  .team-meta-info {
    flex-direction: row;
    justify-content: flex-start;
    gap: 1.5rem;
    font-size: 1.1rem;
  }

  .team-description {
    text-align: left;
    font-size: 1.1rem;
    -webkit-line-clamp: 4;
    max-height: 7.2em;
    padding: 0;
  }

  .team-logo-wrapper {
    width: 180px;
    height: 180px;
    margin-bottom: 1.5rem;
  }

  .team-logo-image {
    border: 5px solid #ffc107;
  }

  .level-progress-display {
    flex-direction: row;
    align-items: center;
    gap: 1rem;
    width: auto;
  }
  
  .level-label {
      font-size: 1.1rem; /* Tamaño ajustado para PC */
      white-space: nowrap;
  }
  
  .progress-bar-container {
      width: 150px; /* Ancho fijo para la barra en PC */
  }

  .members-grid {
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 1.5rem;
  }

  .members-grid.single-member {
    grid-template-columns: 1fr;
    max-width: 400px;
    margin: 0 auto;
  }

  .member-card {
    padding: 1.5rem;
    border-radius: 20px;
  }

  .member-image {
    width: 80px;
    height: 80px;
    border: 3px solid #ffc107;
  }

  .member-name {
    font-size: 1.1rem;
    max-width: 150px;
  }

  .member-role {
    font-size: 0.85rem;
    padding: 0.3rem 0.8rem;
  }

  .back-button {
    top: 1.5rem;
    left: 1.5rem;
    padding: 0.6rem 1.2rem;
    font-size: 0.9rem;
  }

  .large-logo-image {
    max-width: 600px;
    max-height: 80vh;
    border: 5px solid #ffc107;
  }
}

/* Efectos de Hover (solo en PC) */
@media (hover: hover) and (pointer: fine) {
  .team-container:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 40px rgba(0, 0, 0, 0.7);
  }

  .back-button:hover {
    background-color: #ffc107;
    color: #121212;
    box-shadow: 0 0 15px #ffc107;
    transform: scale(1.05);
  }

  .team-logo-image:hover {
    transform: scale(1.1);
    box-shadow: 0 0 30px #ffc107, 0 0 60px rgba(255, 193, 7, 0.8);
  }

  .team-title:hover {
    transform: scale(1.02);
    color: #ffd700;
  }

  .gallery-button:hover {
    background: #ffc107;
    color: #121212;
    box-shadow: 0 0 25px rgba(255, 193, 7, 0.8);
    transform: scale(1.05);
  }

  .member-card:hover {
    transform: translateY(-8px);
    border-color: #ffc107;
    box-shadow: 0 10px 25px rgba(255, 193, 7, 0.4);
  }

  .member-card:hover .member-name {
    text-shadow: 0 0 15px #ffc107;
  }

  .member-image:hover {
    transform: scale(1.1);
  }

  .member-role:hover {
    transform: scale(1.1);
  }

  .member-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: radial-gradient(
      circle,
      rgba(255, 193, 7, 0.1),
      transparent 70%
    );
    transition: all 0.5s ease;
    opacity: 0;
  }

  .member-card:hover::before {
    opacity: 1;
  }
}
</style>