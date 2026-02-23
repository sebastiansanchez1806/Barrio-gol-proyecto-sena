<template>
    <div class="negro">
        <div v-if="isLoading" class="loading-overlay">
            <div class="loading-spinner"></div>
            <p class="loading-text">Cargando datos del partido...</p>
        </div>
        <div v-else class="match-container">
            <div>
                <button @click="$router.go(-1)" class="boton-cerrar">x</button>
            </div>

            <div class="cotaa">
                <div class="creadorr">
                    <p class="CREATED">creador:</p>
                    <router-link :to="`/perfiles/${documento_creador}`" class="link-creador">
                        <div>
                            <img :src="urlLogoCreador() || 'ruta/a/imagen_por_defecto.png'" alt="Logo del creador" />
                            <div class="name-and-tag-wrapper"> 
                                <p class="creator-name-with-tag">{{ nombreCortoCreador }}</p>
                                <span v-if="esCreador" class="user-tag">tú</span>
                            </div>
                        </div>
                    </router-link>
                </div>

                <div @click.prevent="openInfoModal" class="info-icon" style="cursor: pointer; z-index: 10;">
                    <img src="../assets/imagenes/informacion.png" alt="Información" style="pointer-events: none;" />
                </div>
            </div>

            <h1 class="match-title">{{ nombre }}</h1>
            <div class="match-content">
                <div class="team">
                    <router-link :to="`/inspeccion_equipo/${teamA.id}`">
                        <img :src="urlLogoequipo() || 'https://i.pinimg.com/474x/ac/c1/ed/acc1ed7d818da815f19b33360cf45620.jpg'"
                            alt="Logo Equipo A" class="team-logo" />
                    </router-link>
                    <router-link :to="`/inspeccion_equipo/${teamA.id}`">
                        <div class="name-and-tag-wrapper"> 
                            <p class="team-name">{{ teamA.name }}</p>
                            <span v-if="esMiEquipoA" class="team-tag">tu equipo</span>
                        </div>
                    </router-link>
                </div>

                <div class="vs">VS</div>

                <div class="team">
                    <router-link v-if="teamB.id" :to="`/inspeccion_equipo/${teamB.id}`">
                        <img :src="urlLogoequipo1() || 'https://i.pinimg.com/474x/ac/c1/ed/acc1ed7d818da815f19b33360cf45620.jpg'"
                            alt="Logo Equipo B" class="team-logo" />
                    </router-link>
                    <img v-else :src="urlLogoequipo1() || 'https://i.pinimg.com/474x/ac/c1/ed/acc1ed7d818da815f19b33360cf45620.jpg'"
                        alt="Logo Equipo B" class="team-logo" />
                    
                    <router-link v-if="teamB.id" :to="`/inspeccion_equipo/${teamB.id}`">
                        <div class="name-and-tag-wrapper"> 
                            <p class="team-name">{{ teamB.name }}</p>
                            <span v-if="esMiEquipoB" class="team-tag">tu equipo</span>
                        </div>
                    </router-link>
                    <div v-else class="name-and-tag-wrapper"> 
                        <p class="team-name">{{ teamB.name }}</p>
                    </div>
                </div>
            </div>

            <div class="scoreboard" v-if="se_muestra_o_no && teamB.id !== null">
                <div class="team-score">
                    <div>
                        <p class="score-team-name">{{ teamA.name }}</p>
                        <div class="score-buttons">
                            <button class="score-btn" @click="adjustScore('A', 1)">+</button>
                            <p class="score">{{ teamA.score }}</p>
                            <button class="score-btn" @click="adjustScore('A', -1)">-</button>
                        </div>
                    </div>
                </div>
                <div class="team-score">
                    <div>
                        <p class="score-team-name">{{ teamB.name }}</p>
                        <div class="score-buttons">
                            <button class="score-btn" @click="adjustScore('B', 1)">+</button>
                            <p class="score">{{ teamB.score }}</p>
                            <button class="score-btn" @click="adjustScore('B', -1)">-</button>
                        </div>
                    </div>
                </div>
            </div>

            <div class="match-actions">
                <div v-if="se_muestra_o_no">
                    <div v-if="teamA.id !== null && teamB.id !== null">
                        <button class="finish-button" @click="showEndConfirmation">
                            Finalizar Partido
                        </button>
                    </div>
                    <div v-else>
                        <p class="no_es">Esperando rival para registrar el marcador.</p>
                    </div>
                </div>

                <div v-else-if="estado_partido === 'finalizado'">
                    <p class="no_es">Partido ya finalizado, no es posible que puedas cambiar el resultado.</p>
                </div>

                <div v-else>
                    <p class="no_es" v-if="esLiderParticipante">
                        Debes esperar a que el creador del torneo registre el resultado. Como líder de **{{ nombreEquipoUsuario }}**, puedes cancelar el enfrentamiento, teniendo en cuenta sus consecuencias.
                    </p>
                    <p class="no_es" v-else>
                        Debes esperar a que se juegue el partido o a que el creador registre el resultado. Solo el creador o el líder de cualquiera de los equipos puede cancelar el enfrentamiento.
                    </p>

                    <div v-if="canCancelMatchWithoutOpponent">
                        <button class="cancelar_suave" @click="cancelarPartidoSinSancion">Cancelar Partido (Sin Competidor)</button>
                    </div>

                    <div v-if="canCancelMatchWithPenalty">
                        <button class="cancelar_fuerte" @click="cancelarPartidoConSancion">Cancelar Enfrentamiento (Con Sanción)</button>
                    </div>
                </div>
            </div>

        </div>
    </div>

    <div v-show="showInfoModal" class="modal-overlay" @click.self="cerrarModal" style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.8); z-index: 9999; display: flex; align-items: center; justify-content: center;">
        <div class="modal-content" style="position: relative; z-index: 10000; max-width: 90%; max-height: 90%; overflow-y: auto;">
            <button @click="cerrarModal" style="position: absolute; top: 10px; right: 10px; background: red; color: white; border: none; border-radius: 50%; width: 30px; height: 30px; cursor: pointer; z-index: 10001;">
                ×
            </button>

            <div class="modal-header">
                <div class="logo-container">
                    <img v-if="datosPartido.logomatch" :src="'http://127.0.0.1:8000/' + datosPartido.logomatch" class="logo-img" alt="Logo" />
                </div>
                <h2 class="titulo-modal">{{ nombre }}</h2>
                <div class="header-divider"></div>
            </div>

            <div class="modal-info">
                <div class="info-grid">

                    <div class="info-item">
                        <div class="info-icon">🆔</div>
                        <div class="info-content">
                            <span class="info-label">Id</span>
                            <span class="info-value">{{ datosPartido.id_Partido}}</span>
                        </div>
                    </div>
                    <div class="info-item">
                        <div class="info-icon">⏰</div>
                        <div class="info-content">
                            <span class="info-label">Hora</span>
                            <span class="info-value">{{ horaFormateada }}</span>
                        </div>
                    </div>

                    <div class="info-item">
                        <div class="info-icon">📅</div>
                        <div class="info-content">
                            <span class="info-label">Día</span>
                            <span class="info-value">{{ datosPartido.dia }}</span>
                        </div>
                    </div>

                    <div class="info-item">
                        <div class="info-icon">💰</div>
                        <div class="info-content">
                            <span class="info-label">Apuesta</span>
                            <span class="info-value">${{ datosPartido.apuesta }}</span>
                        </div>
                    </div>

                    <div class="info-item">
                        <div class="info-icon">🗺️</div>
                        <div class="info-content">
                            <span class="info-label">Lugar</span>
                            <span class="info-value">
                                {{ datosPartido.lugar && datosPartido.lugar.length > 10 ? datosPartido.lugar.slice(0, 10) + '...' : datosPartido.lugar }}
                            </span>
                        </div>
                    </div>

          <div class="info-item full-width">
    <div class="info-icon">📍</div>
    <div class="info-content">
        <span class="info-label">Ubicación</span>
        <span class="info-value">{{ datosPartido.ubicacion }}</span>
        
        <a 
            :href="`https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(datosPartido.ubicacion)}`"
            target="_blank"
            class="boton-maps"
            title="Ver ubicación en Google Maps"
        >
            <span class="maps-icon">🗺️</span>
            Ver en Google Maps
        </a>
    </div>
</div>

                    <div class="info-item">
                        <div class="info-icon">⚽</div>
                        <div class="info-content">
                            <span class="info-label">Tipo de fútbol</span>
                            <span class="info-value">{{ datosPartido.tipo_futbol }}</span>
                        </div>
                    </div>

                    <div class="info-item full-width">
                        <div class="info-icon">📋</div>
                        <div class="info-content">
                            <span class="info-label">Reglas</span>
                            <span class="info-value">{{ datosPartido.reglas }}</span>
                        </div>
                    </div>

                    <div class="info-item full-width">
                        <div class="info-icon">🚶</div>
                        <div class="info-content">
                            <span class="info-label">Cómo llegar</span>
                            <span class="info-value">{{ datosPartido.como_llegar }}</span>
                        </div>
                    </div>

                    <div v-if="datosPartido.imagen_cancha" class="info-item full-width cancha-section">
                        <div class="cancha-header">
                            <div class="cancha-icon">🏟️</div>
                            <h3 class="cancha-title">Cancha</h3>
                        </div>
                        <div class="cancha-container">
                            <img 
                                :src="'http://127.0.0.1:8000/' + datosPartido.imagen_cancha" 
                                class="cancha-img" 
                                alt="Cancha" 
                                @click="ampliarImagenCancha"
                            />
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Modal para ampliar imagen de cancha -->
    <div v-show="imagenCanchaAmpliada" class="imagen-ampliada-overlay" @click="cerrarImagenAmpliada">
        <div class="imagen-ampliada-container" @click.stop>
            <button @click="cerrarImagenAmpliada" class="btn-cerrar-imagen">×</button>
            <img 
                :src="'http://127.0.0.1:8000/' + datosPartido.imagen_cancha" 
                class="imagen-ampliada" 
                alt="Cancha ampliada"
            />
        </div>
    </div>
</template>

<script>
import Headerapp from '../layout/Headerapp.vue';
import axios from 'axios';
import { useUsuarios } from '@/stores/usuario';
import Swal from 'sweetalert2'; 

export default {
    components: {
        Headerapp,
    },
    data() {
        return {
            isLoading: true, 
            showInfoModal: false,
            imagenCanchaAmpliada: false,
            datosPartido: {}, 
            estado_partido: "",
            nombreCreador: "Cargando...",
            logoCreador: "",
            nombre: "Cargando...",
            teamA: {
                name: "Cargando...",
                logo: "",
                score: 0,
                id: null,
            },
            teamB: {
                name: "Cargando...",
                logo: "",
                score: 0,
                id: null,
            },
            documento_creador: "", 
            initialCheckDone: false,
        };
    },
    async mounted() {
        await this.fetchMatchData();
        const usuariosStore = useUsuarios();
        const usuario = usuariosStore.usuario;

        if (this.estado_partido !== 'finalizado' && !this.usuarioTieneAccesoAlPartido()) {
            this.showNoAccessSwalAndRedirect();
            return;
        }

        const userIsCreator = usuario && usuario.documento === this.documento_creador;
        if (userIsCreator && this.teamB.id === null && this.estado_partido !== 'finalizado') {
            this.showNoOpponentSwalAndRedirect();
        }
    },
    computed: {
        horaFormateada() {
            const hora = this.datosPartido.hora;
            const dia = this.datosPartido.dia;

            if (!hora || !dia) {
                return 'No especificado';
            }

            const today = new Date().toISOString().slice(0, 10);
            const dateTimeString = `${today}T${hora}`;

            try {
                const date = new Date(dateTimeString);

                if (isNaN(date)) {
                    const [h, m] = hora.split(':');
                    let hourInt = parseInt(h);
                    let period = hourInt >= 12 ? 'PM' : 'AM';
                    hourInt = hourInt % 12;
                    hourInt = hourInt ? hourInt : 12;
                    return `${hourInt}:${m} ${period}`;
                }

                const options = {
                    hour: 'numeric',
                    minute: '2-digit',
                    hour12: true,
                    timeZone: 'America/Bogota',
                };

                return date.toLocaleTimeString('es-CO', options);

            } catch (error) {
                console.error("Error al formatear la hora:", error);
                return hora;
            }
        },
        esLiderParticipante() {
            const usuariosStore = useUsuarios();
            const usuario = usuariosStore.usuario;

            if (!usuario || !usuario.esLider || this.estado_partido === 'finalizado' || this.se_muestra_o_no) {
                return false;
            }

            const isParticipant = (this.teamA.id !== null && usuario.equipo_tiene === this.teamA.id) || 
                                  (this.teamB.id !== null && usuario.equipo_tiene === this.teamB.id);

            return isParticipant;
        },
        nombreEquipoUsuario() {
            const usuariosStore = useUsuarios();
            const idEquipo = usuariosStore.usuario.equipo_tiene;
            
            if (idEquipo === this.teamA.id) {
                return this.teamA.name;
            }
            if (idEquipo === this.teamB.id) {
                return this.teamB.name;
            }
            return 'tu equipo';
        },
        nombreCortoCreador() {
            if (!this.nombreCreador || this.nombreCreador === "Cargando...") {
                return this.nombreCreador;
            }
            
            const partes = this.nombreCreador.trim().split(/\s+/);
            
            if (partes.length <= 1) {
                return this.nombreCreador;
            }
            
            return partes[0] + '...';
        },
        esCreador() {
            const usuariosStore = useUsuarios();
            return usuariosStore.usuario.documento === this.documento_creador;
        },
        esMiEquipoA() {
            const usuariosStore = useUsuarios();
            return usuariosStore.usuario.equipo_tiene !== 0 && usuariosStore.usuario.equipo_tiene === this.teamA.id;
        },
        esMiEquipoB() {
            const usuariosStore = useUsuarios();
            return usuariosStore.usuario.equipo_tiene !== 0 && usuariosStore.usuario.equipo_tiene === this.teamB.id;
        },
        canCancelMatchWithoutOpponent() {
            const usuariosStore = useUsuarios();
            const usuario = usuariosStore.usuario;

            if (!usuario || !usuario.equipo_tiene || !usuario.esLider || this.estado_partido === 'finalizado') {
                return false;
            }

            const userIsLeaderOfParticipatingTeam = 
                (this.teamA.id !== null && usuario.equipo_tiene === this.teamA.id) || 
                (this.teamB.id !== null && usuario.equipo_tiene === this.teamB.id);

            return userIsLeaderOfParticipatingTeam && this.teamA.id !== null && this.teamB.id === null;
        },
        canCancelMatchWithPenalty() {
            const usuariosStore = useUsuarios();
            const usuario = usuariosStore.usuario;

            if (!usuario || !usuario.equipo_tiene || !usuario.esLider || this.estado_partido === 'finalizado') {
                return false;
            }
            const userIsLeaderOfParticipatingTeam = 
                (this.teamA.id !== null && usuario.equipo_tiene === this.teamA.id) || 
                (this.teamB.id !== null && usuario.equipo_tiene === this.teamB.id);

            return userIsLeaderOfParticipatingTeam && this.teamA.id !== null && this.teamB.id !== null;
        },
        se_muestra_o_no() {
            const usuariosStore = useUsuarios();
            if (
                !usuariosStore.usuario ||
                !usuariosStore.usuario.documento ||
                !this.documento_creador ||
                this.estado_partido === 'finalizado'
            ) {
                return false;
            }
            return usuariosStore.usuario.documento === this.documento_creador;
        }
    },
    methods: {
        ampliarImagenCancha() {
            this.imagenCanchaAmpliada = true;
        },
        cerrarImagenAmpliada() {
            this.imagenCanchaAmpliada = false;
        },
        usuarioTieneAccesoAlPartido() {
            const usuariosStore = useUsuarios();
            const usuario = usuariosStore.usuario;

            if (!usuario) return false;

            if (usuario.documento === this.documento_creador) return true;

            const idEquipoUsuario = usuario.equipo_tiene;
            const isTeamMember = (idEquipoUsuario !== 0 && idEquipoUsuario === this.teamA.id) || 
                                (idEquipoUsuario !== 0 && idEquipoUsuario === this.teamB.id);
            
            return isTeamMember;
        },
        async showNoAccessSwalAndRedirect() {
            await Swal.fire({
                title: 'Acceso Restringido 🛡️',
                html: `<p style="color: #FFFFFF;">
                    Tu equipo no pertenece a este enfrentamiento.
                </p>
                <p style="font-size: 0.9em; margin-top: 10px; color: #FFD700;">
                    Espera a que se den los resultados y podrás **ver el partido en historial de partidos**.
                </p>`,
                icon: 'info',
                showConfirmButton: true,
                confirmButtonText: 'Volver',
                allowOutsideClick: false, 
                allowEscapeKey: false,
                background: '#1c1c1c',
                color: '#FFFFFF',
                buttonsStyling: false,
                customClass: {
                    confirmButton: 'btn-volver', 
                    popup: 'swal-no-opponent-popup'
                }
            });
            this.$router.go(-1); 
        },
        openInfoModal(event) {
            if (event) {
                event.preventDefault();
                event.stopPropagation();
            }
            this.showInfoModal = true;
        },
        async showNoOpponentSwalAndRedirect() {
            const usuariosStore = useUsuarios();
            const usuario = usuariosStore.usuario;
            
            // Solo mostrar el mensaje si el usuario NO es parte de ningún equipo participante
            const isPartOfMatch = (this.teamA.id !== null && usuario.equipo_tiene === this.teamA.id);
            
            if (!isPartOfMatch) {
                const result = await Swal.fire({
                    title: '¡Aún No Hay Competidores! 🛑',
                    html: `<div style="font-size: 50px; margin-bottom: 10px; color: #FFD700;">🥅</div>
                            <p style="color: #FFFFFF; font-weight: bold;">
                                El partido no puede comenzar sin un rival en la cancha.
                            </p>
                            <p style="font-size: 0.9em; margin-top: 10px; color: #FFFFFF99;">
                                Vuelve atrás para esperar o modificar el enfrentamiento.
                            </p>`,
                    icon: 'warning',
                    showConfirmButton: true,
                    confirmButtonText: 'Volver',
                    allowOutsideClick: false, 
                    allowEscapeKey: false,
                    background: '#1c1c1c',
                    color: '#FFFFFF',
                    buttonsStyling: false,
                    customClass: {
                        confirmButton: 'btn-volver', 
                        popup: 'swal-no-opponent-popup'
                    }
                });
                if (result.isConfirmed || result.dismiss) {
                    this.$router.go(-1);
                }
            }
        },
        cancelarPartidoConSancion() {
            const usuariosStore = useUsuarios();
            const id_equipo = usuariosStore.usuario.equipo_tiene;
            const id_partido = this.$route.params.id;

            if (!id_equipo) {
                Swal.fire({
                    title: 'Error',
                    text: 'No tienes un equipo asignado para cancelar el partido.',
                    icon: 'error',
                    background: '#000',
                    color: '#fff',
                    buttonsStyling: false,
                    customClass: { popup: 'custom-popup-error' }
                });
                return;
            }

            Swal.fire({
                title: '¡Advertencia de Sanción!',
                html: `⚠️ Si cancelas el enfrentamiento, se considerará **derrota por inasistencia** y tu equipo perderá **1-0**. <br><br> ¿Estás seguro de continuar?`,
                icon: 'warning',
                showCancelButton: true,
                confirmButtonText: 'Sí, cancelar (con sanción)',
                cancelButtonText: 'No, no cancelar',
                reverseButtons: true,
                background: '#000000',
                color: '#FFFFFF',
                buttonsStyling: false,
                customClass: {
                    confirmButton: 'btn-eliminar',
                    cancelButton: 'btn-cancelar',
                    popup: 'custom-popup-danger'
                }
            }).then((result) => {
                if (result.isConfirmed) {
                    axios.post(`http://localhost:8000/cancelar_partido/${id_partido}/${id_equipo}`)
                        .then(response => {
                            Swal.fire({
                                title: 'Enfrentamiento Cancelado',
                                text: response.data.mensaje || "El partido ha sido cancelado. Se aplicará la sanción por inasistencia.",
                                icon: 'success',
                                background: '#000',
                                color: '#fff',
                                buttonsStyling: false,
                                customClass: { popup: 'swall_resultado_partido' }
                            });
                            this.$router.push('/partidos_creados'); 
                        })
                        .catch(error => {
                            console.error("Error al cancelar el partido con sanción:", error);
                            Swal.fire({
                                title: 'Error',
                                text: 'Ocurrió un error al intentar cancelar el partido con sanción. Inténtalo de nuevo.',
                                icon: 'error',
                                background: '#000',
                                color: '#fff',
                                buttonsStyling: false,
                                customClass: { popup: 'custom-popup-error' }
                            });
                        });
                } else {
                    Swal.fire({
                        title: 'Operación Anulada',
                        text: 'El partido no fue cancelado.',
                        icon: 'info',
                        background: '#000',
                        color: '#fff',
                        buttonsStyling: false,
                        customClass: { popup: 'swall_resultado_partido' }
                    });
                }
            });
        },
        cancelarPartidoSinSancion() {
            const idPartido = this.$route.params.id;
            Swal.fire({
                title: '¿Cancelar partido?',
                text: 'Como no hay competidores registrados, el partido será eliminado sin sanciones.',
                icon: 'info',
                showCancelButton: true,
                confirmButtonText: 'Sí, cancelar partido',
                cancelButtonText: 'No, mantener',
                reverseButtons: true,
                background: '#000000',
                color: '#FFFFFF',
                buttonsStyling: false,
                customClass: {
                    confirmButton: 'btn-eliminar', 
                    cancelButton: 'btn-cancelar',
                    popup: 'swall_resultado_partido'
                }
            }).then((result) => {
                if (result.isConfirmed) {
                    axios
                        .delete(`http://localhost:8000/partidos/${idPartido}`) 
                        .then((response) => {
                            Swal.fire({
                                title: 'Partido Cancelado',
                                text: response.data.mensaje || 'El partido ha sido cancelado exitosamente.',
                                icon: 'success',
                                background: '#000',
                                color: '#fff',
                                buttonsStyling: false,
                                customClass: { popup: 'swall_resultado_partido' }
                            });
                            this.$router.push('/partidos_creados');
                        })
                        .catch((error) => {
                            console.error("Error al cancelar el partido sin sanción:", error);
                            Swal.fire({
                                title: 'Error',
                                text: 'Ocurrió un error al intentar cancelar el partido.',
                                icon: 'error',
                                background: '#000',
                                color: '#fff',
                                buttonsStyling: false,
                                customClass: { popup: 'custom-popup-error' }
                            });
                        });
                } else {
                    Swal.fire({
                        title: 'Operación Cancelada',
                        text: 'El partido no fue cancelado.',
                        icon: 'info',
                        background: '#000',
                        color: '#fff',
                        buttonsStyling: false,
                        customClass: { popup: 'swall_resultado_partido' }
                    });
                }
            });
        },
        async fetchMatchData() {
            this.isLoading = true;
            try {
                const partidoId = this.$route.params.id;
                const response = await axios.get(`http://localhost:8000/partido/${partidoId}`);
                const partido = response.data;

                this.nombre = partido.name;
                this.documento_creador = partido.creador.documento;
                this.nombreCreador = partido.creador.nombre;
                this.logoCreador = partido.creador.imagen;
                this.estado_partido = partido.estado_partido;

                this.datosPartido = {
                    id_Partido: partido.id_Partido || 'No especificado',
                    apuesta: partido.apuesta || '0',
                    ubicacion: partido.ubicacionpartido || 'No especificada',
                    logomatch: partido.logomatch || '',
                    imagen_cancha: partido.imagen_cancha || '',
                    tipo_futbol: partido.tipo_futbol || 'No especificado',
                    reglas: partido.reglas || 'No especificadas',
                    lugar: partido.lugar || 'No especificado',
                    como_llegar: partido.como_llegar || 'No especificado',
                    hora: partido.hora || 'No especificado',
                    dia: partido.dia || 'No especificado',
                };
                this.infoPartido = this.datosPartido; 
                await this.fetchTeamData(partido.equipo_local, 'A');

                if (partido.equipo_visitante) {
                    await this.fetchTeamData(partido.equipo_visitante, 'B');
                } else {
                    this.teamB.name = "sin competidor";
                    this.teamB.logo = "NO_TEAM_LOGO_DEFAULT";
                    this.teamB.score = 0;
                    this.teamB.id = null;
                }
            } catch (error) {
                console.error("Error al obtener datos del partido:", error);
            } finally {
                this.isLoading = false; 
            }
        },
        async fetchTeamData(teamId, team) {
            try {
                const response = await axios.get(`http://localhost:8000/equipos_traer/${teamId}`);
                const teamData = response.data;

                if (team === 'A') {
                    this.teamA.name = teamData.nombreteam;
                    this.teamA.logo = teamData.logoTeam;
                    this.teamA.id = teamData.Id_team;
                } else {
                    this.teamB.name = teamData.nombreteam;
                    this.teamB.logo = teamData.logoTeam;
                    this.teamB.id = teamData.Id_team;
                }
            } catch (error) {
                console.error(`Error al obtener datos del equipo ${teamId}:`, error);
            }
        },
        adjustScore(team, increment) {
            let teamRef = team === "A" ? this.teamA : this.teamB;
            const teamName = teamRef.name;

            if (increment > 0) {
                Swal.fire({
                    title: '¡Gol!',
                    html: `¿Confirmas que **${teamName}** ha anotado un gol? ⚽`,
                    icon: 'success',
                    showCancelButton: true,
                    confirmButtonText: '¡Gol Anotado!',
                    cancelButtonText: 'Cancelar',
                    reverseButtons: true,
                    background: '#1c1c1c', 
                    color: '#FFFFFF',
                    confirmButtonColor: '#FFD700', 
                    cancelButtonColor: '#555555', 
                    customClass: {
                        popup: 'swall_resultado_partido goal-popup', 
                        title: 'goal-title',
                        htmlContainer: 'goal-html',
                    }
                }).then((result) => {
                    if (result.isConfirmed) {
                        teamRef.score += increment;

                        Swal.fire({
                            title: '¡GOLLLL! ⚽💥', 
                            html: `
                                <div style="font-size: 65px; color: #E74C3C; margin-bottom: 10px; animation: pulse 0.6s infinite;">🔥</div>
                                <p style="margin: 0; color: #FFFFFF; font-weight: bold; font-size: 1.4em;">
                                    ${teamName} anota un gol.
                                </p>
                                <p style="margin-top: 5px; color: #FFD700; font-size: 1.1em;">
                                    ¡Se acerca a la victoria!
                                </p>
                            `,
                            timer: 3500, 
                            showConfirmButton: false,
                            showCloseButton: true,
                            background: '#1a1a1a', 
                            color: '#FFFFFF', 
                            backdrop: 'rgba(0,0,0,0.7)',
                            allowOutsideClick: true, 
                            customClass: {
                                popup: 'swal-epico-popup'
                            }
                        });
                    }
                });
            } else if (increment < 0) {
                if (teamRef.score <= 0) {
                    Swal.fire({
                        title: 'Error',
                        text: `${teamName} ya tiene 0 goles. No se puede restar.`,
                        icon: 'error',
                        background: '#440000', 
                        color: '#FFFFFF',
                        confirmButtonColor: '#D32F2F', 
                        customClass: { popup: 'swall_resultado_partido error-popup' }
                    });
                    return;
                }
                Swal.fire({
                    title: 'Quitar Gol',
                    html: `¿Estás seguro de quitarle un gol a **${teamName}**? ❌`,
                    icon: 'warning',
                    showCancelButton: true,
                    confirmButtonText: 'Sí, quitar',
                    cancelButtonText: 'No, dejar',
                    reverseButtons: true,
                    background: '#330000', 
                    color: '#FFFFFF',
                    confirmButtonColor: '#F44336', 
                    cancelButtonColor: '#555555', 
                    customClass: {
                        popup: 'swall_resultado_partido minus-popup', 
                        title: 'minus-title',
                        htmlContainer: 'minus-html',
                    }
                }).then((result) => {
                    if (result.isConfirmed) {
                        teamRef.score = Math.max(0, teamRef.score + increment);

                        Swal.fire({
                            title: 'Gol Descontado',
                            text: `${teamName} ha perdido un gol.`,
                            icon: 'info',
                            timer: 1500,
                            showConfirmButton: false,
                            showCloseButton: true, 
                            background: '#4d0000',
                            color: '#FFFFFF',
                            allowOutsideClick: true, 
                            customClass: { popup: 'swall_resultado_partido minus-confirmation-popup' }
                        });
                    }
                });
            }
        },
        urlLogoequipo() {
            return this.teamA.logo ? `http://127.0.0.1:8000/${this.teamA.logo}` : '';
        },
        urlLogoequipo1() {
            if (this.teamB.logo === 'NO_TEAM_LOGO_DEFAULT') {
                return '';
            }
            return this.teamB.logo ? `http://127.0.0.1:8000/${this.teamB.logo}` : '';
        },
        urlLogoCreador() {
            return this.logoCreador ? `http://127.0.0.1:8000/${this.logoCreador}` : '';
        },
        async finalizeMatch() {
            const partidoId = this.$route.params.id;
            try {
                await axios.post(`http://localhost:8000/actualizar_goles/${partidoId}`, {
                    goles_local: this.teamA.score,
                    goles_visitante: this.teamB.score,
                });
                const result = await Swal.fire({
                    title: '¡Partido Finalizado!',
                    html: `El resultado final es:<br> **${this.teamA.name} ${this.teamA.score} - ${this.teamB.score} ${this.teamB.name}**.<br> Redirigiendo...`,
                    icon: 'success', 
                    showConfirmButton: true,
                    confirmButtonText: 'Ver Ganador', 
                    showCloseButton: true,
                    background: '#1c1c1c',
                    color: '#FFFFFF',
                    allowOutsideClick: false, 
                    customClass: { popup: 'swall_resultado_partido swal-finish-popup' }
                });
                if (result.isConfirmed || result.dismiss) {
                    this.$router.push({
                        path: `/ganador_partido/${partidoId}`, 
                        query: { from: 'finalizar_partido' } 
                    });
                }
            } catch (error) {
                console.error("Error al actualizar los goles:", error);
                Swal.fire({
                    title: 'Error de Servidor',
                    text: 'Hubo un error al intentar finalizar el partido y actualizar los goles.',
                    icon: 'error',
                    background: '#440000', 
                    color: '#FFFFFF',
                    customClass: { popup: 'swall_resultado_partido error-popup' }
                });
            }
        },
        cerrarModal(event) {
            if (event) {
                event.preventDefault();
                event.stopPropagation();
            }
            this.showInfoModal = false;
        },
        showEndConfirmation() {
            Swal.fire({
                title: '⚠️ ¡Advertencia! ⚠️',
                text: '¿Estás seguro de terminar el partido? No hay vuelta atrás. Esto actualizará el resultado y pasará a la pantalla de ganador.',
                icon: 'warning',
                showCancelButton: true,
                confirmButtonText: 'Sí, finalizar',
                cancelButtonText: 'Cancelar',
                reverseButtons: true,
                background: '#1c1c1c',
                color: '#FFFFFF',
                buttonsStyling: false,
                customClass: {
                    confirmButton: 'swal-confirm-finish', 
                    cancelButton: 'swal-cancel-finish', 
                    popup: 'swall_resultado_partido swal-finish-popup' 
                }
            }).then((result) => {
                if (result.isConfirmed) {
                    this.finalizeMatch();
                }
            });
        },
    },
};
</script>

<style scoped>
/* ========== AJUSTE DEL TAG "TÚ" Y "TU EQUIPO" ========== */
.name-and-tag-wrapper {
  position: relative;
  display: inline-block;
  padding-top: 18px;
}

.user-tag, .team-tag {
  position: absolute;
  top: -2px;
  left: 50%;
  transform: translateX(-50%);
  font-size: 0.7em;
  font-weight: bold;
  padding: 2px 8px;
  border-radius: 6px;
  white-space: nowrap;
  z-index: 10;
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.3);
}

.user-tag {
  background: linear-gradient(45deg, #FFD700, #FFA500);
  color: #333;
  border: 1px solid #FFC107;
}

.team-tag {
  background: linear-gradient(45deg, #FFD700, #FFA500);
  color: #333;
  border: 1px solid #FFC107;
}

.name-and-tag-wrapper .creator-name-with-tag,
.name-and-tag-wrapper .team-name {
  margin-top: 0;
  margin-bottom: 0;
}

/* ========== SPINNER DE CARGA ========== */
.loading-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.95);
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  z-index: 10000;
}

.loading-spinner {
  width: 60px;
  height: 60px;
  border: 8px solid #333;
  border-top-color: #FFD700;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 20px;
}

.loading-text {
  color: #FFFFFF;
  font-size: 1.1em;
  font-weight: bold;
  font-family: Arial, sans-serif;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

/* ========== CONTENEDOR PRINCIPAL ========== */
.match-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
  text-align: center;
  padding: 20px;
  font-family: "Poppins", sans-serif;
  position: relative;
  border-radius: 20px;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
  min-width: 900px;
  max-width: 900px;
  margin: 100px auto 30px;
  border: 5px solid #ffffff;
  overflow: hidden;
  z-index: 1;
  box-shadow: rgb(255, 255, 255) 0 0 40px;
  transition: opacity 0.5s ease;
}

.match-container::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-image: url("https://st5.depositphotos.com/11450098/66357/i/450/depositphotos_663570442-stock-photo-black-white-classic-photo-football.jpg");
  background-repeat: no-repeat;
  background-size: cover;
  filter: blur(2px);
  z-index: -1;
}

/* ========== BOTÓN CERRAR ========== */
.boton-cerrar {
  position: absolute;
  top: 10px;
  right: 10px;
  background-color: #f44336;
  color: white;
  border: none;
  border-radius: 50%;
  width: 32px;
  height: 32px;
  font-weight: bold;
  cursor: pointer;
  box-shadow: 0 2px 5px rgba(0,0,0,0.2);
  transition: background 0.3s;
  z-index: 100;
}

.boton-cerrar:hover {
  background-color: #d32f2f;
}

/* ========== SECCIÓN DEL CREADOR ========== */
.cotaa {
  display: flex;
  width: 100%;
  justify-content: space-between;
  align-items: center;
  padding: 0 10px;
  gap: 10px;
}

.creadorr {
  background-color: #000000;
  padding: 10px;
  display: inline-flex;
  align-items: center;
  gap: 10px;
  font-family: 'Orbitron', sans-serif;
  font-size: 14px;
  color: #ccc;
  border-left: 4px solid gold;
  padding-left: 10px;
  width: auto;
}

.creadorr p {
  margin: 0;
  font-weight: 600;
}

.creadorr div {
  display: flex;
  align-items: center;
  gap: 10px;
}

.creadorr img {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid gold;
  box-shadow: 0 0 8px rgba(255, 215, 0, 0.3);
}

.CREATED {
  color: white;
  font-size: 0.9em;
}

.link-creador {
  text-decoration: none;
  color: rgb(242, 185, 52);
  font-weight: 500;
  transition: color 0.3s ease, transform 0.3s ease;
}

.link-creador:hover {
  color: rgb(255, 255, 255);
  transform: scale(1.1);
  cursor: pointer;
}

/* ========== ÍCONO DE INFORMACIÓN ========== */
.info-icon {
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.2);
  transition: background-color 0.3s, transform 0.2s;
}

.info-icon img {
  width: 100%;
  height: 100%;
}

.info-icon:hover {
  background-color: #d9d9d9;
  transform: scale(1.1);
}

/* ========== TÍTULO DEL PARTIDO ========== */
.match-title {
  font-size: 2rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.2em;
  text-align: center;
  margin: 0;
  padding: 16px 0;
  color: #D4AF37;
  text-shadow: 
    1px 1px 2px rgba(0, 0, 0, 0.8),
    2px 2px 4px rgba(0, 0, 0, 0.5);
  font-family: 'Georgia', 'Times New Roman', serif;
  transition: all 0.3s ease;
}

.match-title:hover {
  color: #FFD700;
  text-shadow: 
    1px 1px 2px rgba(0, 0, 0, 0.9),
    0 0 8px rgba(212, 175, 55, 0.3);
}

/* ========== CONTENIDO DEL PARTIDO - LAYOUT NUEVO ========== */
.match-content {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 30px;
  width: 100%;
  padding: 20px 0;
}

.team {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 15px;
  flex: 1;
  max-width: 250px;
}

.team-logo {
  width: 160px;
  height: 160px;
  object-fit: cover;
  border-radius: 50%;
  border: solid rgb(0, 0, 0);
  box-shadow: 0 0 40px rgb(255, 238, 0);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  cursor: pointer;
}

.team-logo:hover {
  transform: scale(1.1);
  box-shadow: 0 0 50px rgb(255, 238, 0), 0 0 70px rgba(255, 215, 0, 0.5);
}

.team-name {
  font-family: 'Gill Sans', 'Gill Sans MT', Calibri, 'Trebuchet MS', sans-serif;
  font-size: 1.3rem;
  font-weight: 900;
  color: #fefefe;
  text-transform: uppercase;
  letter-spacing: 2.5px;
  text-shadow:
    0 0 8px rgba(255, 223, 0, 0.9),
    0 0 20px rgba(255, 255, 255, 0.6),
    2px 2px 3px rgba(0, 0, 0, 0.7),
    -2px -2px 3px rgba(0, 0, 0, 0.7);
  -webkit-text-stroke: 1px rgba(0, 0, 0, 0.6);
  background: linear-gradient(145deg, #222222, #0a0a0a);
  padding: 10px 15px;
  border: 2px solid #ffd700;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease-in-out;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.5);
  display: inline-block;
  text-decoration: none;
}

.team-name:hover {
  color: #fff;
  letter-spacing: 3px;
  box-shadow: 0 8px 20px rgba(255, 223, 0, 0.4), 0 0 30px rgba(255, 255, 255, 0.8);
  transform: translateY(-2px) scale(1.02);
  background: linear-gradient(145deg, #333333, #111111);
}

.team-name:active {
  transform: translateY(0) scale(0.98);
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.3);
  background: linear-gradient(145deg, #111111, #000000);
}

.vs {
  font-family: 'Orbitron', sans-serif;
  font-size: 40px;
  font-weight: 700;
  color: #d4af37;
  text-shadow: 
    2px 2px 0px rgba(255, 255, 255, 0.7),
    -2px -2px 5px rgba(0, 0, 0, 0.7),
    2px 2px 3px rgba(0, 0, 0, 0.5),
    0px 0px 10px rgba(255, 215, 0, 0.8);
  padding: 10px 15px;
  border-radius: 15px;
  text-align: center;
  flex-shrink: 0;
}

/* ========== MARCADOR INTEGRADO EN CADA EQUIPO ========== */
.scoreboard {
  display: flex;
  justify-content: center;
  gap: 30px;
  width: 100%;
  margin-top: 20px;
}

.team-score {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  flex: 1;
  max-width: 250px;
}

.score-team-name {
  font-size: 20px;
  font-weight: bold;
  color: #ffffff;
  text-shadow: 0 0 10px black;
}

.score-buttons {
  display: flex;
  align-items: center;
  gap: 15px;
  background: rgba(0, 0, 0, 0.5);
  padding: 10px 20px;
  border-radius: 12px;
  border: 2px solid #ffd700;
}

.score-btn {
  background-image: url("https://img.lovepik.com/background/20211022/large/lovepik-golden-background-image_401782626.jpg");
  color: black;
  padding: 5px 15px;
  font-size: 20px;
  border: 3px solid black;
  border-radius: 8px;
  cursor: pointer;
  text-shadow: white 0 0 5px;
  box-shadow: #ffffff 0 0 10px;
  transition: all 0.3s ease;
}

.score-btn:hover {
  background-color: #c79c2f;
  transform: scale(1.1);
}

.score {
  font-size: 32px;
  font-weight: 700;
  color: #FFD700;
  text-shadow: 0 0 10px rgb(255, 255, 255);
  min-width: 40px;
  text-align: center;
}

/* ========== BOTONES Y ACCIONES ========== */
.match-actions {
  width: 100%;
  padding: 0 10px;
}

.finish-button {
  background-color: rgb(7, 186, 231);
  color: black;
  padding: 12px 30px;
  font-size: 22px;
  border: 3px solid black;
  border-radius: 10px;
  cursor: pointer;
  margin-top: 20px;
  text-shadow: white 0 0 5px;
  box-shadow: #ffffff 0 0 10px;
  transition: all 0.3s ease;
}

.finish-button:hover {
  background-color: #360dee;
  transform: scale(1.05);
}

.no_es {
  font-family: Arial, Helvetica, sans-serif;
  background-color: rgba(0, 0, 0, 0.7);
  color: white;
  padding: 15px;
  border-radius: 8px;
  line-height: 1.5;
  margin-top: 10px;
}

.cancelar_suave {
  padding: 10px 20px;
  border: 2px solid red;
  background-color: rgb(0, 0, 0);
  color: red;
  font-weight: bold;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-top: 10px;
}

.cancelar_suave:hover {
  background-color: red;
  color: white;
}

.cancelar_fuerte {
  padding: 12px 24px;
  border: 2px solid darkred;
  background-color: #ff0000;
  color: white;
  font-weight: bold;
  border-radius: 8px;
  cursor: pointer;
  box-shadow: 0 0 10px red;
  transition: all 0.3s ease;
  text-transform: uppercase;
  margin-top: 10px;
}

.cancelar_fuerte:hover {
  background-color: #a10000;
  box-shadow: 0 0 20px darkred;
  transform: scale(1.05);
}

/* ========== MODAL DE INFORMACIÓN ========== */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0,0,0,0.98);
  z-index: 10000;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  backdrop-filter: blur(8px);
}

.modal-content {
  background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%);
  border-radius: 20px;
  max-width: 700px;
  width: 700px;
  max-height: 85vh;
  box-shadow: 
    0 25px 50px -12px rgba(0, 0, 0, 0.9),
    0 0 0 1px rgba(255, 215, 0, 0.2);
  overflow: hidden;
  position: relative;
  display: flex;
  flex-direction: column;
}

.modal-content::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, #FFD700, #FFA500, #FFD700);
  animation: shimmer 3s ease-in-out infinite;
}

@keyframes shimmer {
  0%, 100% { opacity: 0.7; }
  50% { opacity: 1; }
}

.modal-header {
  background: linear-gradient(135deg, #000000 0%, #1a1a1a 100%);
  padding: 25px 20px;
  text-align: center;
  position: relative;
  flex-shrink: 0;
}

.logo-container {
  margin-bottom: 15px;
}

.logo-img {
  width: 70px;
  height: 70px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #FFD700;
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.3);
  transition: transform 0.3s ease;
}

.logo-img:hover {
  transform: scale(1.05);
}

.titulo-modal {
  font-family:'Times New Roman', Times, serif;
  font-size: 1.6rem;
  font-weight: bold;
  color: #f4d645;
  text-align: center;
  text-shadow: 
    0 0 2px #ffd608,
    0 0 5px #000000,
    0 0 10px #ffe135;
  background: linear-gradient(to top, #e8c605 0%, #b4ab05 50%, #000000 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  position: relative;
  margin: 0;
}

.header-divider {
  height: 2px;
  background: linear-gradient(90deg, transparent, #FFD700, transparent);
  margin-top: 15px;
  width: 50%;
  margin-left: auto;
  margin-right: auto;
}

.modal-info {
  padding: 20px;
  overflow-y: auto;
  flex: 1;
}

.modal-info::-webkit-scrollbar {
  width: 6px;
}

.modal-info::-webkit-scrollbar-track {
  background: rgba(255, 255, 255, 0.05);
  border-radius: 10px;
}

.modal-info::-webkit-scrollbar-thumb {
  background: linear-gradient(135deg, #FFD700, #FFA500);
  border-radius: 10px;
  box-shadow: 0 2px 6px rgba(255, 215, 0, 0.3);
}

.modal-info::-webkit-scrollbar-thumb:hover {
  background: linear-gradient(135deg, #FFA500, #FFD700);
}

.info-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 15px;
}

.info-item {
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid rgba(255, 215, 0, 0.1);
  border-radius: 12px;
  padding: 15px;
  display: flex;
  align-items: flex-start;
  gap: 12px;
  transition: all 0.3s ease;
  backdrop-filter: blur(10px);
}

.info-item:hover {
  border-color: rgba(255, 215, 0, 0.3);
  background: rgba(255, 215, 0, 0.05);
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(255, 215, 0, 0.1);
}

.info-item.full-width {
  grid-column: 1 / -1;
}

.info-icon {
  font-size: 22px;
  width: 38px;
  height: 38px;
  background: linear-gradient(135deg, #FFD700, #FFA500);
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  box-shadow: 0 4px 10px rgba(255, 215, 0, 0.3);
}

.info-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.info-label {
  color: #B8B8B8;
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.info-value {
  color: #FFFFFF;
  font-size: 14px;
  font-weight: 500;
  line-height: 1.4;
}

.boton-maps {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: linear-gradient(135deg, #FFD700, #FFA500);
  color: #000000;
  text-decoration: none;
  padding: 8px 14px;
  border-radius: 25px;
  font-size: 11px;
  font-weight: 600;
  margin-top: 8px;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0
  .3);
}

.boton-maps:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.4);
  background: linear-gradient(135deg, #FFA500, #FFD700);
}

.maps-icon {
  font-size: 13px;
}

/* ========== SECCIÓN DE CANCHA EN EL MODAL ========== */
.cancha-section {
  padding: 0 !important;
  display: flex;
  flex-direction: column;
  align-items: center;
  background: transparent !important;
  border: none !important;
}

.cancha-section:hover {
  background: transparent !important;
  transform: none !important;
  box-shadow: none !important;
}

.cancha-header {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  margin-bottom: 15px;
  width: 100%;
}

.cancha-icon {
  font-size: 24px;
  width: 45px;
  height: 45px;
  background: linear-gradient(135deg, #FFD700, #FFA500);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.3);
}

.cancha-title {
  color: #FFD700;
  font-size: 20px;
  font-weight: 700;
  margin: 0;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.5);
}

.cancha-container {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  cursor: pointer;
}

.cancha-img {
  width: 100%;
  max-width: 500px;
  height: auto;
  object-fit: cover;
  border-radius: 12px;
  border: 2px solid #FFD700;
  box-shadow: 0 8px 25px rgba(255, 215, 0, 0.3);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.cancha-img:hover {
  transform: scale(1.03);
  box-shadow: 0 12px 35px rgba(255, 215, 0, 0.5);
}

/* ========== MODAL PARA IMAGEN AMPLIADA ========== */
.imagen-ampliada-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.95);
  z-index: 20000;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  backdrop-filter: blur(10px);
  animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

.imagen-ampliada-container {
  position: relative;
  max-width: 90%;
  max-height: 90%;
  display: flex;
  align-items: center;
  justify-content: center;
  animation: zoomIn 0.3s ease;
}

@keyframes zoomIn {
  from {
    transform: scale(0.8);
    opacity: 0;
  }
  to {
    transform: scale(1);
    opacity: 1;
  }
}

.imagen-ampliada {
  max-width: 800px;
  max-height: 85vh;
  width: auto;
  height: auto;
  object-fit: contain;
  border-radius: 15px;
  border: 3px solid #FFD700;
  box-shadow: 
    0 20px 60px rgba(0, 0, 0, 0.8),
    0 0 30px rgba(255, 215, 0, 0.4);
}

.btn-cerrar-imagen {
  position: absolute;
  top: -15px;
  right: -15px;
  background: linear-gradient(135deg, #f44336, #d32f2f);
  color: white;
  border: 3px solid white;
  border-radius: 50%;
  width: 45px;
  height: 45px;
  font-size: 24px;
  font-weight: bold;
  cursor: pointer;
  box-shadow: 0 4px 15px rgba(244, 67, 54, 0.5);
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 20001;
}

.btn-cerrar-imagen:hover {
  background: linear-gradient(135deg, #d32f2f, #b71c1c);
  transform: rotate(90deg) scale(1.1);
  box-shadow: 0 6px 20px rgba(244, 67, 54, 0.7);
}

/* ========== RESPONSIVE MOBILE ========== */
@media (max-width: 768px) {
  .match-container {
    min-width: auto;
    width: 95%;
    margin: 60px auto 20px;
    padding: 15px;
    border-width: 3px;
  }

  .boton-cerrar {
    width: 28px;
    height: 28px;
    font-size: 14px;
  }

  .cotaa {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }

  .creadorr {
    width: 100%;
    font-size: 12px;
    padding: 8px;
  }

  .creadorr img {
    width: 40px;
    height: 40px;
  }

  .info-icon {
    width: 35px;
    height: 35px;
    align-self: flex-end;
  }

  .match-title {
    font-size: 1.4rem;
    letter-spacing: 0.1em;
    padding: 12px 0;
  }

  .match-content {
    flex-direction: row;
    gap: 15px;
    padding: 15px 0;
  }

  .team {
    gap: 10px;
  }

  .team-logo {
    width: 100px;
    height: 100px;
  }

  .team-name {
    font-size: 0.85rem;
    letter-spacing: 1px;
    padding: 6px 10px;
  }

  .vs {
    font-size: 28px;
    padding: 5px 10px;
  }

  .scoreboard {
    flex-direction: row;
    gap: 15px;
    margin-top: 15px;
  }

  .team-score {
    gap: 8px;
  }

  .score-team-name {
    font-size: 16px;
  }

  .score-buttons {
    gap: 10px;
    padding: 8px 15px;
  }

  .score-btn {
    padding: 4px 12px;
    font-size: 16px;
  }

  .score {
    font-size: 24px;
    min-width: 30px;
  }

  .finish-button {
    font-size: 16px;
    padding: 10px 20px;
  }

  .no_es {
    font-size: 13px;
    padding: 12px;
  }

  .cancelar_suave,
  .cancelar_fuerte {
    font-size: 13px;
    padding: 8px 16px;
  }

  .modal-content {
    width: 92%;
    max-width: 92%;
  }

  .modal-header {
    padding: 20px 15px;
  }

  .logo-img {
    width: 60px;
    height: 60px;
  }

  .titulo-modal {
    font-size: 1.3rem;
  }

  .modal-info {
    padding: 15px;
  }

  .info-grid {
    gap: 12px;
  }

  .info-item {
    padding: 12px;
  }

  .cancha-img {
    max-width: 100%;
  }

  .cancha-header {
    gap: 10px;
  }

  .cancha-icon {
    width: 38px;
    height: 38px;
    font-size: 20px;
  }

  .cancha-title {
    font-size: 18px;
  }

  .user-tag, .team-tag {
    font-size: 0.6em;
    padding: 2px 6px;
  }

  .name-and-tag-wrapper {
    padding-top: 14px;
  }

  .imagen-ampliada {
    max-width: 95%;
    max-height: 80vh;
  }

  .btn-cerrar-imagen {
    width: 38px;
    height: 38px;
    font-size: 20px;
    top: -10px;
    right: -10px;
  }
}

@media (max-width: 480px) {
  .match-container {
    margin: 50px auto 15px;
    padding: 12px;
  }

  .match-title {
    font-size: 1.1rem;
  }

  .match-content {
    gap: 10px;
  }

  .team-logo {
    width: 80px;
    height: 80px;
  }

  .team-name {
    font-size: 0.75rem;
    padding: 5px 8px;
    letter-spacing: 0.5px;
  }

  .vs {
    font-size: 22px;
    padding: 5px;
  }

  .scoreboard {
    gap: 10px;
  }

  .score-team-name {
    font-size: 14px;
  }

  .score-buttons {
    gap: 8px;
    padding: 6px 12px;
  }

  .score-btn {
    padding: 3px 10px;
    font-size: 14px;
  }

  .score {
    font-size: 20px;
  }

  .finish-button {
    font-size: 14px;
    padding: 8px 16px;
  }

  .modal-content {
    max-width: 95%;
  }

  .titulo-modal {
    font-size: 1.1rem;
  }

  .cancha-img {
    border-radius: 8px;
  }

  .imagen-ampliada {
    max-width: 98%;
    border-radius: 10px;
  }

  .btn-cerrar-imagen {
    width: 35px;
    height: 35px;
    font-size: 18px;
  }
}
</style>
<style>
/* ... El resto de tus estilos CSS sigue siendo el mismo ... */

/* Estilos base para todas las popups de resultado de partido */
.swall_resultado_partido.swal2-popup {
    /* Estilos de caja y fondo */
    background: #1c1c1c !important; /* Mantenido !important para asegurar el fondo */
    border: 3px solid #FFD700;
    border-radius: 15px;
    box-shadow: 0 0 20px rgba(255, 215, 0, 0.5);
    padding: 20px;

    /* Estilos de texto */
    color: #FFFFFF;
    font-family: Arial, sans-serif;
}

.swall_resultado_partido .swal2-title {
    color: #FFD700;
}

.swall_resultado_partido .swal2-html-container {
    color: #e0e0e0;
}

/* --- Estilos de Popups Específicas: GOAL --- */

/* Estilos para el popup de GOAL (el inicial o principal) */
.swall_resultado_partido.goal-popup {
    border-color: #FFD700; /* !important no es necesario si la especificidad es suficiente */
}

.swall_resultado_partido .goal-title {
    color: #FFD700;
    font-family: 'Press Start 2P', cursive;
}

.swall_resultado_partido.goal-popup .swal2-success-ring,
.swall_resultado_partido.goal-confirmation-popup .swal2-success-ring {
    border-color: #FFD700;
}

.swall_resultado_partido.goal-popup .swal2-success-line-tip,
.swall_resultado_partido.goal-popup .swal2-success-line-long,
.swall_resultado_partido.goal-confirmation-popup .swal2-success-line-tip,
.swall_resultado_partido.goal-confirmation-popup .swal2-success-line-long {
    background-color: #FFD700;
}

/* Estilos para la confirmación de GOAL */
.swall_resultado_partido.goal-confirmation-popup {
    background: #1c1c1c !important; /* Mantenido !important */
    border: 3px solid #FFD700;
    color: #FFD700;
    animation: pulse-success 0.3s ease-in-out;
}

.swall_resultado_partido.goal-confirmation-popup .swal2-title,
.swall_resultado_partido.goal-confirmation-popup .swal2-html-container {
    color: #FFD700;
}

.swall_resultado_partido.goal-confirmation-popup .swal2-close {
    color: #FFD700;
    border: none !important; /* Mantenido !important por ser un botón */
    font-size: 24px;
    transition: color 0.2s;
}

.swall_resultado_partido.goal-confirmation-popup .swal2-close:hover {
    color: #e4c100;
}


/* --- Estilos de Popups Específicas: MINUS (Rojo/Error) --- */

/* Estilos para el popup de MINUS */
.swall_resultado_partido.minus-popup {
    background: #330000 !important; /* Mantenido !important */
    border: 3px solid #F44336;
}

.swall_resultado_partido .minus-title {
    color: #F44336;
    font-family: 'Press Start 2P', cursive;
}

/* Estilos para la confirmación de MINUS */
.swall_resultado_partido.minus-confirmation-popup {
    background: #4d0000 !important; /* Mantenido !important */
    border: 3px solid #F44336;
}

/* --- Estilos de Popups Específicas: ERROR --- */

/* Estilos generales para popups de error (se agruparon) */
.swall_resultado_partido.error-popup,
.custom-popup-error.swal2-popup {
    background: #440000 !important; /* Mantenido !important */
    border: 3px solid #D32F2F;
}

.custom-popup-error .swal2-title {
    color: #D32F2F;
}

/* --- Estilos de Botones --- */

/* Estilos base para los botones de Confirmar y Cancelar */
.swall_resultado_partido .swal2-confirm.swal2-styled,
.swall_resultado_partido .swal2-cancel.swal2-styled {
    /* Estilos de caja */
    border-radius: 8px;
    box-shadow: 0 4px #000000; /* Box-shadow de confirm */
    margin: 5px;
    padding: 10px 20px;
    transition: all 0.3s ease;

    /* Estilos de texto */
    font-family: 'Orbitron', sans-serif !important; /* Mantenido !important para asegurar la fuente */
    font-weight: bold;
}

/* Estilos para el botón de Confirmar (predeterminado) */
.swall_resultado_partido .swal2-confirm.swal2-styled {
    color: #1c1c1c !important; /* Mantenido !important para el color de texto */
    /* El background-color lo suele manejar SweetAlert2, si no funciona, añade !important */
    box-shadow: 0 4px #000000;
}


/* Estilos para el botón de Cancelar */
.swall_resultado_partido .swal2-cancel.swal2-styled,
.custom-popup-danger .btn-cancelar {
    background-color: #555555 !important; /* Mantenido !important */
    color: #FFFFFF !important; /* Mantenido !important */
    box-shadow: 0 4px #333333;
}
.swall_resultado_partido .swal2-cancel.swal2-styled:hover,
.custom-popup-danger .btn-cancelar:hover {
    background-color: #757575 !important;
}

/* --- Estilos de Popups de Finalizar Partido --- */

.swall_resultado_partido.swal-finish-popup {
    border: 3px solid #FFD700;
}

.swal-confirm-finish {
    background-color: #FFD700 !important; /* Mantenido !important */
    color: #1c1c1c !important; /* Mantenido !important */
}

.swal-confirm-finish:hover {
    background-color: #e4c100 !important;
}

/* --- Animaciones --- */

@keyframes pulse-success {
    0% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.05); opacity: 0.9; }
    100% { transform: scale(1); opacity: 1; }
}

/* --- Estilos de Popup Danger (Eliminar) --- */

.custom-popup-danger.swal2-popup {
    background: #1c1c1c !important; /* Mantenido !important */
    border: 3px solid #F44336;
    box-shadow: 0 0 15px rgba(244, 67, 54, 0.7) !important; /* Mantenido !important */
}

.custom-popup-danger .swal2-title {
    color: #F44336;
}

.custom-popup-danger .btn-eliminar {
    background-color: #D32F2F !important; /* Mantenido !important */
    color: #FFFFFF !important; /* Mantenido !important */
    border-radius: 8px;
    box-shadow: 0 4px #9a0007;
    font-weight: bold;
    transition: background-color 0.3s;
}

.custom-popup-danger .btn-eliminar:hover {
    background-color: #9a0007 !important;
}
</style>