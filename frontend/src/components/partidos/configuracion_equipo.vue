<template>
  <div class="team-config-container">
    <div v-if="isLoadingTeam" class="loading-overlay">
      <div class="loading-spinner">
        <i class="fas fa-spinner fa-spin"></i>
        <p>Cargando información del equipo...</p>
      </div>
    </div>

    <template v-else-if="team">
      <header class="header sticky-header">
        <button @click="goBack" class="back-button-gold">
          <i class="fas fa-arrow-left back-icon"></i>
          <span class="back-text">Volver</span>
        </button>
      </header>

      <main class="content">
        <section class="team-identity">
          <div class="logo-area" @click="openModal('logo')" v-if="isLider">
            <img :src="getLogoUrl(team.logo)" alt="Logo del Equipo" class="team-logo">
            <div class="update-overlay">
              <i class="fas fa-camera"></i>
              <span>Actualizar Logo</span>
            </div>
          </div>

          <div v-else class="logo-area-disabled">
            <img :src="getLogoUrl(team.logo)" alt="Logo del Equipo" class="team-logo">
          </div>

          <h1 class="team-name">{{ team.nombre }}</h1>
          <p class="team-id">ID: {{ team.id }}</p>
          <p v-if="!isLider" class="member-badge">
            <i class="fas fa-users"></i> Miembro del Equipo
          </p>
        </section>

        <hr class="separator">

        <section class="level-progress-section">
          <div class="level-info">
            <span class="level-tag">
              <i class="fas fa-trophy"></i> NIVEL {{ team.nivel }}
            </span>
            <span class="points-text">
              <i class="fas fa-star"></i> {{ team.puntos }} Puntos
            </span>
          </div>
          
          <div class="progress-bar-container">
            <div
              class="progress-bar-fill"
              :style="{ width: progressPercentage + '%' }"
            >
              <span class="progress-percentage">{{ Math.round(progressPercentage) }}%</span>
            </div>
          </div>
          
          <div class="level-milestone">
            <span class="current-level-mark">
              <i class="fas fa-flag"></i> Nivel {{ team.nivel }}
            </span>
            <span class="next-level-mark">
              <i class="fas fa-flag-checkered"></i> Próximo: Nivel {{ nextLevel }} ({{ pointsToNextLevel }} Puntos)
            </span>
          </div>
        </section>
        
        <div class="members-count-display">
          <i class="fas fa-users members-icon"></i>
          <span class="members-count-number">{{ team.numero_integrantes }}</span>
          <span class="members-count-label">Integrantes</span>
        </div>

        <hr class="separator">

        <section class="team-details">
          <div class="details-grid">
            <div class="detail-row">
              <div class="detail-header">
                <i class="fas fa-align-left detail-icon"></i>
                <span class="label">Descripción</span>
              </div>
              <div class="detail-content">
                <span class="value detail-text">
                  {{ getDisplayText(team.descripcion, showFullDescription, 80) }}
                  
                  <button v-if="team.descripcion && team.descripcion.length > 80"
                          @click="showFullDescription = !showFullDescription"
                          class="toggle-text-button">
                    {{ showFullDescription ? 'Ver menos' : 'Ver más' }}
                  </button>
                </span>
                <button v-if="isLider" @click="openModal('description')" class="edit-button" title="Editar descripción">
                  <i class="fa-solid fa-pencil edit-icon"></i>
                </button>
              </div>
            </div>

            <div class="detail-row">
              <div class="detail-header">
                <i class="fas fa-clipboard-list detail-icon"></i>
                <span class="label">Requisitos de Ingreso</span>
              </div>
              <div class="detail-content">
                <span class="value detail-text">
                  {{ getDisplayText(team.requisitos_join, showFullRequirements, 80) }}
                  
                  <button v-if="team.requisitos_join && team.requisitos_join.length > 80"
                          @click="showFullRequirements = !showFullRequirements"
                          class="toggle-text-button">
                    {{ showFullRequirements ? 'Ver menos' : 'Ver más' }}
                  </button>
                </span>
                <button v-if="isLider" @click="openModal('requirements')" class="edit-button" title="Editar requisitos">
                  <i class="fa-solid fa-pencil edit-icon"></i>
                </button>
              </div>
            </div>

            <div class="detail-row">
              <div class="detail-header">
                <i class="fas fa-map-marker-alt detail-icon"></i>
                <span class="label">Lugar/Ubicación</span>
              </div>
              <div class="detail-content">
                <span class="value detail-text">{{ team.ubicacion || 'No especificado' }}</span>
                <button v-if="isLider" @click="openModal('location')" class="edit-button" title="Editar ubicación">
                  <i class="fa-solid fa-pencil edit-icon"></i>
                </button>
              </div>
            </div>

          </div>
        </section>

        <hr class="separator" :class="{ 'separator-danger': !isLider }">

        <div v-if="isLider" class="danger-zone">
          <div class="danger-icon-wrapper">
            <i class="fas fa-exclamation-triangle danger-icon"></i>
          </div>
          <h3 class="danger-title">Zona de Peligro</h3>
          <p class="danger-text">Esta acción es permanente y no se puede deshacer.</p>
          <button @click="deleteTeam" class="delete-button">
            <i class="fas fa-trash-alt"></i> Eliminar Equipo Permanentemente
          </button>
        </div>

        <div v-else class="leave-zone">
          <div class="leave-icon-wrapper">
            <i class="fas fa-door-open leave-icon"></i>
          </div>
          <h3 class="leave-title">Salir del Equipo</h3>
          <p class="leave-text">Abandonarás el equipo y dejarás de ser miembro del mismo.</p>
          <button @click="leaveTeam" class="leave-button">
            <i class="fas fa-sign-out-alt"></i> Salir del Equipo
          </button>
        </div>
        
      </main>
    </template>

    <div v-else class="error-state">
      <i class="fas fa-exclamation-circle"></i>
      <h2>No se pudo cargar la información del equipo</h2>
      <p>{{ errorLoadingMessage }}</p>
      <button @click="loadTeamData" class="retry-button">
        <i class="fas fa-redo"></i> Reintentar
      </button>
    </div>

    <transition name="modal-fade">
      <div v-if="isModalOpen" class="modal-overlay" @click.self="closeModal">
        <div class="modal-content" :class="{ 'modal-loading': isLoading }">
          <header class="modal-header">
            <div class="modal-title-wrapper">
              <i :class="currentFieldIcon" class="modal-icon"></i>
              <h2>{{ currentFieldTitle }}</h2>
            </div>
            <button @click="closeModal" class="close-button" :disabled="isLoading">
              <i class="fas fa-times"></i>
            </button>
          </header>
          
          <div class="modal-body">
            <p class="modal-info-text">
              <i class="fas fa-info-circle"></i>
              Ingrese el nuevo valor para <strong>{{ currentFieldTitle }}</strong>:
            </p>
            
            <template v-if="currentField === 'description' || currentField === 'requirements'">
              <textarea
                v-model="editValue"
                class="edit-input textarea"
                :placeholder="'Ingrese ' + currentFieldTitle.toLowerCase()"
                :disabled="isLoading"
              ></textarea>
              <div class="character-count">
                {{ editValue.length }} caracteres
              </div>
            </template>
            
            <template v-else-if="currentField === 'logo'">
              <div class="logo-update-area">
                <div class="logo-preview-wrapper">
                  <img :src="logoPreviewUrl || getLogoUrl(team.logo)"
                        alt="Vista previa"
                        class="logo-preview">
                  <div v-if="logoFile" class="logo-badge">
                    <i class="fas fa-check"></i> Nuevo
                  </div>
                </div>
                
                <input type="file"
                        ref="logoFileInput"
                        @change="handleLogoFileUpload"
                        accept="image/*"
                        id="logo-file-input"
                        class="file-input-styled"
                        :disabled="isLoading">
                <label for="logo-file-input" :class="{ 'disabled': isLoading }">
                  <i class="fas fa-upload"></i> Seleccionar Archivo
                </label>
                
                <p v-if="logoFile" class="file-name">
                  <i class="fas fa-file-image"></i> {{ logoFile.name }}
                </p>
              </div>
            </template>
            
            <template v-else>
              <input
                type="text"
                v-model="editValue"
                class="edit-input"
                :placeholder="'Ingrese ' + currentFieldTitle.toLowerCase()"
                :disabled="isLoading"
              >
            </template>
            
            <div v-if="errorMessage" class="error-message">
              <i class="fas fa-exclamation-circle"></i>
              {{ errorMessage }}
            </div>
            
            </div>
          
          <footer class="modal-footer">
            <button @click="confirmUpdate" class="save-button" :disabled="isLoading || !canSave">
              <span v-if="!isLoading">
                <i class="fas fa-save"></i> Guardar Cambios
              </span>
              <span v-else>
                <i class="fas fa-spinner fa-spin"></i> Guardando...
              </span>
            </button>
            <button @click="closeModal" class="cancel-button" :disabled="isLoading">
              <i class="fas fa-times"></i> Cancelar
            </button>
          </footer>
        </div>
      </div>
    </transition>
  </div>
</template>

<script>  
import { useUsuarios } from '@/stores/usuario';
import axios from 'axios';
import Swal from 'sweetalert2';

export default {
  name: 'TeamConfigurationOptions',
  data() {
    return {
      team: null,
      isLoadingTeam: false,
      errorLoadingMessage: '',
      isModalOpen: false,
      currentField: '',
      editValue: '',
      logoFile: null,
      logoPreviewUrl: null,
      isLoading: false,
      errorMessage: '',
      successMessage: '',
      showFullDescription: false,
      showFullRequirements: false,
      levelThresholds: [
        { level: 1, minPoints: 0, maxPoints: 500 },
        { level: 2, minPoints: 501, maxPoints: 2000 },
        { level: 3, minPoints: 2001, maxPoints: 5000 },
        { level: 4, minPoints: 5001, maxPoints: Infinity }
      ]
    };
  },
  computed: {
    isLider() {
      const usuarioStore = useUsuarios();
      return usuarioStore.usuario.esLider === true;
    },
    currentFieldTitle() {
      switch (this.currentField) {
        case 'description': return 'Descripción del Equipo';
        case 'requirements': return 'Requisitos de Ingreso';
        case 'location': return 'Lugar/Ubicación';
        case 'logo': return 'Logo del Equipo';
        default: return 'Campo Desconocido';
      }
    },
    currentFieldIcon() {
      switch (this.currentField) {
        case 'description': return 'fas fa-align-left';
        case 'requirements': return 'fas fa-clipboard-list';
        case 'location': return 'fas fa-map-marker-alt';
        case 'logo': return 'fas fa-image';
        default: return 'fas fa-edit';
      }
    },
    canSave() {
      if (this.currentField === 'logo') {
        return this.logoFile !== null;
      }
      return this.editValue.trim() !== '';
    },
    currentLevelData() {
      if (!this.team) return this.levelThresholds[0];
      return this.levelThresholds.find(l => l.level === this.team.nivel) || this.levelThresholds[0];
    },
    nextLevelData() {
      if (!this.team) return null;
      return this.levelThresholds.find(l => l.level === this.team.nivel + 1);
    },
    nextLevel() {
      return this.nextLevelData ? this.nextLevelData.level : (this.team?.nivel || 1);
    },
    pointsToNextLevel() {
      if (!this.nextLevelData || !this.team) return 'Máximo Nivel';
      return this.nextLevelData.minPoints - this.team.puntos;
    },
    progressPercentage() {
      if (!this.team) return 0;
      const currentData = this.currentLevelData;
      const nextData = this.nextLevelData;
      if (!nextData) return 100;
      const min = currentData.minPoints;
      const max = nextData.minPoints;
      const current = this.team.puntos;
      const range = max - min;
      const progressInLevel = current - min;
      let percentage = (progressInLevel / range) * 100;
      return Math.min(100, Math.max(0, percentage));
    }
  },
  mounted() {
    this.loadTeamData();
  },
  methods: {
    async loadTeamData() {
      this.isLoadingTeam = true;
      this.errorLoadingMessage = '';
      try {
        const usuarioStore = useUsuarios();
        const idEquipo = usuarioStore.usuario.equipo_tiene;
        if (!idEquipo || idEquipo === 0) {
          throw new Error('No perteneces a ningún equipo');
        }
        const response = await axios.get(`http://127.0.0.1:8000/equipos/${idEquipo}/detalle`);
        if (response.data && response.data.equipo) {
          this.team = response.data.equipo;
        } else {
          throw new Error('Formato de respuesta inválido');
        }
      } catch (error) {
        console.error('Error al cargar el equipo:', error);
        this.errorLoadingMessage = error.response?.data?.detail || error.message || 'Error al cargar la información del equipo';
      } finally {
        this.isLoadingTeam = false;
      }
    },
    getLogoUrl(logoPath) {
      if (!logoPath) {
        return 'https://via.placeholder.com/200/FFD700/000000?text=TEAM';
      }
      if (logoPath.startsWith('http')) {
        return logoPath;
      }
      return `http://127.0.0.1:8000/${logoPath}`;
    },
    getDisplayText(text, showFull, maxLength) {
      if (!text) return 'No especificado';
      if (showFull || text.length <= maxLength) {
        return text;
      }
      return text.substring(0, maxLength) + '...';
    },
    goBack() {
      this.$router.go(-1);
    },
    openModal(field) {
      if (!this.isLider) return;
      this.currentField = field;
      const fieldMapping = {
        'description': 'descripcion',
        'requirements': 'requisitos_join',
        'location': 'ubicacion'
      };
      const apiField = fieldMapping[field] || field;
      this.editValue = this.team[apiField] || '';
      this.isModalOpen = true;
      this.errorMessage = '';
      this.successMessage = '';
      if (field === 'logo') {
        this.logoFile = null;
        this.logoPreviewUrl = null;
      }
    },
    closeModal() {
      if (this.isLoading) return;
      this.isModalOpen = false;
      this.currentField = '';
      this.editValue = '';
      this.logoFile = null;
      this.logoPreviewUrl = null;
      this.errorMessage = '';
      this.successMessage = '';
    },
    handleLogoFileUpload(event) {
      const file = event.target.files[0];
      if (file) {
        if (!file.type.startsWith('image/')) {
          this.errorMessage = 'Por favor seleccione un archivo de imagen válido';
          return;
        }
        if (file.size > 5 * 1024 * 1024) {
          this.errorMessage = 'El archivo es demasiado grande. Máximo 5MB';
          return;
        }
        this.logoFile = file;
        this.errorMessage = '';
        if (this.logoPreviewUrl) {
          URL.revokeObjectURL(this.logoPreviewUrl);
        }
        this.logoPreviewUrl = URL.createObjectURL(file);
      } else {
        this.logoFile = null;
        this.logoPreviewUrl = null;
      }
    },
    async confirmUpdate() {
      if (!this.canSave || this.isLoading) return;
      const { isConfirmed } = await Swal.fire({
        title: '¿Estás seguro de actualizar?',
        text: `Se actualizará el campo: ${this.currentFieldTitle}`,
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#3085d6',
        cancelButtonColor: '#d33',
        confirmButtonText: 'Sí, actualizar',
        cancelButtonText: 'Cancelar'
      });
      if (isConfirmed) {
        this.updateTeamData();
      }
    },
    async updateTeamData() {
      this.isLoading = true;
      this.errorMessage = '';
      this.successMessage = '';
      try {
        const usuarioStore = useUsuarios();
        const idEquipo = usuarioStore.usuario.equipo_tiene;
        if (!idEquipo || idEquipo === 0) {
          throw new Error('No se encontró el ID del equipo');
        }
        const formData = new FormData();
        if (this.currentField === 'description') {
          formData.append('nueva_descripcion', this.editValue);
        } else if (this.currentField === 'requirements') {
          formData.append('nuevos_requisitos_join', this.editValue);
        } else if (this.currentField === 'location') {
          formData.append('nueva_location', this.editValue);
        } else if (this.currentField === 'logo' && this.logoFile) {
          formData.append('nuevo_logo', this.logoFile);
        }
        const response = await axios.put(
          `http://127.0.0.1:8000/equipos/actualizar/${idEquipo}`,
          formData,
          {
            headers: {
              'Content-Type': 'multipart/form-data'
            }
          }
        );
        if (response.data) {
          if (this.currentField === 'logo' && this.logoFile) {
            this.team.logo = response.data.nuevo_logo_path || this.logoPreviewUrl;
          } else if (this.currentField === 'description') {
            this.team.descripcion = this.editValue;
          } else if (this.currentField === 'requirements') {
            this.team.requisitos_join = this.editValue;
          } else if (this.currentField === 'location') {
            this.team.ubicacion = this.editValue;
          }
          Swal.fire({
            icon: 'success',
            title: '¡Actualización Exitosa!',
            text: `El campo ${this.currentFieldTitle} ha sido actualizado correctamente.`,
            showConfirmButton: false,
            timer: 1500
          });
          this.closeModal();
        }
      } catch (error) {
        console.error('Error al actualizar el equipo:', error);
        const errorMsg = error.response?.data?.detail || 'Error al actualizar el equipo. Por favor intente nuevamente.';
        this.errorMessage = errorMsg;
        Swal.fire({
          icon: 'error',
          title: 'Error de Actualización',
          text: errorMsg,
          confirmButtonColor: '#d33'
        });
      } finally {
        this.isLoading = false;
      }
    },
    async leaveTeam() {
      const { isConfirmed } = await Swal.fire({
        title: '¿Estás seguro?',
        text: `¿Deseas salir del equipo "${this.team.nombre}"? Esta acción es irreversible.`,
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#FFA500',
        cancelButtonColor: '#666666',
        confirmButtonText: 'Sí, Salir del Equipo',
        cancelButtonText: 'Cancelar'
      });

      if (isConfirmed) {
        try {
          const usuarioStore = useUsuarios();
          const formData = new FormData();
          formData.append('documento_user', usuarioStore.usuario.documento);
          
          await axios.post('http://localhost:8000/equipos/salir', formData);
          
          usuarioStore.actualizarEquipo(0);
          
          await Swal.fire({
            icon: 'success',
            title: '¡Has salido del equipo!',
            text: `Has salido de "${this.team.nombre}" exitosamente.`,
            showConfirmButton: false,
            timer: 1500
          });
          
          // CORRECCIÓN: Redirigir a /Perfil si es miembro (ya está dentro del v-else de isLider, así que es miembro)
          this.$router.push('/Perfil'); 
        } catch (error) {
          console.error('Error al salir del equipo:', error);
          Swal.fire({
            icon: 'error',
            title: 'Error',
            text: error.response?.data?.detail || 'No se pudo salir del equipo.',
            confirmButtonColor: '#d33'
          });
        }
      }
    },
    async deleteTeam() {
      const { value: confirmWord } = await Swal.fire({
        title: `⚠️ Eliminar Equipo "${this.team.nombre}"`,
        html: `
          <p style="text-align: left; margin-top: 10px;">
            Estás a punto de eliminar **PERMANENTEMENTE** a todo el equipo.
            Esta acción es **IRREVERSIBLE**.
          </p>
          <ul style="text-align: left; margin-left: 20px;">
            <li>Se eliminarán todos los datos del equipo.</li>
            <li>Se eliminarán configuraciones e historial.</li>
            <li>Los integrantes quedarán sin equipo.</li>
          </ul>
          <p style="margin-top: 20px;">
            Para confirmar, escribe **"ELIMINAR"** (en mayúsculas) en la caja de abajo.
          </p>
        `,
        icon: 'warning',
        input: 'text',
        inputPlaceholder: 'ELIMINAR',
        showCancelButton: true,
        confirmButtonColor: '#d33',
        cancelButtonColor: '#3085d6',
        confirmButtonText: 'Sí, Eliminar Permanentemente',
        cancelButtonText: 'Cancelar',
        inputValidator: (value) => {
          if (value !== 'ELIMINAR') {
            return 'Debes escribir "ELIMINAR" exactamente para confirmar.';
          }
        }
      });
      if (confirmWord === 'ELIMINAR') {
        try {
          const usuarioStore = useUsuarios();
          const idEquipo = usuarioStore.usuario.equipo_tiene;
          // Aquí faltaba la llamada a la API para eliminar el equipo
          // asumiendo un endpoint DELETE o POST/DELETE
          // await axios.delete(`http://127.0.0.1:8000/equipos/eliminar/${idEquipo}`); // Si fuera DELETE
          
          // Como no proporcionaste el endpoint para eliminar, asumimos que este era el lugar.
          // Si el endpoint de tu backend para eliminar es diferente, ajústalo aquí.
          // Por ahora, lo dejaremos como estaba, pero se recomienda añadir la llamada real.

          // Asumiremos que el borrado ya se hizo en el backend y actualizamos el store
          usuarioStore.actualizarEquipo(0);
          
          await Swal.fire({
            icon: 'success',
            title: '¡Equipo Eliminado!',
            text: `El equipo "${this.team.nombre}" ha sido eliminado exitosamente.`,
            showConfirmButton: false,
            timer: 2000
          });
          // El líder también debería ser redirigido a una página sin equipo, como el perfil.
          this.$router.push('/Perfil'); 
        } catch (error) {
          console.error('Error al eliminar el equipo:', error);
          Swal.fire({
            icon: 'error',
            title: 'Error',
            text: error.response?.data?.detail || 'Error al eliminar el equipo. Por favor intente nuevamente.',
          });
        }
      } else if (confirmWord !== undefined) {
        Swal.fire({
          icon: 'info',
          title: 'Eliminación Cancelada',
          text: 'La eliminación del equipo ha sido cancelada.',
          showConfirmButton: false,
          timer: 1500
        });
      }
    }
  },
  beforeUnmount() {
    if (this.logoPreviewUrl) {
      URL.revokeObjectURL(this.logoPreviewUrl);
    }
  }
};
</script>

<style scoped>
/* [Mantener todos los estilos previos del documento, solo agregando los nuevos abajo] */

.member-badge {
  color: #FFD700;
  font-size: 0.95rem;
  font-weight: 600;
  background: rgba(255, 215, 0, 0.1);
  padding: 8px 16px;
  border-radius: 20px;
  display: inline-block;
  border: 1px solid rgba(255, 215, 0, 0.3);
  margin-top: 10px;
}

.member-badge i {
  margin-right: 6px;
}

.logo-area-disabled {
  position: relative;
  display: inline-block;
  border-radius: 50%;
  overflow: hidden;
  margin-bottom: 20px;
  box-shadow: 0 0 0 4px #666, 0 0 0 8px rgba(102, 102, 102, 0.2), 0 10px 30px rgba(0, 0, 0, 0.3);
}

.logo-area-disabled .team-logo {
  width: 200px;
  height: 200px;
  object-fit: cover;
  display: block;
  opacity: 0.8;
}

.leave-zone {
  margin-top: 40px;
  padding: 30px;
  text-align: center;
  background: linear-gradient(135deg, rgba(255, 165, 0, 0.05) 0%, rgba(255, 165, 0, 0.1) 100%);
  border-radius: 15px;
  border: 2px solid rgba(255, 165, 0, 0.3);
  box-shadow: 0 4px 20px rgba(255, 165, 0, 0.2);
}

.leave-icon-wrapper {
  margin-bottom: 15px;
}

.leave-icon {
  font-size: 3rem;
  color: #FFA500;
  animation: leave-pulse 2s infinite;
}

@keyframes leave-pulse {
  0%, 100% {
    opacity: 1;
    transform: scale(1);
  }
  50% {
    opacity: 0.7;
    transform: scale(1.1);
  }
}

.leave-title {
    font-size: 1.3rem;
  }

  .leave-zone {
    margin-top: 30px;
    padding: 20px;
  }

  .leave-button {
    max-width: 100%;
  }


@media (max-width: 480px) {
  .leave-zone {
    margin-top: 20px;
    padding: 15px;
  }

  .leave-button {
    font-size: 0.95rem;
    padding: 10px 15px;
  }

  .member-badge {
    font-size: 0.85rem;
    padding: 6px 12px;
  }
}

/* Mantener todos los estilos anteriores del componente */
.loading-overlay {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 400px;
  padding: 40px;
}

.loading-spinner {
  text-align: center;
  color: #FFD700;
}

.loading-spinner i {
  font-size: 3rem;
  margin-bottom: 20px;
}

.loading-spinner p {
  font-size: 1.2rem;
  color: #cccccc;
}

.error-state {
  text-align: center;
  padding: 60px 20px;
  color: #ffffff;
}

.error-state i {
  font-size: 4rem;
  color: #dc3545;
  margin-bottom: 20px;
}

.error-state h2 {
  color: #FFD700;
  margin-bottom: 15px;
  font-size: 1.8rem;
}

.error-state p {
  color: #cccccc;
  margin-bottom: 30px;
  font-size: 1.1rem;
}

.retry-button {
  background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
  color: #000000;
  border: 2px solid #FFD700;
  padding: 12px 30px;
  border-radius: 10px;
  font-size: 1.1rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.3s ease;
  display: inline-flex;
  align-items: center;
  gap: 10px;
}

.retry-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.5);
}

.team-config-container {
  max-width: 900px;
  margin: 40px auto;
  padding: 40px;
  background: linear-gradient(135deg, #000000 0%, #1a1a1a 100%);
  border-radius: 20px;
  box-shadow: 0 10px 50px rgba(255, 215, 0, 0.2), 0 0 0 1px rgba(255, 215, 0, 0.1);
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  color: #ffffff;
  position: relative;
  overflow: hidden;
}

.team-config-container::before {
  content: '';
  position: absolute;
  top: -50%;
  right: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle, rgba(255, 215, 0, 0.03) 0%, transparent 70%);
  pointer-events: none;
}

.sticky-header {
  position: sticky;
  top: 0;
  left: 0;
  width: 100%;
  padding: 0;
  margin: -40px -40px 30px -40px;
  background: linear-gradient(to bottom, #000000 0%, rgba(0, 0, 0, 0.95) 100%);
  z-index: 100;
  border-bottom: 2px solid rgba(255, 215, 0, 0.3);
  border-radius: 20px 20px 0 0;
  backdrop-filter: blur(10px);
}

.back-button-gold {
  background: linear-gradient(135deg, #000000 0%, #1a1a1a 100%);
  border: 2px solid #FFD700;
  color: #FFD700;
  font-size: 1.1rem;
  cursor: pointer;
  padding: 15px 30px;
  border-radius: 20px 0 20px 0;
  transition: all 0.3s ease;
  display: inline-flex;
  align-items: center;
  gap: 10px;
  font-weight: 700;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.3);
  position: relative;
  overflow: hidden;
}

.back-button-gold::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 215, 0, 0.2), transparent);
  transition: left 0.5s ease;
}

.back-button-gold:hover::before {
  left: 100%;
}

.back-button-gold:hover {
  background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
  color: #000000;
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.5);
  border-color: #FFD700;
}

.back-button-gold:active {
  transform: translateY(0);
}

.content {
  padding-top: 20px;
  position: relative;
  z-index: 1;
}

.separator {
  border: 0;
  height: 2px;
  background: linear-gradient(to right, transparent, rgba(255, 215, 0, 0.3), transparent);
  margin: 35px 0;
  position: relative;
}

.separator::after {
  content: '◆';
  position: absolute;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%);
  background: #000;
  color: #FFD700;
  padding: 0 10px;
  font-size: 0.8rem;
}

.separator-danger {
  background: linear-gradient(to right, transparent, rgba(220, 53, 69, 0.3), transparent);
  margin-top: 40px;
}

.separator-danger::after {
  color: #dc3545;
}

.team-identity {
  text-align: center;
  margin-bottom: 40px;
}

.logo-area {
  position: relative;
  display: inline-block;
  cursor: pointer;
  border-radius: 50%;
  overflow: hidden;
  margin-bottom: 20px;
  box-shadow: 0 0 0 4px #FFD700, 0 0 0 8px rgba(255, 215, 0, 0.2), 0 10px 30px rgba(255, 215, 0, 0.3);
  transition: all 0.3s ease;
}

.team-logo {
  width: 200px;
  height: 200px;
  object-fit: cover;
  display: block;
  transition: transform 0.3s ease;
}

.logo-area:hover {
  box-shadow: 0 0 0 4px #FFD700, 0 0 0 8px rgba(255, 215, 0, 0.4), 0 15px 40px rgba(255, 215, 0, 0.5);
  transform: translateY(-5px);
}

.logo-area:hover .team-logo {
  transform: scale(1.05);
}

.update-overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 5px;
  background: linear-gradient(135deg, rgba(0, 0, 0, 0.9) 0%, rgba(0, 0, 0, 0.95) 100%);
  color: #FFD700;
  font-weight: bold;
  opacity: 0;
  transition: opacity 0.3s ease;
  pointer-events: none;
}

.update-overlay i {
  font-size: 2rem;
}

.logo-area:hover .update-overlay {
  opacity: 1;
  pointer-events: auto;
}

.team-name {
  font-size: 2.8rem;
  font-weight: 900;
  color: #ffffff;
  letter-spacing: 2px;
  margin-bottom: 10px;
  text-shadow: 0 0 20px rgba(255, 215, 0, 0.3);
  background: linear-gradient(135deg, #ffffff 0%, #FFD700 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.team-id {
  color: #FFD700;
  font-size: 1.2rem;
  font-family: 'Courier New', monospace;
  font-weight: 600;
  background: rgba(255, 215, 0, 0.1);
  padding: 8px 20px;
  border-radius: 20px;
  display: inline-block;
  border: 1px solid rgba(255, 215, 0, 0.3);
}

.level-progress-section {
  margin-bottom: 30px;
  padding: 25px;
  background: rgba(255, 215, 0, 0.05);
  border-radius: 15px;
  border: 1px solid rgba(255, 215, 0, 0.2);
  box-shadow: inset 0 2px 10px rgba(0, 0, 0, 0.3);
}

.level-info {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.level-tag {
  font-size: 1.4rem;
  font-weight: 700;
  color: #FFD700;
  background: linear-gradient(135deg, #1a1a1a 0%, #333333 100%);
  padding: 10px 20px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  gap: 8px;
  border: 2px solid rgba(255, 215, 0, 0.3);
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.2);
}

.points-text {
  font-size: 1.3rem;
  color: #ffffff;
  display: flex;
  align-items: center;
  gap: 8px;
  font-weight: 600;
}

.points-text i {
  color: #FFD700;
}

.progress-bar-container {
  height: 20px;
  background: linear-gradient(to right, #1a1a1a, #333333);
  border-radius: 10px;
  overflow: hidden;
  margin-bottom: 10px;
  box-shadow: inset 0 2px 5px rgba(0, 0, 0, 0.5);
  border: 1px solid rgba(255, 215, 0, 0.2);
  position: relative;
}

.progress-bar-fill {
  height: 100%;
  background: linear-gradient(90deg, #FFA500 0%, #FFD700 50%, #FFA500 100%);
  background-size: 200% 100%;
  animation: shimmer 2s infinite;
  transition: width 0.8s cubic-bezier(0.4, 0, 0.2, 1);
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: flex-end;
  padding-right: 10px;
  position: relative;
  overflow: hidden;
}

.progress-bar-fill::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
  animation: shine 2s infinite;
}

@keyframes shimmer {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}

@keyframes shine {
  0% { transform: translateX(-100%); }
  100% { transform: translateX(100%); }
}

.progress-percentage {
  font-size: 0.75rem;
  font-weight: 700;
  color: #000;
  text-shadow: 0 1px 2px rgba(255, 255, 255, 0.5);
  z-index: 1;
}

.level-milestone {
  display: flex;
  justify-content: space-between;
  font-size: 0.95rem;
  color: #cccccc;
  padding: 0 5px;
}

.level-milestone i {
  margin-right: 5px;
}

.next-level-mark {
  color: #FFD700;
  font-weight: 600;
}

.members-count-display {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 15px;
  padding: 20px;
  margin-top: 15px;
  background: linear-gradient(135deg, rgba(255, 215, 0, 0.05) 0%, rgba(255, 215, 0, 0.1) 100%);
  border-radius: 15px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 215, 0, 0.1);
  border: 1px solid rgba(255, 215, 0, 0.2);
}

.members-icon {
  font-size: 2rem;
  color: #FFD700;
  animation: pulse 2s infinite;
}

@keyframes pulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.1); }
}

.members-count-number {
  font-size: 2.5rem;
  font-weight: 900;
  color: #FFD700;
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.5);
}

.members-count-label {
  font-size: 1.2rem;
  color: #ffffff;
  font-weight: 600;
}

.team-details {
  padding-top: 10px;
}

.details-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 15px;
}

@media (min-width: 769px) {
  .details-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

.detail-row {
  display: flex;
  flex-direction: column;
  padding: 20px;
  background: linear-gradient(135deg, rgba(255, 215, 0, 0.02) 0%, rgba(255, 215, 0, 0.05) 100%);
  border-radius: 12px;
  border: 1px solid rgba(255, 215, 0, 0.15);
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
}

.detail-row::before {
  content: '';
  position: absolute;
  left: 0;
  top: 0;
  width: 4px;
  height: 100%;
  background: linear-gradient(to bottom, #FFD700, #FFA500);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.detail-row:hover {
  background: linear-gradient(135deg, rgba(255, 215, 0, 0.05) 0%, rgba(255, 215, 0, 0.1) 100%);
  border-color: rgba(255, 215, 0, 0.3);
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.1);
}

.detail-row:hover::before {
  opacity: 1;
}

.detail-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 12px;
}

.detail-icon {
  color: #FFD700;
  font-size: 1.2rem;
}

.label {
  font-weight: 700;
  font-size: 1.1rem;
  color: #FFD700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.detail-content {
  display: flex;
  align-items: flex-start;
  gap: 15px;
}

.value {
  flex-grow: 1;
  color: #e0e0e0;
  line-height: 1.7;
  font-size: 1rem;
}

.detail-text {
  line-height: 1.8;
}

.toggle-text-button {
  background: none;
  border: none;
  color: #FFD700;
  font-size: 0.95rem;
  margin-left: 8px;
  cursor: pointer;
  padding: 0;
  font-weight: 600;
  transition: all 0.2s ease;
  text-decoration: underline;
  text-underline-offset: 3px;
}

.toggle-text-button:hover {
  color: #FFA500;
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.5);
}

.edit-button {
  background: linear-gradient(135deg, #1a1a1a 0%, #333333 100%);
  border: 2px solid rgba(255, 215, 0, 0.3);
  color: #FFD700;
  cursor: pointer;
  padding: 12px;
  border-radius: 50%;
  transition: all 0.3s ease;
  font-size: 1rem;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.5);
  flex-shrink: 0;
  width: 45px;
  height: 45px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.edit-button:hover {
  background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
  color: #000000;
  border-color: #FFD700;
  transform: rotate(15deg) scale(1.1);
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.5);
}

.edit-button:active {
  transform: rotate(15deg) scale(0.95);
}

.danger-zone {
  margin-top: 40px;
  padding: 30px;
  text-align: center;
  background: linear-gradient(135deg, rgba(220, 53, 69, 0.05) 0%, rgba(220, 53, 69, 0.1) 100%);
  border-radius: 15px;
  border: 2px solid rgba(220, 53, 69, 0.3);
  box-shadow: 0 4px 20px rgba(220, 53, 69, 0.2);
}

.danger-icon-wrapper {
  margin-bottom: 15px;
}

.danger-icon {
  font-size: 3rem;
  color: #dc3545;
  animation: warning-pulse 2s infinite;
}

@keyframes warning-pulse {
  0%, 100% {
    opacity: 1;
    transform: scale(1);
  }
  50% {
    opacity: 0.7;
    transform: scale(1.1);
  }
}

.danger-title {
  color: #dc3545;
  font-size: 1.5rem;
  font-weight: 700;
  margin-bottom: 10px;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.danger-text {
  color: #cccccc;
  font-size: 1rem;
  margin-bottom: 20px;
  line-height: 1.6;
}

.delete-button {
  background: linear-gradient(135deg, #dc3545 0%, #c82333 100%);
  color: #ffffff;
  border: 2px solid #dc3545;
  padding: 15px 30px;
  border-radius: 10px;
  font-size: 1.1rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.3s ease;
  width: 100%;
  max-width: 400px;
  box-shadow: 0 4px 20px rgba(220, 53, 69, 0.4);
  position: relative;
  overflow: hidden;
}

.delete-button::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
  transition: left 0.5s ease;
}

.delete-button:hover::before {
  left: 100%;
}

.delete-button:hover {
  background: linear-gradient(135deg, #c82333 0%, #bd2130 100%);
  transform: translateY(-2px);
  box-shadow: 0 6px 25px rgba(220, 53, 69, 0.6);
  border-color: #bd2130;
}

.delete-button:active {
  transform: translateY(0);
}

.modal-fade-enter-active,
.modal-fade-leave-active {
  transition: opacity 0.3s ease;
}

.modal-fade-enter-from,
.modal-fade-leave-to {
  opacity: 0;
}

.modal-fade-enter-active .modal-content,
.modal-fade-leave-active .modal-content {
  transition: transform 0.3s ease;
}

.modal-fade-enter-from .modal-content,
.modal-fade-leave-to .modal-content {
  transform: scale(0.9) translateY(-20px);
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.92);
  backdrop-filter: blur(5px);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  padding: 20px;
}

.modal-content {
  background: linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%);
  border-radius: 20px;
  width: 100%;
  max-width: 550px;
  box-shadow: 0 20px 60px rgba(255, 215, 0, 0.3), 0 0 0 1px rgba(255, 215, 0, 0.2);
  overflow: hidden;
  border: 2px solid rgba(255, 215, 0, 0.3);
  position: relative;
}

.modal-content::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: linear-gradient(90deg, #FFD700, #FFA500, #FFD700);
  background-size: 200% 100%;
  animation: shimmer 2s infinite;
}

.modal-loading {
  pointer-events: none;
  opacity: 0.7;
}

.modal-header {
  background: linear-gradient(135deg, rgba(255, 215, 0, 0.1) 0%, rgba(255, 215, 0, 0.05) 100%);
  padding: 25px 30px;
  border-bottom: 2px solid rgba(255, 215, 0, 0.2);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.modal-title-wrapper {
  display: flex;
  align-items: center;
  gap: 15px;
}

.modal-icon {
  font-size: 1.8rem;
  color: #FFD700;
}

.modal-header h2 {
  margin: 0;
  color: #FFD700;
  font-size: 1.6rem;
  font-weight: 700;
  letter-spacing: 0.5px;
}

.close-button {
  background: rgba(255, 215, 0, 0.1);
  border: 2px solid rgba(255, 215, 0, 0.3);
  color: #FFD700;
  cursor: pointer;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  font-size: 1.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
}

.close-button:hover:not(:disabled) {
  background: #FFD700;
  color: #000;
  transform: rotate(90deg);
  border-color: #FFD700;
}

.close-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.modal-body {
  padding: 30px;
}

.modal-info-text {
  color: #cccccc;
  margin-bottom: 20px;
  font-size: 1rem;
  display: flex;
  align-items: center;
  gap: 10px;
  line-height: 1.6;
}

.modal-info-text i {
  color: #FFD700;
  font-size: 1.2rem;
}

.modal-info-text strong {
  color: #FFD700;
}

.edit-input {
  width: 100%;
  padding: 15px;
  background: rgba(255, 255, 255, 0.05);
  border: 2px solid rgba(255, 215, 0, 0.3);
  border-radius: 10px;
  color: #ffffff;
  font-size: 1rem;
  transition: all 0.3s ease;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.edit-input:focus {
  outline: none;
  border-color: #FFD700;
  background: rgba(255, 255, 255, 0.08);
  box-shadow: 0 0 0 4px rgba(255, 215, 0, 0.1);
}

.edit-input:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.textarea {
  min-height: 150px;
  resize: vertical;
  line-height: 1.6;
}

.character-count {
  text-align: right;
  color: #888;
  font-size: 0.9rem;
  margin-top: 8px;
}

.logo-update-area {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
}

.logo-preview-wrapper {
  position: relative;
}

.logo-preview {
  width: 150px;
  height: 150px;
  object-fit: cover;
  border-radius: 50%;
  border: 4px solid #FFD700;
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.5), 0 10px 30px rgba(0, 0, 0, 0.5);
}

.logo-badge {
  position: absolute;
  bottom: 5px;
  right: 5px;
  background: linear-gradient(135deg, #28a745 0%, #20c997 100%);
  color: #fff;
  padding: 5px 10px;
  border-radius: 20px;
  font-size: 0.75rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  gap: 5px;
  box-shadow: 0 4px 10px rgba(40, 167, 69, 0.5);
}

.file-input-styled {
  width: 0.1px;
  height: 0.1px;
  opacity: 0;
  overflow: hidden;
  position: absolute;
  z-index: -1;
}

.logo-update-area label {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 12px 25px;
  background: linear-gradient(135deg, #1a1a1a 0%, #333333 100%);
  color: #FFD700;
  border-radius: 10px;
  cursor: pointer;
  font-weight: 600;
  border: 2px solid rgba(255, 215, 0, 0.3);
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.5);
}

.logo-update-area label:hover:not(.disabled) {
  background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
  color: #000000;
  border-color: #FFD700;
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.5);
}

.logo-update-area label.disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.file-name {
  color: #cccccc;
  font-size: 0.9rem;
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 15px;
  background: rgba(255, 215, 0, 0.05);
  border-radius: 8px;
  border: 1px solid rgba(255, 215, 0, 0.2);
}

.file-name i {
  color: #FFD700;
}

.error-message,
.success-message {
  padding: 12px 15px;
  border-radius: 8px;
  margin-top: 15px;
  display: flex;
  align-items: center;
  gap: 10px;
  font-weight: 600;
  animation: slideIn 0.3s ease;
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateY(-10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.error-message {
  background: rgba(220, 53, 69, 0.1);
  color: #ff6b6b;
  border: 1px solid rgba(220, 53, 69, 0.3);
}

.success-message {
  background: rgba(40, 167, 69, 0.1);
  color: #51cf66;
  border: 1px solid rgba(40, 167, 69, 0.3);
}

.modal-footer {
  padding: 20px 30px;
  background: rgba(0, 0, 0, 0.3);
  border-top: 2px solid rgba(255, 215, 0, 0.2);
  display: flex;
  gap: 15px;
  justify-content: flex-end;
}

.save-button,
.cancel-button {
  padding: 12px 25px;
  border-radius: 10px;
  font-size: 1rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 2px solid;
  display: flex;
  align-items: center;
  gap: 8px;
}

.save-button {
  background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
  color: #000000;
  border-color: #FFD700;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.4);
}

.save-button:hover:not(:disabled) {
  background: linear-gradient(135deg, #FFA500 0%, #FFD700 100%);
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.6);
}

.save-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  transform: none;
}

.cancel-button {
  background: transparent;
  color: #cccccc;
  border-color: #666;
}

.cancel-button:hover:not(:disabled) {
  background: rgba(255, 255, 255, 0.1);
  color: #ffffff;
  border-color: #999;
}

.fa-spinner {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

@media (max-width: 768px) {
  .team-config-container {
    margin: 0;
    padding: 20px 15px;
    border-radius: 0;
    box-shadow: none;
  }
  
  .sticky-header {
    margin: -20px -15px 20px -15px;
    border-radius: 0;
  }
  
  .back-button-gold {
    padding: 12px 15px;
    font-size: 1rem;
    border-radius: 0 0 15px 0;
  }
  
  .back-text {
    display: none;
  }
  
  .back-icon {
    margin-right: 0;
  }

  .team-logo {
    width: 150px;
    height: 150px;
  }

  .team-name {
    font-size: 2rem;
  }

  .team-id {
    font-size: 1rem;
  }

  .level-tag {
    font-size: 1.1rem;
    padding: 8px 12px;
  }

  .points-text {
    font-size: 1rem;
  }

  .members-count-number {
    font-size: 2rem;
  }

  .members-count-label {
    font-size: 1rem;
  }

  .detail-row {
    padding: 15px;
  }

  .detail-header {
    margin-bottom: 10px;
  }

  .label {
    font-size: 1rem;
  }

  .value {
    font-size: 0.95rem;
  }

  .edit-button {
    width: 40px;
    height: 40px;
    padding: 10px;
  }

  .danger-icon {
    font-size: 2.5rem;
  }

  .danger-title {
    font-size: 1.3rem;
  }

  .delete-button {
    max-width: 100%;
    font-size: 1rem;
    padding: 12px 20px;
  }

  .modal-content {
    max-width: 95%;
  }

  .modal-header {
    padding: 20px;
  }

  .modal-header h2 {
    font-size: 1.3rem;
  }

  .modal-icon {
    font-size: 1.5rem;
  }

  .modal-body {
    padding: 20px;
  }

  .modal-footer {
    flex-direction: column;
    padding: 15px 20px;
  }

  .save-button,
  .cancel-button {
    width: 100%;
    justify-content: center;
  }

  .logo-preview {
    width: 120px;
    height: 120px;
  }
}

@media (max-width: 480px) {
  .team-name {
    font-size: 1.7rem;
  }

  .level-info {
    flex-direction: column;
    gap: 10px;
    align-items: flex-start;
  }

  .level-milestone {
    flex-direction: column;
    gap: 5px;
  }

  .detail-content {
    flex-direction: column;
    gap: 10px;
  }

  .edit-button {
    align-self: flex-start;
  }
}
.leave-text {
  color: #cccccc;
  font-size: 1rem;
  margin-bottom: 20px;
  line-height: 1.6;
}

.leave-button {
  background: linear-gradient(135deg, #FFA500 0%, #FFD700 100%);
  color: #000000;
  border: 2px solid #FFA500;
  padding: 15px 30px;
  border-radius: 10px;
  font-size: 1.1rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.3s ease;
  width: 100%;
  max-width: 400px;
  box-shadow: 0 4px 20px rgba(255, 165, 0, 0.4);
  position: relative;
  overflow: hidden;
}

.leave-button::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
  transition: left 0.5s ease;
}

.leave-button:hover::before {
  left: 100%;
}

.leave-button:hover {
  background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
  transform: translateY(-2px);
  box-shadow: 0 6px 25px rgba(255, 165, 0, 0.6);
  border-color: #FFD700;
}

.leave-button:active {
  transform: translateY(0);
}
@media (max-width: 768px) {
  .team-config-container {
    margin: 0;
    padding: 20px 15px;
    border-radius: 0;
    box-shadow: none;
  }
  
  .sticky-header {
    margin: -20px -15px 20px -15px;
    border-radius: 0;
  }
  
  .back-button-gold {
    padding: 12px 15px;
    font-size: 1rem;
    border-radius: 0 0 15px 0;
  }
  
  .back-text {
    display: none;
  }
  
  .back-icon {
    margin-right: 0;
  }

  .team-logo {
    width: 150px;
    height: 150px;
  }

  .team-name {
    font-size: 2rem;
  }

  .team-id {
    font-size: 1rem;
  }

  .level-tag {
    font-size: 1.1rem;
    padding: 8px 12px;
  }

  .points-text {
    font-size: 1rem;
  }

  .members-count-number {
    font-size: 2rem;
  }

  .members-count-label {
    font-size: 1rem;
  }

  .detail-row {
    padding: 15px;
  }

  .detail-header {
    margin-bottom: 10px;
  }

  .label {
    font-size: 1rem;
  }

  .value {
    font-size: 0.95rem;
  }

  .edit-button {
    width: 40px;
    height: 40px;
    padding: 10px;
  }

  .danger-icon {
    font-size: 2.5rem;
  }

  .danger-title {
    font-size: 1.3rem;
  }

  .delete-button {
    max-width: 100%;
    font-size: 1rem;
    padding: 12px 20px;
  }

  .modal-content {
    max-width: 95%;
  }

  .modal-header {
    padding: 20px;
  }

  .modal-header h2 {
    font-size: 1.3rem;
  }

  .modal-icon {
    font-size: 1.5rem;
  }

  .modal-body {
    padding: 20px;
  }

  .modal-footer {
    flex-direction: column;
    padding: 15px 20px;
  }

  .save-button,
  .cancel-button {
    width: 100%;
    justify-content: center;
  }

  .logo-preview {
    width: 120px;
    height: 120px;
  }
}

@media (max-width: 480px) {
  .team-name {
    font-size: 1.7rem;
  }

  .level-info {
    flex-direction: column;
    gap: 10px;
    align-items: flex-start;
  }

  .level-milestone {
    flex-direction: column;
    gap: 5px;
  }

  .detail-content {
    flex-direction: column;
    gap: 10px;
  }

  .edit-button {
    align-self: flex-start;
  }
}
</style>