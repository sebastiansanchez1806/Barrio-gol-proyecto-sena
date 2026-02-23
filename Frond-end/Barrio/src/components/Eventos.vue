<template>
  <header>
    <div class="d-none d-md-block">
      <Headerapp></Headerapp>
    </div>
    <div class="d-block d-md-none">
      <headermobile></headermobile>
    </div>
  </header>

  <h1 class="titulo_torneo">Lista de Torneos y Partidos</h1>

  <div class="main-container">
    <div class="buscador_torneo">
      <div class="search-container">
        <div class="selector-wrapper">
          <div class="selector-container" @click="toggleSelector">
            <div class="selector-display">
              <span class="selector-icon">{{ tipoSeleccionado === 'torneos' ? '🏆' : '⚽' }}</span>
              <span class="selector-text">{{ tipoSeleccionado === 'torneos' ? 'Torneos' : 'Partidos' }}</span>
              <span class="selector-arrow" :class="{ 'rotated': selectorAbierto }">
                <svg width="12" height="8" viewBox="0 0 12 8" fill="none">
                  <path d="M1 1.5L6 6.5L11 1.5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
              </span>
            </div>
            <div class="selector-dropdown" :class="{ 'open': selectorAbierto }">
              <div class="selector-option" @click.stop="seleccionarTipo('torneos')">
                <span class="option-icon">🏆</span>
                <span>Torneos</span>
              </div>
              <div class="selector-option" @click.stop="seleccionarTipo('partidos')">
                <span class="option-icon">⚽</span>
                <span>Partidos</span>
              </div>
            </div>
          </div>
        </div>

        <div class="buttons-row">
            <div class="crear-dropdown relative">
              <button @click="abrirModal('crear')" class="crear-btn">
                <span class="btn-icon">➕</span>
                <span class="btn-text">Crear</span>
              </button>
            </div>
            <div class="menu-wrapper">
              <button @click="abrirModal('creados')" class="menu-btn">
                <span class="btn-icon">📁</span>
                <span class="btn-text">Creados</span>
              </button>
            </div>
            <div class="menu-wrapper">
              <button @click="abrirModal('finalizados')" class="menu-btn">
                <span class="btn-icon">✅</span>
                <span class="btn-text">Finalizados</span>
              </button>
            </div>
        </div>

      </div>
    </div>

    <ListaTorneos v-if="tipoSeleccionado === 'torneos'" />
    <ListaPartidos v-else-if="tipoSeleccionado === 'partidos'" />
  </div>

  <div v-if="modalAbierto" class="modal-overlay" @click.self="cerrarModal">
    <div class="modal-menu">
      <h3 class="modal-title">{{ modalTitulo }}</h3>
      
      <template v-if="modalTipo === 'crear'">
        <router-link to="/creartorneo" class="dropdown-option" @click="cerrarModal">
          <span class="option-icon">🏆</span>
          <span>Crear Torneo</span>
        </router-link>
        <router-link to="/crearpartido" class="dropdown-option" @click="cerrarModal">
          <span class="option-icon">⚽</span>
          <span>Crear Partido</span>
        </router-link>
      </template>

      <template v-else-if="modalTipo === 'creados'">
        <div @click="irATorneosCreados" class="dropdown-option">
          <span class="option-icon">🏆</span>
          <span>Torneos Creados</span>
        </div>
        <div @click="irAPartidosCreados" class="dropdown-option">
          <span class="option-icon">⚽</span>
          <span>Partidos Creados</span>
        </div>
      </template>

      <template v-else-if="modalTipo === 'finalizados'">
        <div @click="irATorneosFinalizados" class="dropdown-option">
          <span class="option-icon">🏆</span>
          <span>Torneos Finalizados</span>
        </div>
        <div @click="irAPartidosFinalizados" class="dropdown-option">
          <span class="option-icon">⚽</span>
          <span>Partidos Finalizados</span>
        </div>
      </template>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, computed } from 'vue';
import { useRouter } from 'vue-router';
import Headerapp from '@/components/Headerapp.vue';
import headermobile from '@/components/headermobile.vue';
import ListaTorneos from './ListaTorneos.vue';
import ListaPartidos from './ListaPartidos.vue';

const router = useRouter();

// Variables de estado para el nuevo modal
const modalAbierto = ref(false);
const modalTipo = ref(''); // 'crear', 'creados', o 'finalizados'

// Variables existentes
const tipoSeleccionado = ref('torneos');
const selectorAbierto = ref(false);

// Título del modal basado en el tipo
const modalTitulo = computed(() => {
  switch (modalTipo.value) {
    case 'crear':
      return '¿Qué quieres crear?';
    case 'creados':
      return 'Ver Eventos Creados';
    case 'finalizados':
      return 'Ver Eventos Finalizados';
    default:
      return '';
  }
});

// Funciones para el modal
const abrirModal = (tipo) => {
  modalTipo.value = tipo;
  modalAbierto.value = true;
};

const cerrarModal = () => {
  modalAbierto.value = false;
  modalTipo.value = '';
};

// Funciones para el selector personalizado (sin cambios)
const toggleSelector = () => {
  selectorAbierto.value = !selectorAbierto.value;
};

const seleccionarTipo = (tipo) => {
  tipoSeleccionado.value = tipo;
  selectorAbierto.value = false;
};

// Cerrar dropdowns (solo el selector queda) al hacer click fuera
const handleClickOutside = (event) => {
  // Solo se necesita manejar el selector
  if (!event.target.closest('.selector-container')) {
    selectorAbierto.value = false;
  }
  // El modal se cierra al hacer click en el overlay gracias a @click.self
};

onMounted(() => {
  document.addEventListener('click', handleClickOutside);
});

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside);
});

// Funciones de navegación
const irATorneosCreados = () => {
  router.push('/torneo_creados');
  cerrarModal();
};

const irAPartidosCreados = () => {
  router.push('/partidos_creados');
  cerrarModal();
};

const irATorneosFinalizados = () => {
  router.push('/torneos_finalizados');
  cerrarModal();
};

const irAPartidosFinalizados = () => {
  router.push('/partido_finalizados');
  cerrarModal();
};
</script>

<style scoped>
/* Estilos sin variables CSS */

/* General */
* {
  box-sizing: border-box;
}

.main-container {
  padding: 20px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  margin-top: 2rem;
}

.buscador_torneo {
  width: 100%;
  max-width: 1200px;
  margin-bottom: 2rem;
}

.search-container {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
  align-items: center;
  justify-content: center;
  padding: 1rem;
}

/* Nuevo Contenedor para los 3 Botones */
.buttons-row {
    display: flex;
    gap: 1rem;
    flex-wrap: nowrap; /* Evita que los botones salten de línea en pantallas medianas */
    justify-content: center;
    width: 100%; /* Permite que el contenedor de botones se alinee con los demás elementos */
}

.crear-dropdown, .menu-wrapper {
    flex-grow: 1; /* Permite que los botones crezcan para ocupar el espacio disponible */
    max-width: 33.33%; /* Limita el ancho para que no se extiendan demasiado en desktop */
}

/* Estilos Título, Selector y Botones (Mantienen la corrección anterior) */
/* ... (Mantener estilos de .titulo_torneo, .selector-wrapper, .crear-btn, .menu-btn, etc.) ... */


.titulo_torneo {
  margin-top: 8rem;
  text-align: center;
  color: #FFFFFF;
  font-size: clamp(1.5rem, 4vw, 3rem);
  font-weight: 700;
  text-shadow: 0 0 20px rgba(255, 255, 255, 0.5);
  background: linear-gradient(45deg, #FFD700, #FFA500, #FFD700);
  background-size: 200% 200%;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  animation: gradient-shift 3s ease-in-out infinite;
}

@keyframes gradient-shift {
  0%, 100% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
}

/* Selector personalizado */
.selector-wrapper {
  position: relative;
  min-width: 200px;
}

.selector-container {
  position: relative;
  cursor: pointer;
  user-select: none;
}

.selector-display {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.875rem 1.25rem;
  background: linear-gradient(135deg, #000000 0%, #1a1a1a 100%);
  border: 2px solid #FFD700;
  border-radius: 12px;
  color: #FFFFFF;
  font-weight: 600;
  font-size: 1rem;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.selector-display:hover {
  background: linear-gradient(135deg, #1a1a1a 0%, #2a2a2a 100%);
  border-color: rgba(255, 215, 0, 0.8);
  box-shadow: 0 0 20px rgba(255, 215, 0, 0.3);
  transform: translateY(-2px);
}

.selector-icon {
  font-size: 1.25rem;
  animation: bounce 2s infinite;
}

@keyframes bounce {
  0%, 20%, 50%, 80%, 100% { transform: translateY(0); }
  40% { transform: translateY(-5px); }
  60% { transform: translateY(-3px); }
}

.selector-text {
  flex: 1;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.selector-arrow {
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  color: #FFD700;
}

.selector-arrow.rotated {
  transform: rotate(180deg);
}

.selector-dropdown {
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  background: #000000;
  border: 2px solid #FFD700;
  border-radius: 12px;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
  z-index: 1000;
  opacity: 0;
  transform: translateY(-10px);
  pointer-events: none;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  margin-top: 0.5rem;
}

.selector-dropdown.open {
  opacity: 1;
  transform: translateY(0);
  pointer-events: all;
}

.selector-option {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem 1.25rem;
  color: #FFFFFF;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  font-weight: 500;
}

.selector-option:hover {
  background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
  color: #000000;
  transform: translateX(5px);
}

.selector-option:not(:last-child) {
  border-bottom: 1px solid rgba(255, 215, 0, 0.2);
}

.option-icon {
  font-size: 1.25rem;
}

/* Botones mejorados (Crear, Creados, Finalizados) */
.crear-btn, .menu-btn {
  display: flex;
  align-items: center;
  justify-content: center; /* Centrar el contenido dentro del botón */
  gap: 0.5rem;
  width: 100%; /* Ocupa todo el ancho de su contenedor (.crear-dropdown o .menu-wrapper) */
  padding: 0.875rem 1.5rem;
  background: linear-gradient(135deg, #000000 0%, #1a1a1a 100%);
  color: #FFD700;
  border: 2px solid #FFD700;
  border-radius: 12px;
  font-weight: 600;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  position: relative;
  overflow: hidden;
}

.crear-btn::before, .menu-btn::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 215, 0, 0.2), transparent);
  transition: left 0.5s;
}

.crear-btn:hover::before, .menu-btn:hover::before {
  left: 100%;
}

.crear-btn:hover, .menu-btn:hover {
  background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
  color: #000000;
  box-shadow: 0 0 25px rgba(255, 215, 0, 0.4);
  transform: translateY(-3px);
}

.btn-icon {
  font-size: 1.25rem;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.crear-btn:hover .btn-icon, .menu-btn:hover .btn-icon {
  transform: scale(1.2) rotate(180deg);
}

.btn-text {
  font-weight: 60;
}


/* Modal mejorado (Único para los 3 botones) */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.85); /* Fondo más oscuro para enfoque */
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 2000;
  backdrop-filter: blur(8px); /* Blur más fuerte */
  animation: fadeIn 0.3s ease-out;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.modal-menu {
  /* TAMAÑO DEFINIDO Y RESPONSIVE */
  width: 90%; /* Ocupa el 90% del ancho en pantallas pequeñas */
  max-width: 400px; /* Máximo 400px en pantallas grandes */
  min-width: 280px; /* Mínimo 280px para asegurar legibilidad */
  
  background: linear-gradient(135deg, #2a2a2a 0%, #000000 100%); /* Fondo oscuro */
  border-radius: 16px; /* Borde más redondeado */
  padding: 2rem 1.5rem;
  box-shadow: 0 10px 30px rgba(255, 215, 0, 0.2), 0 0 0 4px #FFD700; /* Sombra y borde dorado visible */
  animation: slideIn 0.3s ease-out;
  border: 2px solid #FFD700; /* Borde adicional */
}

@keyframes slideIn {
  from { transform: scale(0.8) rotateX(-30deg); opacity: 0; }
  to { transform: scale(1) rotateX(0deg); opacity: 1; }
}

.modal-title {
  text-align: center;
  color: #FFFFFF; /* Título blanco */
  font-size: 1.75rem;
  font-weight: 800;
  margin-bottom: 2rem;
  padding-bottom: 0.5rem;
  border-bottom: 3px solid #FFD700; /* Separador bajo el título */
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.5);
}

/* Estilos de las Opciones del Modal (dropdown-option) */
.dropdown-option {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1.2rem 1rem; /* Más padding para que sean más grandes */
  color: #FFFFFF;
  text-decoration: none;
  font-weight: 700;
  font-size: 1.1rem;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  
  /* Borde, Sombra y Estilo para hacerlo más bonito */
  border-radius: 10px;
  margin-bottom: 1rem;
  background-color: #1a1a1a; /* Fondo para el botón */
  border: 2px solid #FFD700; /* El borde que pediste */
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.5);
  cursor: pointer;
  position: relative;
  overflow: hidden;
}

.dropdown-option:hover {
  background: linear-gradient(90deg, #FFD700 0%, #FFA500 100%);
  color: #000000;
  transform: translateY(-3px) scale(1.02); /* Efecto 3D al pasar el mouse */
  border-color: #000000;
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.5);
}

.dropdown-option span {
    z-index: 1; /* Asegura que el texto esté sobre cualquier efecto */
}

.dropdown-option .option-icon {
    font-size: 1.5rem;
}

/* --- Responsive Design Corregido para los Botones --- */

/* Por defecto (Mobile First) */
@media (max-width: 768px) {
  .main-container {
    padding: 1rem;
    margin-top: 1rem;
    gap: 2rem;
  }

  .titulo_torneo {
    margin-top: 6rem;
    font-size: 2rem;
  }

  .search-container {
    /* Aquí permitimos que el contenedor principal siga siendo columna */
    flex-direction: column;
    gap: 1rem;
    padding: 1.5rem 1rem;
  }
  
  .selector-wrapper {
      width: 100%;
  }

  .buttons-row {
    flex-direction: column; /* Forzamos que los botones se apilen en mobile */
    gap: 1rem;
  }
  
  .crear-dropdown,
  .menu-wrapper {
    width: 100%;
    max-width: unset; /* Deshacemos la limitación de max-width */
  }

  .selector-display,
  .crear-btn,
  .menu-btn {
    justify-content: center;
    padding: 1rem;
    width: 100%;
  }

  .modal-menu {
    margin: 1rem;
    width: calc(100% - 2rem);
    max-width: 400px;
  }
}

/* Small Mobile (Solo Iconos) */
@media (max-width: 480px) {
  .titulo_torneo {
    font-size: 1.5rem;
    margin-top: 4rem;
  }
  
  .buttons-row {
    flex-direction: row; /* Aquí los ponemos en fila, solo con iconos, para ahorrar espacio */
    flex-wrap: nowrap;
    width: 100%;
    justify-content: space-between;
  }
  
  .crear-dropdown,
  .menu-wrapper {
    flex-grow: 1; /* Crecen equitativamente */
  }

  .btn-text {
    display: none; /* Ocultamos el texto para dejar solo el icono */
  }

  .crear-btn,
  .menu-btn {
    min-width: 60px;
    padding: 0.75rem; /* Ajuste de padding para que sean más pequeños */
  }
}

/* Desktop/Tablet (Botones uno al lado del otro) */
@media (min-width: 769px) {
    .search-container {
      /* Volvemos a la fila para escritorio */
      flex-direction: row;
      justify-content: space-between;
    }
    
    .selector-wrapper {
        margin-right: auto; /* Empuja el selector a la izquierda */
        max-width: 250px; /* Limita el tamaño del selector */
    }

    .buttons-row {
        flex-direction: row;
        width: auto; /* Dejamos que el ancho se ajuste al contenido */
        flex-grow: 0; /* No obligamos a que crezca innecesariamente */
    }
    
    /* Aseguramos que los botones de menú se vean bien en fila */
    .crear-dropdown, .menu-wrapper {
        max-width: unset;
        flex-grow: 1;
        flex-basis: 0;
    }

    .btn-text {
        display: block; /* Aseguramos que el texto se vea en desktop */
    }
}
</style>