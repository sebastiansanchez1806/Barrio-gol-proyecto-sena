<template>
  <div class="main-container">
    <div class="header-fijo">
      <div class="header-content">
        <button @click="$router.push({ name: 'torneos' })" class="boton-volver-compacto">
          <i class="fas fa-arrow-left"></i>
          <span class="texto-volver">Volver</span>
        </button>
        <div class="buscador-compacto">
          <i class="fas fa-search search-icon"></i>
          <input
            type="text"
            v-model="textoBusqueda"
            placeholder="Buscar..."
            class="input-buscar"
          />
        </div>
        <div class="pestanas-modernas">
          <button 
            @click="cambiarPestana('espera')"
            :class="['pestaña-btn', { activa: pestañaActiva === 'espera' }]"
          >
            <i class="fas fa-clock"></i>
            <span class="texto-pestaña">Espera</span>
            <span class="contador" v-if="partidosEnEsperaFiltrados.length">{{ partidosEnEsperaFiltrados.length }}</span>
          </button>
          
          <button 
            @click="cambiarPestana('finalizados')"
            :class="['pestaña-btn', { activa: pestañaActiva === 'finalizados' }]"
          >
            <i class="fas fa-trophy"></i>
            <span class="texto-pestaña">Finalizados</span>
            <span class="contador" v-if="partidosFinalizadosFiltrados.length">{{ partidosFinalizadosFiltrados.length }}</span>
          </button>
        </div>
      </div>
    </div>
    <div class="contenido-principal" ref="scrollContainer">
      <div class="container">
        <div v-show="pestañaActiva === 'espera'" class="partidos-section fade-in">
          <div v-if="partidosEnEsperaFiltrados.length" class="partidos-grid">
            <div 
              v-for="partido in partidosEnEsperaFiltrados" 
              :key="partido.id" 
              class="partido-card hover-lift"
            >
              <div class="card-header">
                <img
                  :src="partido.logomatch || 'https://via.placeholder.com/80x80?text=Sin+Logo'"
                  alt="logo"
                  class="logo-partido"
                />
                <span class="estado-badge espera">En Espera</span>
              </div>
              <div class="card-content">
                <h3 class="partido-titulo">{{ partido.name }}</h3>
                <div class="partido-info">
                  <div class="info-item">
                    <i class="fas fa-futbol"></i>
                    <span>iD: {{ partido.id }}</span>
                  </div>
                  <div class="info-item">
                    <i class="fas fa-futbol"></i>
                    <span>{{ partido.tipo_futbol }}</span>
                  </div>
                  <div class="info-item">
                    <i class="fas fa-calendar-alt"></i>
                    <span>Fecha: {{ partido.dia }}</span>
                  </div>
                  <div class="info-item">
                    <i class="fas fa-clock"></i>
                    <span>Hora: {{ formatearHoraColombia(partido.dia, partido.hora) }}</span>
                  </div>
                    <div class="info-item">
                    <i class="fas fa-map-marker-alt"></i>
                    <span>lugar: {{ partido.lugar.length > 10 ? partido.lugar.slice(0, 10) + '...' : partido.lugar }}</span>
                  </div>
                  <div class="info-item apuesta">
                    <i class="fas fa-coins"></i>
                    <span class="apuesta-valor">{{ formatoPesos(partido.apuesta) }}</span>
                  </div>
                </div>
              </div>
              <div class="card-actions">
                <button @click="verDetalle(partido)" class="btn-secondary">
                  <i class="fas fa-info-circle"></i>
                  Detalles
                </button>
                <button @click="irAComponente(partido.id)" class="btn-primary">
                  <i class="fas fa-sign-in-alt"></i>
                  Ingresar
                </button>
              </div>
            </div>
          </div>
          
          <div class="scroll-status-container" v-if="!textoBusqueda">
            <div v-if="esperaPaginacion.cargando && partidosEnEspera.length > 0" class="loading-more">
              <i class="fas fa-spinner fa-spin"></i> Cargando más partidos...
            </div>
            <div v-else-if="esperaPaginacion.error" class="error-loading">
              <i class="fas fa-exclamation-triangle"></i> Error al cargar datos.
            </div>
            <div v-else-if="!esperaPaginacion.hayMas && partidosEnEspera.length > 0" class="no-more-data">
              <i class="fas fa-check-circle"></i> No hay más partidos en espera.
            </div>
            <div v-else-if="partidosEnEspera.length === 0 && !esperaPaginacion.cargando" class="empty-state">
              <i class="fas fa-calendar-times"></i>
              <h3>No hay partidos en espera</h3>
              <p>Los partidos aparecerán aquí cuando estén disponibles</p>
            </div>
            <div v-else-if="partidosEnEspera.length === 0 && esperaPaginacion.cargando" class="loading-more">
              <i class="fas fa-spinner fa-spin"></i> Cargando partidos...
            </div>
          </div>
        </div>
        
        <div v-show="pestañaActiva === 'finalizados'" class="partidos-section fade-in">
          <div v-if="partidosFinalizadosFiltrados.length" class="partidos-grid">
            <div 
              v-for="partido in partidosFinalizadosFiltrados" 
              :key="partido.id" 
              class="partido-card hover-lift"
            >
              <div class="card-header">
                <img
                  :src="partido.logo || partido.logomatch || 'https://via.placeholder.com/80x80?text=Sin+Logo'"
                  alt="logo"
                  class="logo-partido"
                />
                <span class="estado-badge finalizado">Finalizado</span>
              </div>
              <div class="card-content">
                <h3 class="partido-titulo">{{ partido.name }}</h3>
                <div class="partido-info">
                   <div class="info-item">
                    <i class="fas fa-futbol"></i>
                    <span>ID: {{ partido.id }}</span>
                  </div>
                  <div class="info-item">
                    <i class="fas fa-futbol"></i>
                    <span>{{ partido.tipo_futbol }}</span>
                  </div>
                  <div class="info-item">
                    <i class="fas fa-map-marker-alt"></i>
                    <span>lugar: {{ partido.lugar.length > 10 ? partido.lugar.slice(0, 10) + '...' : partido.lugar }}</span>
                  </div>
                  <div class="info-item">
                    <i class="fas fa-calendar-alt"></i>
                    <span>Fecha: {{ partido.dia }}</span>
                  </div>
                  <div class="info-item">
                    <i class="fas fa-clock"></i>
                    <span>Hora: {{ formatearHoraColombia(partido.dia, partido.hora) }}</span>
                  </div>
                  <div class="info-item apuesta">
                    <i class="fas fa-coins"></i>
                    <span class="apuesta-valor">{{ formatoPesos(partido.apuesta) }}</span>
                  </div>
                </div>
              </div>
              <div class="card-actions">
                <button @click="verDetalle(partido)" class="btn-secondary">
                  <i class="fas fa-info-circle"></i>
                  Detalles
                </button>
                <button @click="irAComponente3(partido.id)" class="btn-primary">
                  <i class="fas fa-trophy"></i>
                  Resultado
                </button>
              </div>
            </div>
          </div>
          
          <div class="scroll-status-container" v-if="!textoBusqueda">
            <div v-if="finalizadosPaginacion.cargando && partidosFinalizados.length > 0" class="loading-more">
              <i class="fas fa-spinner fa-spin"></i> Cargando más partidos...
            </div>
            <div v-else-if="finalizadosPaginacion.error" class="error-loading">
              <i class="fas fa-exclamation-triangle"></i> Error al cargar datos.
            </div>
            <div v-else-if="!finalizadosPaginacion.hayMas && partidosFinalizados.length > 0" class="no-more-data">
              <i class="fas fa-check-circle"></i> No hay más partidos finalizados.
            </div>
            <div v-else-if="partidosFinalizados.length === 0 && !finalizadosPaginacion.cargando" class="empty-state">
              <i class="fas fa-trophy"></i>
              <h3>No hay partidos finalizados</h3>
              <p>Los resultados de tus partidos aparecerán aquí</p>
            </div>
            <div v-else-if="partidosFinalizados.length === 0 && finalizadosPaginacion.cargando" class="loading-more">
              <i class="fas fa-spinner fa-spin"></i> Cargando partidos...
            </div>
          </div>
        </div>
      </div>
    </div>
    <div v-if="modalActivo" class="modal-overlay" @click.self="modalActivo = false">
      <div class="modal-detalle">
        <div class="modal-header">
          <h2 class="modal-title">
            <i class="fas fa-info-circle"></i>
            Detalles del Partido
          </h2>
          <button class="modal-close-btn" @click="modalActivo = false">
            <i class="fas fa-times"></i>
          </button>
        </div>
        <div class="modal-body">
          <div v-if="detalleLoading" class="loading-container">
            <div class="loading-spinner"></div>
            <p>Cargando información...</p>
          </div>
          <div v-else-if="detalleError" class="error-container">
            <i class="fas fa-exclamation-triangle"></i>
            <p>{{ detalleError }}</p>
          </div>
          <div v-else-if="partidoSeleccionado && partidoSeleccionado.name" class="detalle-content">
            <div class="detalle-header">
              <img 
                :src="partidoSeleccionado.logomatch || 'https://via.placeholder.com/100x100?text=Sin+Logo'"
                alt="Logo del partido"
                class="detalle-logo"
              />
              <div class="detalle-info-principal">
                <h3>{{ partidoSeleccionado.name }}</h3>
                <span class="modalidad">{{ partidoSeleccionado.tipo_futbol || 'Fútbol 11' }}</span>
              </div>
            </div>
            <div class="detalle-grid">
                <div class="detalle-item">
                <div class="item-icon">
                  <i class="fas fa-hashtag"></i>
                </div>
                <div class="item-content">
                  <label>Id</label>
                  <span>{{ partidoSeleccionado.id_Partido || partidoSeleccionado.id }}</span>
                </div>
              </div>
              <div class="detalle-item">
                <div class="item-icon">
                  <i class="fas fa-calendar-alt"></i>
                </div>
                <div class="item-content">
                  <label>Fecha y Hora</label>
                  <span>{{ partidoSeleccionado.dia }} - {{ formatearHoraColombia(partidoSeleccionado.dia, partidoSeleccionado.hora) }}</span>
                </div>
              </div>
              <div class="detalle-item">
                <div class="item-icon gold">
                  <i class="fas fa-coins"></i>
                </div>
                <div class="item-content">
                  <label>Apuesta</label>
                  <span class="apuesta-modal">{{ formatoPesos(partidoSeleccionado.apuesta) }}</span>
                </div>
              </div>
              <div class="detalle-item">
                <div class="item-icon">
                  <i class="fas fa-clipboard-list"></i>
                </div>
                <div class="item-content">
                  <label>Reglas</label>
                  <span>{{ partidoSeleccionado.reglas || 'Reglas estándar del torneo' }}</span>
                </div>
              </div>
              <div class="detalle-item">
                <div class="item-icon">
                  <i class="fas fa-map-pin"></i>
                </div>
                <div class="item-content">
                  <label>Lugar</label>
                  <span>{{ partidoSeleccionado.lugar || 'Campo deportivo' }}</span>
                </div>
              </div>
              <div class="detalle-item">
                <div class="item-icon">
                  <i class="fas fa-route"></i>
                </div>
                <div class="item-content">
                  <label>Cómo llegar</label>
                  <span>{{ partidoSeleccionado.como_llegar || 'Consulta la ubicación en el mapa' }}</span>
                </div>
              </div>
              <div class="detalle-item ubicacion">
                <div class="item-icon">
                  <i class="fas fa-map-marker-alt"></i>
                </div>
                <div class="item-content">
                  <label>Ubicación</label>
                  <span>{{ partidoSeleccionado.ubicacionpartido || partidoSeleccionado.ubicacion || 'Disponible en Google Maps' }}</span>
                </div>
              </div>
            </div>
            <div class="modal-actions">
              <a
                v-if="partidoSeleccionado.ubicacionpartido || partidoSeleccionado.ubicacion"
                class="btn-maps"
                :href="`http://maps.google.com/?q=$${encodeURIComponent(partidoSeleccionado.ubicacionpartido || partidoSeleccionado.ubicacion || '')}`"
                target="_blank"
              >
                <i class="fas fa-map-marked-alt"></i>
                Ver en Google Maps
              </a>
              <div v-else class="no-ubicacion">
                <i class="fas fa-exclamation-circle"></i>
                <span>No hay información de ubicación disponible</span>
              </div>

              <div v-if="partidoSeleccionado.imagen_cancha" class="imagen-cancha-container">
                <label class="cancha-label">Vista de la Cancha:</label>
                <img
                    :src="partidoSeleccionado.imagen_cancha"
                    alt="Imagen de la Cancha"
                    class="imagen-cancha-modal"
                />
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { onMounted, ref, computed, onActivated, onDeactivated, onBeforeUnmount, watch, nextTick } from 'vue';
import axios from 'axios';
import { useUsuarios } from '@/stores/usuario';
import { useRouter } from 'vue-router';
<<<<<<< HEAD:Frond-end/Barrio/src/components/partidos_creado.vue
=======
import Headerapp from '../layout/Headerapp.vue';
import headermobile from '../layout/headermobile.vue';
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/partidos/partidos_creado.vue

// 🔑 IMPORTANTE: Necesario para que KeepAlive lo reconozca
export default {
    name: 'PartidosCreados', // ⬅️ DEBE COINCIDIR con el 'include' en App.vue
    setup() {
        const textoBusqueda = ref('');
        const pestañaActiva = ref('espera');
        const router = useRouter();
        const usuariosStore = useUsuarios();
        const partidosEnEspera = ref([]);
        const partidosFinalizados = ref([]);
        const modalActivo = ref(false);
        const partidoSeleccionado = ref(null);
        const detalleLoading = ref(false);
        const detalleError = ref('');
        const URL_BASE = "http://127.0.0.1:8000/";
        
        // Referencia para el contenedor de scroll
        const scrollContainer = ref(null);
        const PAGE_SIZE = 10;

        // 1. ESTADO PERSISTENTE
        const estadoGuardado = ref({
            pestaña: 'espera', 
            // Posición de scroll por separado para cada pestaña.
            scrollPos: { espera: 0, finalizados: 0 } 
        });

        // 2. ESTADO DE PAGINACIÓN
        const esperaPaginacion = ref({
            skip: 0, limit: PAGE_SIZE, cargando: false, hayMas: true, error: false,
        });

        const finalizadosPaginacion = ref({
            skip: 0, limit: PAGE_SIZE, cargando: false, hayMas: true, error: false,
        });
        
        // --------------------------------------------------------
        // FUNCIONES DE UTILIDAD
        // --------------------------------------------------------

        const agregarURL = (ruta) => {
            if (!ruta) return null;
            if (ruta.startsWith(URL_BASE) || ruta.startsWith('http')) {
                return ruta; 
            }
            return `${URL_BASE}${ruta}`;
        };
        
        const setBackground = (color) => {
            document.body.style.background = color;
        };

        function normalizarPartido(partido) {
            return {
                ...partido,
                id: partido.id_Partido || partido.id || partido.id_partido, 
                name: partido.name || partido.nombre_partido || partido.nombre || '',
                tipo_futbol: partido.tipo_futbol || partido.modalidad || '',
                dia: partido.dia || partido.fecha || '',
                hora: partido.hora || '',
                apuesta: partido.apuesta || 0,
                reglas: partido.reglas || '',
                como_llegar: partido.como_llegar || '',
                imagen_cancha: agregarURL(partido.imagen_cancha), 
                logomatch: agregarURL(partido.logomatch),
                ubicacionpartido: partido.ubicacionpartido || partido.ubicacion || '',
                ubicacion: partido.ubicacion || partido.ubicacionpartido || '',
                lugar: partido.lugar || '',
                logo: agregarURL(partido.logo) || agregarURL(partido.logomatch), 
            };
        }
        
        const formatearHoraColombia = (dia, hora) => { 
            if (!dia || !hora) return 'N/A';
            const fechaString = `${dia}T${hora}`;
            const fecha = new Date(fechaString);
            if (isNaN(fecha)) {
                try {
                    const [h, m] = hora.split(':');
                    if (h !== undefined && m !== undefined) {
                        const horaLocal = new Date();
                        horaLocal.setHours(h, m, 0);
                        return horaLocal.toLocaleTimeString('es-CO', { hour: 'numeric', minute: '2-digit', hour12: true });
                    }
                } catch (e) {
                    return hora;
                }
                return hora;
            }
            const opciones = { timeZone: 'America/Bogota', hour: 'numeric', minute: '2-digit', hour12: true };
            return fecha.toLocaleTimeString('es-CO', opciones);
        };
        
        const formatoPesos = (valor) => {
            if (!valor) return '$0';
            return '$' + new Intl.NumberFormat('es-CO').format(valor);
        };

        // --------------------------------------------------------
        // FUNCIÓN DE CARGA CON PAGINACIÓN
        // --------------------------------------------------------

        const cargarPartidos = async (tipo, reset = false) => {
            const paginacion = tipo === 'espera' ? esperaPaginacion.value : finalizadosPaginacion.value;
            const partidosRef = tipo === 'espera' ? partidosEnEspera : partidosFinalizados;
            const endpoint = tipo === 'espera' ? 'partidos_en_espera' : 'partidos_finalizados';
            
            const documento = usuariosStore.usuario?.documento;
            
            if (!documento) {
                console.warn("Documento de usuario no disponible.");
                return;
            }

            if (paginacion.cargando || (!paginacion.hayMas && !reset)) return;
            if (textoBusqueda.value && paginacion.skip > 0 && !reset) return; 

            if (reset) {
                paginacion.skip = 0;
                partidosRef.value = [];
                paginacion.hayMas = true;
                paginacion.error = false;
            }
            
            paginacion.cargando = true;
            
            try {
                const res = await axios.get(`${URL_BASE}${endpoint}/${documento}`, {
                    params: {
                        skip: paginacion.skip,
                        limit: paginacion.limit,
                    },
                });

                const nuevosPartidos = res.data.map(normalizarPartido);
                
                partidosRef.value = [...partidosRef.value, ...nuevosPartidos];
                
                // Determinar si hay más páginas
                if (nuevosPartidos.length < paginacion.limit) {
                    paginacion.hayMas = false;
                } else {
                    paginacion.skip += paginacion.limit; // Preparar para la próxima carga
                }

            } catch (error) {
                // 🚀 CAMBIO CLAVE: Manejo de errores simplificado.
                // Si el backend devuelve [], ya no lanza 404, por lo que 
                // solo necesitamos manejar errores inesperados (red, 5xx, etc.)
                paginacion.error = true;
                console.error(`Error cargando partidos ${tipo}:`, error);
            } finally {
                paginacion.cargando = false;
            }
        };

        // --------------------------------------------------------
        // LÓGICA DE EVENTOS Y VISTAS
        // --------------------------------------------------------

        const handleScroll = () => {
            const contenedor = scrollContainer.value;
            if (!contenedor) return;

            const { scrollTop, scrollHeight, clientHeight } = contenedor;

            // Cargar más datos si el usuario está a 200px del final y NO hay una búsqueda activa
            if (scrollTop + clientHeight >= scrollHeight - 200 && !textoBusqueda.value) {
                if (pestañaActiva.value === 'espera') {
                    cargarPartidos('espera');
                } else if (pestañaActiva.value === 'finalizados') {
                    cargarPartidos('finalizados');
                }
            }
        };
        
        // 🔑 MODIFICACIÓN CLAVE: Guardar/Restaurar scroll y estado
        const cambiarPestana = async (nuevaPestana) => {
            
            // 1. Guardar la posición actual de la pestaña que se va
            if (scrollContainer.value) {
                const currentScroll = scrollContainer.value.scrollTop;
                if (pestañaActiva.value === 'espera') {
                    estadoGuardado.value.scrollPos.espera = currentScroll;
                } else {
                    estadoGuardado.value.scrollPos.finalizados = currentScroll;
                }
            }
            
            // 2. Cambiar la pestaña y guardar el estado
            pestañaActiva.value = nuevaPestana;
            estadoGuardado.value.pestaña = nuevaPestana; 

            await nextTick(); 

            // 3. Restaurar la posición de scroll para la pestaña entrante
            if (scrollContainer.value) {
                const scrollPos = nuevaPestana === 'espera' 
                    ? estadoGuardado.value.scrollPos.espera
                    : estadoGuardado.value.scrollPos.finalizados;
                    
                scrollContainer.value.scrollTop = scrollPos;
            }

            // 4. Lógica de carga: forzar una carga si la lista está vacía o si se está buscando.
            const partidosRef = nuevaPestana === 'espera' ? partidosEnEspera : partidosFinalizados;
            if (partidosRef.value.length === 0 || textoBusqueda.value) {
                cargarPartidos(nuevaPestana, true);
            }
        };

        // Observar cambios en el término de búsqueda para resetear la lista y cargar la primera página con el filtro.
        watch(textoBusqueda, () => {
            // Cuando cambia la búsqueda, reseteamos la lista y cargamos la primera página de la pestaña activa.
            // Nota: El filtrado real es en el computed, esta llamada es para refrescar si el BE soportara búsqueda.
            // Ya que el filtro está en FE, el reset asegura que solo se muestre el filtro.
            cargarPartidos(pestañaActiva.value, true);
        });
        
        // Filtros por busqueda (en frontend, basados en lo que está en memoria)
        const partidosEnEsperaFiltrados = computed(() => {
            if (!textoBusqueda.value) return partidosEnEspera.value;
            const busquedaLower = textoBusqueda.value.toLowerCase();
            return partidosEnEspera.value.filter(p => p.name.toLowerCase().includes(busquedaLower));
        });

        const partidosFinalizadosFiltrados = computed(() => {
            if (!textoBusqueda.value) return partidosFinalizados.value;
            const busquedaLower = textoBusqueda.value.toLowerCase();
            return partidosFinalizados.value.filter(p => p.name.toLowerCase().includes(busquedaLower));
        });


        const verDetalle = async (partido) => {
            detalleLoading.value = true;
            detalleError.value = '';
            modalActivo.value = true;
            try {
                // Aquí podrías cargar detalles adicionales si los necesitas de otro endpoint
                partidoSeleccionado.value = partido; 
            } catch (error) {
                detalleError.value = "No se pudo cargar el detalle del partido.";
                partidoSeleccionado.value = partido;
            } finally {
                detalleLoading.value = false;
            }
        };

        const irAComponente = (idPartido) => {
            router.push({ name: 'sala_partidos', params: { id: idPartido } });
        };

        const irAComponente3 = (idPartido) => {
            router.push({ name: 'ganador_partido', params: { id: idPartido } });
        };

        // --------------------------------------------------------
        // HOOKS DEL CICLO DE VIDA (PERSISTENCIA)
        // --------------------------------------------------------

        onMounted(async () => {
            setBackground('#000000');
            
            // Cargar la pestaña 'espera' por defecto solo la primera vez que se monta
            if (partidosEnEspera.value.length === 0 && !textoBusqueda.value) {
                await cargarPartidos('espera', true); 
            }
            
            // Adjuntar el listener de scroll al contenedor de scroll
            await nextTick();
            if (scrollContainer.value) {
                scrollContainer.value.addEventListener('scroll', handleScroll);
            }
        });

        // 🔑 Guardar estado al salir (Desactivar por KeepAlive)
        onDeactivated(() => {
            setBackground('');
            
            // 1. Guardar la Pestaña Activa
            estadoGuardado.value.pestaña = pestañaActiva.value;
            
            // 2. Guardar la Posición de Scroll
            if (scrollContainer.value) {
                const currentScroll = scrollContainer.value.scrollTop;
                
                // Guardar la posición específica de la pestaña que se está visualizando
                if (pestañaActiva.value === 'espera') {
                    estadoGuardado.value.scrollPos.espera = currentScroll;
                } else {
                    estadoGuardado.value.scrollPos.finalizados = currentScroll;
                }
                // Quitar el listener de scroll
                scrollContainer.value.removeEventListener('scroll', handleScroll); 
            }
        });

        // 🔑 Restaurar estado al volver (Activar por KeepAlive)
        onActivated(async () => {
            setBackground('#000000');
            
            // 1. Restaurar la Pestaña Activa
            pestañaActiva.value = estadoGuardado.value.pestaña; 
            
            // Esperar a que el DOM se actualice para mostrar la pestaña correcta
            await nextTick();
            
            // 2. Restaurar el Scroll Listener y la Posición de Scroll
            if (scrollContainer.value) {
                // Restaurar scroll listener
                scrollContainer.value.addEventListener('scroll', handleScroll);
                
                // Obtener la posición de scroll guardada para la pestaña RESTAURADA
                const scrollPos = pestañaActiva.value === 'espera' 
                    ? estadoGuardado.value.scrollPos.espera
                    : estadoGuardado.value.scrollPos.finalizados;
                    
                // Aplicar la posición de scroll
                scrollContainer.value.scrollTop = scrollPos; 
            }
            
            // 3. Forzar recarga si la pestaña activa está vacía (o si hay búsqueda para actualizar)
            const partidosRef = pestañaActiva.value === 'espera' ? partidosEnEspera : partidosFinalizados;
            if (partidosRef.value.length === 0 || textoBusqueda.value) {
                cargarPartidos(pestañaActiva.value, true);
            }
        });


        onBeforeUnmount(() => {
            setBackground(''); 
            // Esto solo se ejecuta si el componente es destruido (no guardado por KeepAlive)
            if (scrollContainer.value) {
                scrollContainer.value.removeEventListener('scroll', handleScroll);
            }
        });

        return {
            pestañaActiva,
            textoBusqueda,
            partidosEnEspera,
            partidosFinalizados,
            partidosEnEsperaFiltrados,
            partidosFinalizadosFiltrados,
            modalActivo,
            partidoSeleccionado,
            detalleLoading,
            detalleError,
            formatearHoraColombia,
            verDetalle,
            irAComponente,
            irAComponente3,
            formatoPesos,
            
            // Referencia del contenedor y estados de paginación
            scrollContainer, 
            esperaPaginacion,
            finalizadosPaginacion,
            cambiarPestana,
        };
    },
};
</script>

<style scoped>
* {
  box-sizing: border-box;
}
.main-container {
    display: flex;
    flex-direction: column;
    height: 100vh; /* O la altura total de la vista */
}

.contenido-principal {
    flex-grow: 1; 
    overflow-y: auto; /* ¡CLAVE! Habilita el scroll */
    /* Puede que necesites un padding-top para compensar el header-fijo */
    padding-top: 20px; 
}

/* Estilos para los nuevos indicadores */
.scroll-status-container {
    text-align: center;
    padding: 20px 0;
    font-size: 1.1em;
    color: #999;
}

.loading-more {
    color: #4CAF50; 
}
.main-container {
  min-height: 100vh;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  color: white;
  background: #000000;
}
.header-fijo {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  background: linear-gradient(135deg, rgba(26, 26, 26, 0.95) 0%, rgba(0, 0, 0, 0.98) 100%);
  backdrop-filter: blur(20px);
  border-bottom: 1px solid rgba(255, 215, 0, 0.2);
  z-index: 100;
  padding: 12px 16px;
  box-shadow: 0 4px 30px rgba(0, 0, 0, 0.5);
}

.header-content {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}
.boton-volver-compacto {
  background: linear-gradient(135deg, #ffd700 0%, #ffed4e 100%);
  color: #0a0a0a;
  border: none;
  padding: 8px 16px;
  border-radius: 25px;
  font-weight: 600;
  font-size: 14px;
  display: flex;
  align-items: center;
  gap: 6px;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 2px 10px rgba(255, 215, 0, 0.3);
  white-space: nowrap;
}

.boton-volver-compacto:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.4);
}

.texto-volver {
  display: inline;
}
.buscador-compacto {
  position: relative;
  flex: 1;
  max-width: 300px;
}

.search-icon {
  position: absolute;
  left: 12px;
  top: 50%;
  transform: translateY(-50%);
  color: #ffd700;
  font-size: 14px;
  z-index: 2;
}

.input-buscar {
  width: 100%;
  padding: 10px 12px 10px 36px;
  background: rgba(42, 42, 42, 0.8);
  border: 1px solid rgba(255, 215, 0, 0.2);
  border-radius: 20px;
  color: white;
  font-size: 14px;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.input-buscar:focus {
  outline: none;
  border-color: #ffd700;
  background: rgba(42, 42, 42, 0.95);
  box-shadow: 0 0 0 2px rgba(255, 215, 0, 0.1);
}

.input-buscar::placeholder {
  color: #888888;
}

.pestanas-modernas {
  display: flex;
  background: rgba(42, 42, 42, 0.6);
  border-radius: 20px;
  padding: 4px;
  gap: 4px;
}

.pestaña-btn {
  background: transparent;
  color: #888888;
  border: none;
  padding: 8px 16px;
  border-radius: 16px;
  font-weight: 500;
  font-size: 13px;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  display: flex;
  align-items: center;
  gap: 6px;
  white-space: nowrap;
  position: relative;
}

.pestaña-btn.activa {
  background: linear-gradient(135deg, #ffd700 0%, #ffed4e 100%);
  color: #0a0a0a;
  font-weight: 600;
  box-shadow: 0 2px 8px rgba(255, 215, 0, 0.3);
}

.contador {
  background: rgba(0, 0, 0, 0.2);
  color: #ffd700;
  padding: 2px 6px;
  border-radius: 10px;
  font-size: 11px;
  font-weight: 600;
  min-width: 18px;
  height: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.pestaña-btn.activa .contador {
  background: rgba(0, 0, 0, 0.2);
  color: #0a0a0a;
}

.texto-pestaña {
  display: inline;
}
.contenido-principal {
  padding: 80px 20px 20px;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
}
.partidos-grid {
  display: grid;
  /* CORRECCIÓN: Ajuste de minmax para responsividad y evitar cards muy pequeñas */
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); 
  gap: 24px;
}

@media (min-width: 768px) {
  .partidos-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (min-width: 1200px) {
  .partidos-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}
.partido-card {
  background: linear-gradient(145deg, rgba(26, 26, 26, 0.95) 0%, rgba(0, 0, 0, 1) 70%, rgba(169, 140, 0, 0.7) 100%);
  border-radius: 16px;
  padding: 20px;
  transition: all 0.3s ease-in-out;
  border: 2px solid rgba(255, 217, 0, 0.299);
  position: relative;
  overflow: hidden;
  backdrop-filter: blur(10px);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6), 0 0 60px rgba(255, 215, 0, 0.2);
  transform-style: preserve-3d;
  
  /* CORRECCIÓN: Min/Max Width para consistencia de tamaño */
  width: 100%;
  max-width: 400px; 
  min-width: 250px;
  height: auto; 
  justify-self: center; /* Centrar la card dentro del grid */
}

.partido-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(135deg, #ffd700 0%, #ffed4e 100%);
  opacity: 0;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.partido-card:hover::before {
  opacity: 1;
}

.partido-card:hover {
  transform: translateY(-7px) rotateX(2deg) rotateY(-2deg);
  box-shadow: 0 15px 40px rgba(0, 0, 0, 0.8), 0 0 80px rgba(255, 215, 0, 0.4);
  border-color: rgba(255, 215, 0, 0.9);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.logo-partido {
  width: 50px;
  height: 50px;
  border-radius: 12px;
  object-fit: cover;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  border: 2px solid rgba(255, 217, 0, 0.808);
}

.logo-partido:hover {
  transform: scale(1.05);
  border-color: #ffd700;
  box-shadow: 0 4px 20px rgba(255, 215, 0, 0.3);
}

.estado-badge {
  padding: 6px 16px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.estado-badge.espera {
  background: linear-gradient(135deg, #ff6b35, #f7931e);
  color: #ffffff;
  box-shadow: 0 4px 15px rgba(255, 107, 53, 0.3);
}

.estado-badge.finalizado {
  background: linear-gradient(135deg, #ffd700 0%, #ffed4e 100%);
  color: #0a0a0a;
  box-shadow: 0 4px 20px rgba(255, 215, 0, 0.3);
}

.card-content {
  margin-bottom: 20px;
  text-align: center;
  color: rgb(226, 226, 226);
  font-family: Arial, Helvetica, sans-serif;
}

.partido-titulo {
  font-size: 18px;
  font-weight: 700;
  margin-bottom: 12px;
  line-height: 1.3;
  font-family: Georgia, 'Times New Roman', Times, serif;
  background: linear-gradient(180deg, #FAD64D 0%, #B8860B 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  color: #B8860B;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.6), 0 0 10px rgba(255, 215, 0, 0.2);
}

.partido-info {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.info-item {
  display: flex;
  align-items: center;
  gap: 10px;
  color: #f5f5f5;
  font-size: 14px;
  background: linear-gradient(135deg, rgba(212, 212, 212, 0.06), rgba(255, 215, 0, 0.08));
}

.info-item i {
  color: #ffd700;
  width: 16px;
  text-align: center;
}

.info-item.apuesta {
  margin-top: 4px;
  color: #fffefb;
}

.apuesta-valor {
  color: #ffd700;
  font-weight: 700;
  font-size: 16px;
}

.card-actions {
  display: flex;
  gap: 12px;
}

.btn-primary, .btn-secondary {
  flex: 1;
  padding: 12px 16px;
  border: none;
  border-radius: 12px;
  font-weight: 600;
  font-size: 14px;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  position: relative;
  overflow: hidden;
}

.btn-secondary {
  background: linear-gradient(135deg, #ffd700 0%, #ffed4e 100%);
  color: #0a0a0a;
  box-shadow: 0 4px 20px rgba(255, 215, 0, 0.3);
}

.btn-primary {
  background: rgba(255, 255, 255, 0.1);
  color: #ffd90094;
  border: 1px solid #ffd900a3;
  border-radius: 5px;
  padding: 10px 20px;
  text-decoration: none;
  display: inline-block;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.6);
  background: rgba(255, 215, 0, 0.15);
  border-color: #FFEE00;
}

.btn-secondary:hover {
  background: rgba(255, 255, 255, 0.2);
  transform: translateY(-2px);
}

.empty-state {
  text-align: center;
  padding: 60px 20px;
  color: #888888;
  background: rgba(42, 42, 42, 0.3);
  border-radius: 16px;
  border: 2px dashed rgba(255, 215, 0, 0.2);
  backdrop-filter: blur(10px);
}

.empty-state i {
  font-size: 64px;
  color: #ffd700;
  margin-bottom: 16px;
  opacity: 0.7;
}

.empty-state h3 {
  color: #ffffff;
  font-size: 24px;
  margin-bottom: 8px;
  font-weight: 600;
}

.empty-state p {
  font-size: 16px;
  opacity: 0.8;
}

.fade-in {
  animation: fadeIn 0.6s ease-out;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.hover-lift {
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.8);
  backdrop-filter: blur(10px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: 20px;
}

.modal-overlay-image {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.9);
  backdrop-filter: blur(20px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: 20px;
}

.modal-detalle {
  background: linear-gradient(135deg, #1a1a1a 0%, #0a0a0a 100%);
  border-radius: 16px;
  max-width: 600px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  border: 2px solid rgba(255, 215, 0, 0.2);
  box-shadow: 0 8px 32px rgba(255, 0, 0, 0.4);
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 24px;
  border-bottom: 1px solid rgba(255, 215, 0, 0.1);
}

.modal-title {
  color: #ffffff;
  font-size: 20px;
  font-weight: 700;
  display: flex;
  align-items: center;
  gap: 10px;
}

.modal-title i {
  color: #ffd700;
}

.modal-close-btn {
  background: rgba(255, 255, 255, 0.1);
  border: none;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  color: #ffffff;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-close-btn:hover {
  background: rgba(255, 69, 58, 0.2);
  color: #ff453a;
  transform: scale(1.1);
}

.modal-body {
  padding: 24px;
}

.loading-container {
  text-align: center;
  padding: 40px;
  color: #888888;
}

.loading-spinner {
  width: 40px;
  height: 40px;
  border: 3px solid rgba(255, 215, 0, 0.2);
  border-top: 3px solid #ffd700;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto 16px;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.error-container {
  text-align: center;
  padding: 40px;
  color: #ff453a;
}

.error-container i {
  font-size: 48px;
  margin-bottom: 16px;
}

.detalle-content {
  color: #ffffff;
}

.detalle-header {
  display: flex;
  align-items: center;
  gap: 20px;
  margin-bottom: 30px;
  padding: 20px;
  background: rgba(42, 42, 42, 0.5);
  border-radius: 12px;
  border: 1px solid rgba(255, 215, 0, 0.1);
}

/* CORRECCIÓN: Estilo del logo en el modal */
.detalle-logo {
  width: 80px;
  height: 80px;
  min-width: 80px; 
  border-radius: 16px;
  object-fit: cover;
  border: 2px solid #ffd700;
  box-shadow: 0 4px 20px rgba(255, 215, 0, 0.3);
}

.detalle-info-principal h3 {
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 8px;
  color: #ffffff;
}

.modalidad {
  color: #ffd700;
  font-weight: 600;
  font-size: 14px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.detalle-grid {
  display: grid;
  gap: 16px;
  margin-bottom: 30px;
}

.detalle-item {
  display: flex;
  align-items: flex-start;
  gap: 16px;
  padding: 16px;
  background: rgba(42, 42, 42, 0.3);
  border-radius: 12px;
  border-left: 4px solid #ffd700;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.detalle-item:hover {
  background: rgba(42, 42, 42, 0.5);
  transform: translateX(4px);
}

.item-icon {
  width: 40px;
  height: 40px;
  background: rgba(255, 215, 0, 0.1);
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #ffd700;
  font-size: 16px;
  flex-shrink: 0;
}

.item-icon.gold {
  background: linear-gradient(135deg, #ffd700 0%, #ffed4e 100%);
  color: #0a0a0a;
  box-shadow: 0 4px 20px rgba(255, 215, 0, 0.3);
}

.item-content {
  flex: 1;
}

.item-content label {
  display: block;
  font-size: 12px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  color: #ffd700;
  font-weight: 600;
  margin-bottom: 4px;
}

.item-content span {
  color: #ffffff;
  font-size: 14px;
  line-height: 1.4;
}

.apuesta-modal {
  color: #ffd700;
  font-weight: 700;
  font-size: 18px;
}

.modal-actions {
  text-align: center;
  display: flex;
  flex-direction: column; 
  gap: 20px; 
}

.btn-maps {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: linear-gradient(135deg, #ffd700 0%, #ffed4e 100%);
  color: #0a0a0a;
  padding: 14px 28px;
  border-radius: 50px;
  text-decoration: none;
  font-weight: 600;
  font-size: 14px;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 4px 20px rgba(255, 215, 0, 0.3);
  margin: 0 auto;
}

.btn-maps:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.4);
  text-decoration: none;
  color: #0a0a0a;
}

.no-ubicacion {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  color: #888888;
  font-size: 14px;
  padding: 16px;
  background: rgba(42, 42, 42, 0.3);
  border-radius: 12px;
  border: 1px dashed rgba(255, 215, 0, 0.2);
}

/* ESTILOS DE LA IMAGEN DE LA CANCHA CORREGIDOS */
.imagen-cancha-container {
    margin-top: 0px; 
    padding-top: 15px;
    border-top: 1px solid rgba(255, 215, 0, 0.1);
    display: flex;
    flex-direction: column;
    align-items: center;
    width: 100%;
}

.cancha-label {
    display: block;
    font-size: 14px;
    color: #ffd700;
    font-weight: 600;
    margin-bottom: 10px;
    text-align: left;
    width: 100%;
}

.imagen-cancha-modal {
    width: 100%; 
    max-width: 450px; 
    
    /* ALTURA FIJA Y ADAPTACIÓN CLAVE */
    height: 200px; /* Altura predefinida y constante */
    object-fit: cover; /* Recortar si es necesario para llenar el espacio */
    object-position: center; /* Centrar la imagen recortada */
    
    border-radius: 12px;
    border: 3px solid rgba(255, 215, 0, 0.5);
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.5);
    transition: all 0.3s ease;
}

.imagen-cancha-modal:hover {
    border-color: #ffd700;
    transform: scale(1.02);
    box-shadow: 0 8px 20px rgba(255, 215, 0, 0.3);
}

.modal-image-container {
  position: relative;
  max-width: 90%;
  max-height: 90%;
}

.modal-image {
  width: 100%;
  height: auto;
  border-radius: 16px;
  box-shadow: 0 8px 32px rgba(255, 0, 0, 0.4);
  border: 2px solid #ffd700;
}
@media (max-width: 768px) {
  .header-content {
    flex-wrap: wrap;
    gap: 12px;
  }
  
  .boton-volver-compacto {
    order: 1;
    flex: 0 0 auto;
  }
  
  .pestanas-modernas {
    order: 2;
    flex: 0 0 auto;
  }
  
  .buscador-compacto {
    order: 3;
    flex: 1 1 100%;
    max-width: none;
  }
  
  .texto-volver {
    display: none;
  }
  
  .texto-pestaña {
    display: none;
  }
  
  .contenido-principal {
    padding: 120px 16px 20px;
  }
  
  .partidos-grid {
    grid-template-columns: 1fr;
    gap: 16px;
  }
  
  .card-actions {
    flex-direction: column;
  }
  
  .modal-detalle {
    margin: 10px;
    max-height: calc(100vh - 20px);
  }
  
  .detalle-header {
    flex-direction: column;
    text-align: center;
  }
  
  .detalle-grid {
    gap: 12px;
  }
  
  .btn-maps {
      width: 100%;
      margin: 0;
  }

  .imagen-cancha-modal {
      max-width: none; 
  }
}

@media (max-width: 480px) {
  .boton-volver-compacto {
    padding: 8px 12px;
    font-size: 13px;
  }
  
  .pestaña-btn {
    padding: 8px 12px;
    font-size: 12px;
  }
  
  .input-buscar {
    padding: 8px 8px 8px 32px;
    font-size: 13px;
  }
  
  .partido-titulo {
    font-size: 16px;
  }
  
  .btn-primary, .btn-secondary {
    padding: 10px 12px;
    font-size: 13px;
  }
  
  .modal-header {
    padding: 20px 16px;
  }
  
  .modal-body {
    padding: 20px 16px;
  }
  
  .modal-title {
    font-size: 18px;
  }
  
  .header-fijo {
    padding: 8px 12px;
  }
  
  .contenido-principal {
    padding: 110px 12px 20px;
  }
}

@media (max-width: 380px) {
  .pestaña-btn {
    padding: 6px 8px;
    font-size: 11px;
  }
  
  .contador {
    font-size: 10px;
    min-width: 16px;
    height: 16px;
  }
  
  .boton-volver-compacto {
    padding: 6px 10px;
  }
}
::-webkit-scrollbar {
  width: 8px;
}

::-webkit-scrollbar-track {
  background: #2a2a2a;
  border-radius: 4px;
}

::-webkit-scrollbar-thumb {
  background: #ffd700;
  border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
  background: #b8860b;
}
.partido-card::after {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(135deg, rgba(255, 215, 0, 0.03) 0%, transparent 50%);
  pointer-events: none;
  border-radius: 16px;
}
</style>