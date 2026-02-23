<template>
    <div class="team-gallery-wrapper">
        <div v-if="noPerteneceAEquipo" class="team-inspection-alert">
            <i class="fas fa-exclamation-triangle alert-icon"></i>
            <p class="alert-message">
                Estás inspeccionando la galería de un equipo. No perteneces a él.
            </p>
        </div>

        <main class="gallery-main-content">
            <header class="gallery-header">
                <div class="team-logo-container" v-if="teamInfo.logo">
                    <img :src="teamInfo.logo" alt="Logo del equipo" class="team-logo" />
                </div>
                <h1 class="gallery-title">
                    <i class="fas fa-images"></i>
                    Galería De Tu equipo <br> (
                    {{ teamInfo.nombre || 'GALERÍA DEL EQUIPO' }})
                </h1>
                <p class="gallery-subtitle" v-if="esLider">
                    <i class="fas fa-crown"></i> Eres el capitán de {{ teamInfo.nombre || 'este equipo' }}
                </p>
            </header>

            <button class="fixed-back-button" @click="$router.go(-1)">
                <i class="fas fa-arrow-left"></i>
                <span class="back-text">Volver</span>
            </button>

            <section class="gallery-actions">
                <button class="action-button cancel-button" v-if="isUploading" @click="cancelUpload">
                    <i class="fas fa-times"></i>
                    Cancelar
                </button>

                <button class="action-button upload-button" v-if="!isUploading && esLider && !noPerteneceAEquipo" @click="startUpload">
                    <i class="fas fa-plus-circle"></i> Nueva Publicación
                </button>
            </section>

            <section class="search-section" v-if="!isUploading">
                <div class="search-container">
                    <i class="fas fa-search search-icon"></i>
                    <input
                        class="search-input"
                        type="text"
                        v-model="searchQuery"
                        placeholder="Buscar publicaciones..."
                        @input="applyFilters"
                    />
                </div>
            </section>

            <section class="upload-form-section" v-if="isUploading">
                <div class="upload-card">
                    <h3 class="upload-heading">
                        <i class="fas fa-cloud-upload-alt"></i>
                        Crear Nueva Publicación
                    </h3>
                    
                    <div class="upload-options">
                        <label class="radio-label" :class="{ active: selectedMediaType === 'video' }">
                            <input type="radio" value="video" v-model="selectedMediaType" />
                            <i class="fas fa-video"></i>
                            <span>Video</span>
                        </label>
                        <label class="radio-label" :class="{ active: selectedMediaType === 'image' }">
                            <input type="radio" value="image" v-model="selectedMediaType" />
                            <i class="fas fa-image"></i>
                            <span>Imagen</span>
                        </label>
                    </div>

                    <div class="file-input-area" v-if="selectedMediaType">
                        <label class="custom-file-upload">
                            <input
                                type="file"
                                :accept="selectedMediaType === 'video' ? 'video/*' : 'image/*'"
                                @change="handleFileUpload"
                                ref="fileInput"
                            />
                            <div class="upload-icon-container">
                                <i class="fas fa-cloud-upload-alt"></i>
                            </div>
                            <span class="upload-text">
                                {{ previewUrl ? 'Cambiar archivo' : `Seleccionar ${selectedMediaType === 'video' ? 'video' : 'imagen'}` }}
                            </span>
                        </label>

                        <div class="preview-container" v-if="previewUrl">
                            <div v-if="selectedMediaType === 'video'" class="preview-wrapper">
                                <video :src="previewUrl" controls class="preview-media" />
                            </div>
                            <div v-else class="preview-wrapper">
                                <img :src="previewUrl" alt="Vista previa" class="preview-media" />
                            </div>
                        </div>

                        <div class="description-container">
                            <textarea
                                v-model="description"
                                placeholder="¿Qué quieres compartir con tu equipo?"
                                class="description-textarea"
                                :maxlength="DESCRIPTION_LIMIT"
                            ></textarea>
                            <span class="char-count">{{ description.length }}/{{ DESCRIPTION_LIMIT }}</span>
                        </div>

                        <button class="action-button submit-button" @click="uploadPost" :disabled="isLoading || !description || !mediaFile">
                            <i class="fas fa-paper-plane"></i> 
                            {{ isLoading ? 'Publicando...' : 'Publicar' }}
                        </button>
                    </div>
                </div>
            </section>

            <section v-if="!isUploading" class="gallery-feed-section">
                <div v-if="filteredPosts.length" class="posts-feed">
                    <article 
                        v-for="(post, index) in filteredPosts" 
                        :key="post.id" 
                        :ref="`postCardRef`" 
                        class="post-card"
                    >
                        <div class="post-header">
                            <div class="post-user-info">
                                <div class="user-avatar">
                                    <img v-if="teamInfo.logo" :src="teamInfo.logo" alt="Logo del equipo" class="avatar-image" />
                                    <i v-else class="fas fa-users"></i>
                                </div>
                                <div class="user-details">
                                    <h4 class="user-name">{{ teamInfo.nombre || 'Equipo' }}</h4>
                                    <span class="post-time">Publicación del equipo</span>
                                </div>
                            </div>
                            <button v-if="esLider && !noPerteneceAEquipo" @click="openModal(index)" class="post-options-button">
                                <i class="fas fa-ellipsis-v"></i>
                            </button>
                        </div>

                        <div class="post-description" v-if="post.description">
                            <p>
                                <span v-if="post.description.length <= VISUAL_CUTOFF || post.showFullDescription">
                                    {{ post.description }}
                                </span>
                                <span v-else>
                                    {{ post.description.substring(0, VISUAL_CUTOFF) }}...
                                </span>
                                <a 
                                    v-if="post.description.length > VISUAL_CUTOFF" 
                                    @click="toggleDescription(index)" 
                                    class="read-more-toggle"
                                >
                                    {{ post.showFullDescription ? 'Ver menos' : 'Ver más' }}
                                </a>
                            </p>
                        </div>

                        <div class="post-media-wrapper" @click="enlargeMedia(post)">
                            <div class="media-overlay">
                                <i class="fas fa-expand-alt"></i>
                            </div>
                            <div v-if="post.mediaType === 'video'" class="media-container">
                                <video
                                    :src="post.media"
                                    controls
                                    class="post-media"
                                    @mouseover="playVideoOnHover"
                                    @mouseout="pauseVideoOnMouseOut"
                                ></video>
                            </div>
                            <div v-else-if="post.mediaType === 'image'" class="media-container">
                                <img
                                    :src="post.media"
                                    alt="Publicación"
                                    class="post-media"
                                />
                            </div>
                        </div>
                    </article>
                </div>
                
                <div v-if="isFetching && hasMorePosts && posts.length > 0" class="loading-more-posts">
                    <div class="loading-spinner"></div>
                    <p>Cargando más publicaciones...</p>
                </div>
                
                <div v-if="!hasMorePosts && posts.length > 0 && !searchQuery" class="end-of-feed-message">
                    <p>Fin de las publicaciones de la galería. 🎉</p>
                </div>

                <div v-if="!filteredPosts.length && !isFetching && !isLoading" class="no-posts-message">
                    <div class="empty-state">
                        <i class="fas fa-camera-retro"></i>
                        <h3>Aún no hay publicaciones</h3>
                        <p v-if="searchQuery">No se encontraron publicaciones que coincidan con "{{ searchQuery }}"</p>
                        <p v-else-if="esLider && !noPerteneceAEquipo">Sé el primero en subir algo.</p>
                    </div>
                </div>
            </section>

            <div v-if="showModal" class="modal-overlay" @click="closeModal">
                <div class="modal-content delete-modal" @click.stop>
                    <div class="modal-header">
                        <i class="fas fa-exclamation-triangle"></i>
                        <h3>Eliminar Publicación</h3>
                    </div>
                    <p class="modal-message">¿Estás seguro de que deseas eliminar esta publicación?</p>
                    <div v-if="filteredPosts[modalIndex]" class="modal-post-preview">
                        <strong>Descripción:</strong> 
                        <span>{{ filteredPosts[modalIndex].description.substring(0, 50) }}{{ filteredPosts[modalIndex].description.length > 50 ? '...' : '' }}</span>
                    </div>
                    <div class="modal-actions">
                        <button class="modal-button cancel-button" @click="closeModal">
                            <i class="fas fa-times"></i> Cancelar
                        </button>
                        <button class="modal-button delete-button" @click="deletePost(modalIndex)">
                            <i class="fas fa-trash-alt"></i> Eliminar
                        </button>
                    </div>
                </div>
            </div>

            <div v-if="showMediaModal" class="modal-overlay media-modal-overlay" @click="closeMediaModal">
                <div class="media-modal-content" @click.stop>
                    <button class="close-media-button" @click="closeMediaModal">
                        <i class="fas fa-times"></i>
                    </button>

                    <div class="enlarged-media-container">
                        <div v-if="currentMedia.mediaType === 'video'">
                            <video
                                :src="currentMedia.media"
                                controls
                                class="enlarged-media"
                                ref="enlargedVideo"
                                @loadedmetadata="adjustVideoPlayState"
                            ></video>
                        </div>
                        <div v-else-if="currentMedia.mediaType === 'image'">
                            <img
                                :src="currentMedia.media"
                                alt="Publicación ampliada"
                                class="enlarged-media"
                            />
                        </div>
                    </div>
                </div>
            </div>

            <div v-if="isLoading && isUploading" class="loading-overlay">
                <div class="loading-spinner"></div>
                <p class="loading-text">Publicando...</p>
            </div>
        </main>
    </div>
</template>

<script>
<<<<<<< HEAD:Frond-end/Barrio/src/components/galeria.vue
import { useUsuarios } from "@/stores/usuario";
import Headerapp from "./Headerapp.vue";
=======
import Headerapp from "../layout/Headerapp.vue";
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/vistas/galeria.vue
import axios from "axios";

export default {
    components: {
        Headerapp,
    },
    data() {
        return {
            Galeria: [],
            isUploading: false,
            selectedMediaType: null,
            description: "",
            mediaFile: null,
            posts: [],
            searchQuery: "",
            filteredPosts: [],
            showModal: false,
            modalIndex: null,
            showMediaModal: false,
            currentMedia: {},
            previewUrl: null,
            esLider: false,
            isLoading: false,
            teamInfo: {
                nombre: '',
                logo: ''
            },
            DESCRIPTION_LIMIT: 150, 
            VISUAL_CUTOFF: 80,
            currentPage: 0,
            pageSize: 10,
            hasMorePosts: true,
            isFetching: false,
            totalPosts: 0,
            observer: null,
            noPerteneceAEquipo: false, // Estado para la alerta
        };
    },
    mounted() {
        const usuariosStore = useUsuarios();
        
        // Comprobación de pertenencia al equipo
        // Solo establecemos el estado, la alerta se lanza en getTeamInfo una vez que tenemos el nombre.
        if (!usuariosStore.usuario.equipo_tiene) {
            this.noPerteneceAEquipo = true;
        }

        // Cargamos la información del equipo primero.
        // La alerta se mostrará dentro de getTeamInfo si noPerteneceAEquipo es true y ya se tiene el nombre.
        this.getTeamInfo().then(() => {
            this.getGaleria(true);
        });

        // Configuración de estilos del body (Se mantiene igual)
        document.body.style.background = 'linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%)';
        document.body.style.backgroundAttachment = 'fixed';
        document.body.style.minHeight = '100vh';
        document.body.style.margin = '0';
        document.body.style.padding = '0';

        // Carga de hojas de estilo y scripts (Se mantiene igual)
        const fontAwesomeLink = document.createElement('link');
        fontAwesomeLink.href = 'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css';
        fontAwesomeLink.rel = 'stylesheet';
        document.head.appendChild(fontAwesomeLink);

        const poppinsFont = document.createElement('link');
        poppinsFont.href = 'https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap';
        poppinsFont.rel = 'stylesheet';
        document.head.appendChild(poppinsFont);

        const sweetAlertScript = document.createElement('script');
        sweetAlertScript.src = 'https://cdn.jsdelivr.net/npm/sweetalert2@11';
        document.head.appendChild(sweetAlertScript);

        // Event Listeners y Observer
        window.addEventListener('scroll', this.handleScroll);
        this.initIntersectionObserver();
        
        this.esLider = usuariosStore.usuario.esLider || false;
    },
    beforeUnmount() {
        // Limpieza de estilos y event listeners
        document.body.style.background = '';
        document.body.style.backgroundAttachment = '';
        document.body.style.minHeight = '';
        
        window.removeEventListener('scroll', this.handleScroll);
        if (this.observer) {
            this.observer.disconnect();
        }
    },
    watch: {
        filteredPosts: {
            handler() {
                this.$nextTick(() => {
                    this.reObservePosts();
                });
            },
            deep: true
        }
    },
    methods: {
        mostrarAlertaNoEquipo() {
            // Se lanza la alerta solo si Swal está disponible y ya se tiene el nombre del equipo
            if (window.Swal && this.teamInfo.nombre && this.teamInfo.nombre !== 'NINGÚN EQUIPO ASIGNADO') {
                window.Swal.fire({
                    icon: 'info',
                    title: 'Modo Inspección',
                    text: `Estás viendo la galería de **${this.teamInfo.nombre}**, pero no perteneces a este equipo. No podrás realizar publicaciones o eliminaciones.`,
                    background: '#1a1a1a',
                    color: '#ffffff',
                    confirmButtonColor: '#D4AF37',
                    confirmButtonText: 'Entendido',
                });
            } else if (window.Swal && this.teamInfo.nombre === 'NINGÚN EQUIPO ASIGNADO') {
                 window.Swal.fire({
                    icon: 'info',
                    title: 'Sin Equipo Asignado',
                    text: `No tienes un equipo asignado. No podrás ver contenido ni realizar publicaciones.`,
                    background: '#1a1a1a',
                    color: '#ffffff',
                    confirmButtonColor: '#D4AF37',
                    confirmButtonText: 'Entendido',
                });
            }
        },
        initIntersectionObserver() {
            this.observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('is-visible');
                    } else {
                        entry.target.classList.remove('is-visible'); 
                    }
                });
            }, {
                root: null,
                rootMargin: '0px',
                threshold: 0.5 
            });
        },
        reObservePosts() {
            if (this.observer) {
                this.observer.disconnect();
            }
            this.initIntersectionObserver();
            // Utiliza un selector más robusto si $refs.postCardRef no funciona directamente en el template
            this.$refs.postCardRef?.forEach(card => { 
                this.observer.observe(card);
            });
        },
        async getGaleria(isInitialLoad = false) {
            const usuariosStore = useUsuarios();
            const idTeam = usuariosStore.usuario.equipo_tiene;

            if (!idTeam) {
                console.warn("No se encontró un equipo asignado para cargar la galería.");
                this.posts = [];
                this.applyFilters();
                this.noPerteneceAEquipo = true;
                // La alerta para "NINGÚN EQUIPO ASIGNADO" se maneja en getTeamInfo
                return;
            }
            
            if (!isInitialLoad && (!this.hasMorePosts || this.isFetching)) {
                return;
            }
            
            this.isFetching = true;
            
            if (isInitialLoad) {
                this.currentPage = 0;
                this.posts = [];
                this.hasMorePosts = true;
            }

            const skip = this.currentPage * this.pageSize;
            const limit = this.pageSize;

            try {
                const url = `http://localhost:8000/galeria/${idTeam}?skip=${skip}&limit=${limit}`;
                const response = await axios.get(url);
                
                const newPosts = response.data.publicaciones.map((post) => {
                    const mediaPath = post.archivo_url;
                    
                    return {
                        mediaType: post.tipo_media === "imagen" ? "image" : post.tipo_media,
                        media: this.normalizeUrl(mediaPath),
                        description: post.descripcion,
                        id: post.id,
                        idTeam: post.id_team,
                        showFullDescription: false, 
                    };
                });

                this.posts = this.posts.concat(newPosts);
                
                this.totalPosts = response.data.total; 
                
                if (newPosts.length < this.pageSize || this.posts.length >= this.totalPosts) {
                    this.hasMorePosts = false;
                } else {
                    this.currentPage++;
                }

                this.applyFilters();
                this.$nextTick(() => {
                   this.reObservePosts(); 
                });


            } catch (err) {
                console.error("Error al obtener las publicaciones:", err);
                if (window.Swal) {
                    window.Swal.fire({
                        icon: 'error',
                        title: 'Error',
                        text: 'Hubo un error al cargar las publicaciones de la galería.',
                        background: '#1a1a1a',
                        color: '#ffffff',
                        confirmButtonColor: '#D4AF37',
                        confirmButtonText: 'Entendido'
                    });
                } else {
                    alert("Hubo un error al cargar las publicaciones de la galería.");
                }
                this.hasMorePosts = false; 
            } finally {
                this.isFetching = false;
            }
        },
        normalizeUrl(path) {
            if (!path) return '';
            if (path.startsWith('http')) return path;
            const cleanPath = path.startsWith('/') ? path.substring(1) : path;
            return `http://localhost:8000/${cleanPath}`;
        },
        async getTeamInfo() {
            const usuariosStore = useUsuarios();
            const idTeam = usuariosStore.usuario.equipo_tiene;
            
            // Si no tiene equipo, solo carga info por defecto y muestra la alerta.
            if (!idTeam) {
                this.teamInfo = { nombre: 'NINGÚN EQUIPO ASIGNADO', logo: '' };
                this.noPerteneceAEquipo = true;
                this.mostrarAlertaNoEquipo();
                return;
            }

            try {
                const response = await axios.get(`http://localhost:8000/equipos/${idTeam}/detalle`);
                const logoPath = response.data.equipo.logo;
                
                this.teamInfo = {
                    nombre: response.data.equipo.nombre,
                    logo: this.normalizeUrl(logoPath)
                };
                if (this.noPerteneceAEquipo) {
                    this.mostrarAlertaNoEquipo(); // Llama a la alerta una vez que se tiene el nombre del equipo
                }
            } catch (err) {
                console.error("Error al obtener información del equipo:", err);
            }
        },
        
        handleScroll() {
            if (this.isUploading) return; 

            const scrollPosition = window.innerHeight + window.scrollY;
            const documentHeight = document.documentElement.offsetHeight;
            
            const scrollThreshold = 300; 

            if (scrollPosition >= documentHeight - scrollThreshold) {
                this.loadMorePosts();
            }
        },

        loadMorePosts() {
            if (this.hasMorePosts && !this.isFetching) {
                this.getGaleria(false); 
            }
        },
        toggleDescription(index) {
            this.filteredPosts[index].showFullDescription = !this.filteredPosts[index].showFullDescription;
        },
        
        handleFileUpload(event) {
            this.mediaFile = event.target.files[0];
            if (this.mediaFile) {
                const fileType = this.mediaFile.type.split('/')[0];
                
                const isVideo = this.selectedMediaType === 'video';
                const isImage = this.selectedMediaType === 'image';
                const isCorrectType = (isVideo && fileType === 'video') || (isImage && fileType === 'image');

                if (!isCorrectType) {
                     const expectedType = isVideo ? 'video' : 'imagen';
                     const alertText = `Por favor, selecciona un archivo de ${expectedType}.`;
                     if (window.Swal) {
                        window.Swal.fire({
                            icon: 'warning',
                            title: 'Tipo de archivo incorrecto',
                            text: alertText,
                            background: '#1a1a1a',
                            color: '#ffffff',
                            confirmButtonColor: '#D4AF37',
                            confirmButtonText: 'Entendido'
                        });
                     } else {
                        alert(alertText);
                     }
                    this.mediaFile = null;
                    this.previewUrl = null;
                    this.$refs.fileInput.value = '';
                    return;
                }
                this.previewUrl = URL.createObjectURL(this.mediaFile);
            } else {
                this.previewUrl = null;
            }
        },
        startUpload() {
            if (this.noPerteneceAEquipo) {
                this.mostrarAlertaNoEquipo();
                return;
            }
            this.isUploading = true;
            this.selectedMediaType = null;
            this.description = "";
            this.mediaFile = null;
            this.previewUrl = null;
            if (this.$refs.fileInput) {
                this.$refs.fileInput.value = '';
            }
        },
        cancelUpload() {
            this.resetUpload();
        },
        resetUpload() {
            this.isUploading = false;
            this.selectedMediaType = null;
            this.description = "";
            this.mediaFile = null;
            this.previewUrl = null;
            if (this.$refs.fileInput) {
                this.$refs.fileInput.value = '';
            }
        },
        async uploadPost() {
            const usuariosStore = useUsuarios();
            const idTeam = usuariosStore.usuario.equipo_tiene;

            if (this.noPerteneceAEquipo) {
                this.mostrarAlertaNoEquipo();
                return;
            }
            
            if (!this.mediaFile || !this.description || !this.selectedMediaType || !idTeam) {
                if (window.Swal) {
                    window.Swal.fire({
                        icon: 'warning',
                        title: 'Campos incompletos',
                        text: 'Por favor, selecciona un archivo y añade una descripción.',
                        background: '#1a1a1a',
                        color: '#ffffff',
                        confirmButtonColor: '#D4AF37',
                        confirmButtonText: 'Entendido'
                    });
                } else {
                    alert("Por favor, selecciona un archivo y añade una descripción.");
                }
                return;
            }

            this.isLoading = true;

            const formData = new FormData();
            formData.append("id_team", idTeam);
            formData.append("descripcion", this.description);
            formData.append("tipo_media", this.selectedMediaType === "video" ? "video" : "imagen");
            formData.append("archivo", this.mediaFile);

            try {
                await axios.post("http://localhost:8000/galeria/subir", formData);
                
                if (window.Swal) {
                    window.Swal.fire({
                        icon: 'success',
                        title: '¡Publicación exitosa!',
                        text: 'Tu contenido ha sido compartido con el equipo',
                        background: '#1a1a1a',
                        color: '#ffffff',
                        confirmButtonColor: '#D4AF37',
                        confirmButtonText: 'Genial',
                        timer: 3000,
                        timerProgressBar: true,
                        showClass: {
                            popup: 'animate__animated animate__fadeInDown'
                        },
                        hideClass: {
                            popup: 'animate__animated animate__fadeOutUp'
                        }
                    });
                } else {
                    alert("¡Publicación subida exitosamente!");
                }
                
                await this.getGaleria(true); 
                this.resetUpload();
            } catch (err) {
                console.error("Error al subir publicación:", err);
                
                if (window.Swal) {
                    window.Swal.fire({
                        icon: 'error',
                        title: 'Error',
                        text: 'No se pudo subir la publicación. Intenta de nuevo.',
                        background: '#1a1a1a',
                        color: '#ffffff',
                        confirmButtonColor: '#D4AF37',
                        confirmButtonText: 'Entendido'
                    });
                } else {
                    alert("No se pudo subir la publicación. Intenta de nuevo.");
                }
            } finally {
                this.isLoading = false;
            }
        },
        applyFilters() {
            if (!this.searchQuery) {
                this.filteredPosts = this.posts;
                return;
            }
            this.filteredPosts = this.posts.filter(
                (post) =>
                    post.description.toLowerCase().includes(this.searchQuery.toLowerCase())
            );
        },
        openModal(index) {
            if (this.noPerteneceAEquipo) {
                this.mostrarAlertaNoEquipo();
                return;
            }
            this.modalIndex = index;
            this.showModal = true;
        },
        closeModal() {
            this.showModal = false;
            this.modalIndex = null;
        },
        async deletePost(index) {
            if (this.noPerteneceAEquipo) {
                this.mostrarAlertaNoEquipo();
                return;
            }
            
            const postToDelete = this.filteredPosts[index];
            if (!postToDelete || !postToDelete.id) {
                if (window.Swal) {
                    window.Swal.fire({
                        icon: 'error',
                        title: 'Error',
                        text: 'Publicación no encontrada.',
                        background: '#1a1a1a',
                        color: '#ffffff',
                        confirmButtonColor: '#D4AF37',
                        confirmButtonText: 'Entendido'
                    });
                } else {
                    alert("Error: Publicación no encontrada.");
                }
                return;
            }

            try {
                // Usar SweetAlert para confirmación de eliminación
                const result = await window.Swal.fire({
                    title: '¿Estás seguro?',
                    text: "No podrás revertir esta acción.",
                    icon: 'warning',
                    showCancelButton: true,
                    confirmButtonColor: '#d33',
                    cancelButtonColor: '#D4AF37',
                    confirmButtonText: 'Sí, eliminar',
                    cancelButtonText: 'Cancelar',
                    background: '#1a1a1a',
                    color: '#ffffff',
                });

                if (result.isConfirmed) {
                     await axios.delete(`http://localhost:8000/galeria/${postToDelete.id}`);
                
                    window.Swal.fire({
                        icon: 'success',
                        title: 'Eliminado',
                        text: 'Publicación eliminada con éxito.',
                        background: '#1a1a1a',
                        color: '#ffffff',
                        confirmButtonColor: '#D4AF37',
                        confirmButtonText: 'OK',
                        timer: 2000,
                        timerProgressBar: true
                    });
                    
                    await this.getGaleria(true); 
                    this.closeModal();
                }
            } catch (err) {
                console.error("Error al eliminar la publicación:", err);
                
                if (window.Swal) {
                    window.Swal.fire({
                        icon: 'error',
                        title: 'Error',
                        text: 'No se pudo eliminar la publicación.',
                        background: '#1a1a1a',
                        color: '#ffffff',
                        confirmButtonColor: '#D4AF37',
                        confirmButtonText: 'Entendido'
                    });
                } else {
                    alert("No se pudo eliminar la publicación.");
                }
            }
        },
        enlargeMedia(post) {
            this.currentMedia = post;
            this.showMediaModal = true;
            this.$nextTick(() => {
                if (this.currentMedia.mediaType === 'video' && this.$refs.enlargedVideo) {
                    this.$refs.enlargedVideo.play().catch(e => console.error("Error al reproducir video:", e));
                }
            });
        },
        closeMediaModal() {
            this.showMediaModal = false;
            if (this.$refs.enlargedVideo) {
                this.$refs.enlargedVideo.pause();
                this.$refs.enlargedVideo.currentTime = 0;
            }
            this.currentMedia = {};
        },
        playVideoOnHover(event) {
            const video = event.target;
            if (video.tagName === 'VIDEO') {
                video.play().catch(e => console.error("Error al reproducir video:", e));
            }
        },
        pauseVideoOnMouseOut(event) {
            const video = event.target;
            if (video.tagName === 'VIDEO') {
                video.pause();
            }
        },
        adjustVideoPlayState() {
            if (this.$refs.enlargedVideo) {
                this.$refs.enlargedVideo.play().catch(e => console.error("Error al reproducir video:", e));
            }
        }
    },
};
</script>
<style scoped>

/* ========================================================================= */
/* ESTILOS GENERALES Y LAYOUT */
/* ========================================================================= */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

.team-gallery-wrapper {
    /* Asume 'Poppins' o la fuente de tu elección cargada globalmente */
    font-family: 'Poppins', sans-serif; 
    min-height: 100vh;
    background: transparent; /* Fondo transparente para integrar con el fondo de la app */
    color: #ffffff;
}

.gallery-main-content {
    max-width: 680px;
    margin: 0 auto;
    padding: 20px;
}


/* ========================================================================= */
/* BOTÓN VOLVER FIJO (MEJORADO) */
/* ========================================================================= */
.fixed-back-button {
    position: fixed;
    top: 20px;
    left: 20px;
    z-index: 999;
    padding: 12px 20px;
    background: #2c2c2c; 
    border: 2px solid #D4AF37; 
    border-radius: 12px;
    color: #FFD700; 
    font-size: 0.95rem;
    font-weight: 700; 
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 8px;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    backdrop-filter: blur(5px);
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.5); 
    font-family: 'Poppins', sans-serif;
    letter-spacing: 0.5px;
}

.fixed-back-button:hover {
    background: linear-gradient(135deg, #FFD700 10%, #D4AF37 90%);
    color: #000000; 
    border-color: #FFD700;
    transform: translateX(-5px) scale(1.05);
    box-shadow: 0 8px 25px rgba(255, 215, 0, 0.5); 
}

.fixed-back-button:active {
    transform: translateX(-5px) scale(0.95);
}

.fixed-back-button i {
    font-size: 1rem;
    transition: transform 0.3s ease;
}

.fixed-back-button:hover i {
    transform: translateX(-3px);
}

.back-text {
    font-weight: 600;
}


/* ========================================================================= */
/* ENCABEZADO Y ANIMACIONES */
/* ========================================================================= */
.gallery-header {
    text-align: center;
    padding: 30px 20px;
    margin-bottom: 20px;
    background: linear-gradient(135deg, rgba(212, 175, 55, 0.1) 0%, rgba(255, 215, 0, 0.05) 100%);
    border-radius: 16px;
    border: 1px solid rgba(212, 175, 55, 0.2);
    animation: slideDown 0.6s ease-out;
    position: relative;
    overflow: hidden;
}

.gallery-header::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: linear-gradient(45deg, transparent, rgba(212, 175, 55, 0.1), transparent);
    animation: shimmer 3s infinite;
}

@keyframes shimmer {
    0% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
    100% { transform: translateX(100%) translateY(100%) rotate(45deg); }
}

@keyframes slideDown {
    from { opacity: 0; transform: translateY(-30px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes pulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.1); }
}

@keyframes rotate {
    0% { transform: rotate(0deg); }
    25% { transform: rotate(-10deg); }
    50% { transform: rotate(0deg); }
    75% { transform: rotate(10deg); }
    100% { transform: rotate(0deg); }
}

.team-logo-container {
    margin-bottom: 16px;
    animation: scaleIn 0.6s ease-out 0.2s backwards;
}

@keyframes scaleIn {
    from { opacity: 0; transform: scale(0.5); }
    to { opacity: 1; transform: scale(1); }
}

.team-logo {
    width: 80px;
    height: 80px;
    border-radius: 50%;
    object-fit: cover;
    border: 3px solid #D4AF37;
    box-shadow: 0 8px 24px rgba(212, 175, 55, 0.4);
    transition: all 0.3s ease;
}

.team-logo:hover {
    transform: scale(1.1) rotate(5deg);
    box-shadow: 0 12px 32px rgba(212, 175, 55, 0.6);
}

.gallery-title {
    font-size: 2rem;
    font-weight: 700;
    text-shadow: 0 0 5px rgba(212, 175, 55, 0.6), 0 0 10px rgba(212, 175, 55, 0.2); 
    background: linear-gradient(135deg, #D4AF37 0%, #FFD700 50%, #D4AF37 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 12px;
    animation: fadeInUp 0.6s ease-out 0.1s backwards;
}

.gallery-title i {
    -webkit-text-fill-color: #D4AF37;
    animation: pulse 2s ease-in-out infinite;
}

.gallery-subtitle {
    color: rgba(255, 255, 255, 0.6);
    font-size: 0.95rem;
    font-weight: 300;
    animation: fadeInUp 0.6s ease-out 0.2s backwards;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
}

.gallery-subtitle i {
    color: #D4AF37;
    animation: rotate 3s linear infinite;
}


/* ========================================================================= */
/* ACCIONES Y BÚSQUEDA */
/* ========================================================================= */
.gallery-actions {
    display: flex;
    gap: 12px;
    margin-bottom: 24px;
    flex-wrap: wrap;
    animation: slideUp 0.6s ease-out 0.3s backwards;
}

@keyframes slideUp {
    from { opacity: 0; transform: translateY(30px); }
    to { opacity: 1; transform: translateY(0); }
}

.action-button {
    flex: 1;
    min-width: 140px;
    padding: 12px 24px;
    border: none;
    border-radius: 12px;
    font-size: 0.95rem;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    font-family: 'Poppins', sans-serif;
    position: relative;
    overflow: hidden;
    z-index: 1; 
}

.action-button::before {
    content: '';
    position: absolute;
    top: 50%;
    left: 50%;
    width: 0;
    height: 0;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.1);
    transform: translate(-50%, -50%);
    transition: width 0.6s, height 0.6s;
    z-index: -1; 
}

.action-button:hover::before {
    width: 300px;
    height: 300px;
}

.action-button:active {
    transform: scale(0.95);
}

.cancel-button {
    background: rgba(255, 107, 107, 0.1);
    color: #ff6b6b;
    border: 1px solid rgba(255, 107, 107, 0.3);
}

.cancel-button:hover {
    background: rgba(255, 107, 107, 0.2);
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(255, 107, 107, 0.3);
}

.upload-button {
    background: linear-gradient(135deg, #D4AF37 0%, #FFD700 100%);
    color: #000000;
    box-shadow: 0 4px 15px rgba(212, 175, 55, 0.4);
}

.upload-button:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(212, 175, 55, 0.6); 
}

@keyframes rotateIcon {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(180deg); }
}

.upload-button:hover i {
    animation: rotateIcon 0.6s ease;
}

.search-section {
    margin-bottom: 24px;
    animation: slideDown 0.5s ease-out 0.2s backwards;
}

.search-container {
    position: relative;
    width: 100%;
}

.search-icon {
    position: absolute;
    left: 16px;
    top: 50%;
    transform: translateY(-50%);
    color: rgba(212, 175, 55, 0.6);
    font-size: 1rem;
    transition: all 0.3s ease;
}

.search-container:focus-within .search-icon {
    color: #D4AF37;
    transform: translateY(-50%) scale(1.1);
}

.search-input {
    width: 100%;
    padding: 14px 16px 14px 48px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(212, 175, 55, 0.2);
    border-radius: 12px;
    color: #ffffff;
    font-size: 0.95rem;
    font-family: 'Poppins', sans-serif;
    transition: all 0.3s ease;
}

.search-input:focus {
    outline: none;
    border-color: #D4AF37;
    background: rgba(255, 255, 255, 0.08);
    box-shadow: 0 0 10px rgba(212, 175, 55, 0.4); 
}

.search-input::placeholder {
    color: rgba(255, 255, 255, 0.4);
}


/* ========================================================================= */
/* FORMULARIO DE SUBIDA */
/* ========================================================================= */
.upload-form-section {
    margin-bottom: 32px;
}

.upload-card {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(212, 175, 55, 0.2);
    border-radius: 16px;
    padding: 28px;
    backdrop-filter: blur(10px);
    animation: slideDown 0.5s ease-out;
}

.upload-heading {
    font-size: 1.3rem;
    font-weight: 600;
    color: #D4AF37;
    margin-bottom: 24px;
    display: flex;
    align-items: center;
    gap: 10px;
    text-shadow: 0 0 3px rgba(212, 175, 55, 0.3);
}

.upload-options {
    display: flex;
    gap: 16px;
    margin-bottom: 24px;
}

.radio-label {
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 8px;
    padding: 20px;
    background: rgba(255, 255, 255, 0.03);
    border: 2px solid rgba(255, 255, 255, 0.1);
    border-radius: 12px;
    cursor: pointer;
    transition: all 0.3s ease;
}

.radio-label input[type="radio"] {
    display: none;
}

.radio-label i {
    font-size: 2rem;
    color: rgba(255, 255, 255, 0.5);
    transition: all 0.3s ease;
}

.radio-label span {
    font-size: 0.9rem;
    font-weight: 500;
    color: rgba(255, 255, 255, 0.7);
    transition: all 0.3s ease;
}

.radio-label:hover {
    border-color: rgba(212, 175, 55, 0.4);
    background: rgba(255, 255, 255, 0.05);
    transform: translateY(-2px);
}

.radio-label.active {
    border-color: #D4AF37;
    background: rgba(212, 175, 55, 0.1);
    transform: scale(1.02);
    box-shadow: 0 4px 15px rgba(212, 175, 55, 0.2);
}

.radio-label.active i {
    color: #D4AF37;
    transform: scale(1.1);
}

.radio-label.active span {
    color: #D4AF37;
}

.file-input-area {
    display: flex;
    flex-direction: column;
    gap: 20px;
}

.custom-file-upload {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 12px;
    padding: 32px;
    background: rgba(255, 255, 255, 0.02);
    border: 2px dashed rgba(212, 175, 55, 0.3);
    border-radius: 12px;
    cursor: pointer;
    transition: all 0.3s ease;
}

.custom-file-upload:hover {
    border-color: #D4AF37;
    background: rgba(212, 175, 55, 0.05);
    transform: scale(1.01);
}

.custom-file-upload:hover .upload-icon-container {
    transform: translateY(-5px);
}

.custom-file-upload input[type="file"] {
    display: none;
}

.upload-icon-container {
    font-size: 3rem;
    color: #D4AF37;
    transition: all 0.3s ease;
}

.upload-text {
    color: rgba(255, 255, 255, 0.7);
    font-size: 0.95rem;
    font-weight: 500;
}

.preview-container {
    width: 100%;
    animation: fadeIn 0.4s ease-out;
}

.preview-wrapper {
    width: 100%;
    border-radius: 12px;
    overflow: hidden;
    background: #000000;
    border: 2px solid rgba(212, 175, 55, 0.3);
    transition: all 0.3s ease;
}

.preview-wrapper:hover {
    border-color: #D4AF37;
    box-shadow: 0 8px 24px rgba(212, 175, 55, 0.3);
}

.preview-media {
    width: 100%;
    height: auto;
    display: block;
    max-height: 400px;
    object-fit: contain;
}

.description-container {
    position: relative;
}

.description-textarea {
    width: 100%;
    min-height: 100px;
    padding: 16px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(212, 175, 55, 0.2);
    border-radius: 12px;
    color: #ffffff;
    font-size: 0.95rem;
    font-family: 'Poppins', sans-serif;
    resize: vertical;
    transition: all 0.3s ease;
}

.description-textarea:focus {
    outline: none;
    border-color: #D4AF37;
    background: rgba(255, 255, 255, 0.08);
    box-shadow: 0 0 0 3px rgba(212, 175, 55, 0.1);
}

.description-textarea::placeholder {
    color: rgba(255, 255, 255, 0.4);
}

.char-count {
    position: absolute;
    bottom: 12px;
    right: 16px;
    font-size: 0.75rem;
    color: rgba(212, 175, 55, 0.6);
    pointer-events: none;
    font-weight: 500;
}

.submit-button {
    background: linear-gradient(135deg, #D4AF37 0%, #FFD700 100%);
    color: #000000;
    padding: 14px 32px;
    font-size: 1rem;
    font-weight: 600;
    box-shadow: 0 4px 15px rgba(212, 175, 55, 0.4);
}

.submit-button:hover:not(:disabled) {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(212, 175, 55, 0.5);
}

.submit-button:disabled {
    opacity: 0.5;
    cursor: not-allowed;
}


/* ========================================================================= */
/* FEED DE PUBLICACIONES */
/* ========================================================================= */
.gallery-feed-section {
    margin-top: 32px;
}

.posts-feed {
    display: flex;
    flex-direction: column;
    gap: 24px;
}

.post-card {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(212, 175, 55, 0.1); 
    border-radius: 16px;
    overflow: hidden;
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    animation: fadeIn 0.5s ease-out backwards;
    box-shadow: 0 0 0 0px transparent, inset 0 0 10px rgba(0, 0, 0, 0.5);
}

.post-card:nth-child(1) { animation-delay: 0.1s; }
.post-card:nth-child(2) { animation-delay: 0.2s; }
.post-card:nth-child(3) { animation-delay: 0.3s; }
.post-card:nth-child(4) { animation-delay: 0.4s; }
.post-card:nth-child(5) { animation-delay: 0.5s; }

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

/* ESTILO DEL INTERSECTION OBSERVER */
.post-card.is-visible { 
    border: 2px solid #FFD700; 
    box-shadow: 0 15px 40px rgba(212, 175, 55, 0.4), 
                inset 0 0 20px rgba(212, 175, 55, 0.3); 
    transform: translateY(-5px); 
    transition: all 0.6s cubic-bezier(0.25, 0.46, 0.45, 0.94); 
}

.post-card:hover {
    border: 2px solid #D4AF37; 
    box-shadow: 0 12px 32px rgba(212, 175, 55, 0.2), 
                inset 0 0 15px rgba(212, 175, 55, 0.2); 
    transform: translateY(-5px); 
}

.post-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 16px 20px;
    background: rgba(0, 0, 0, 0.2);
    transition: all 0.3s ease;
}

.post-card.is-visible .post-header {
    background: rgba(212, 175, 55, 0.15); /* Fondo dorado sutil en el encabezado */
}

.post-card:hover .post-header {
    background: rgba(212, 175, 55, 0.08); 
}

.post-user-info {
    display: flex;
    align-items: center;
    gap: 12px;
}

.user-avatar {
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: linear-gradient(135deg, #D4AF37 0%, #FFD700 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.5rem;
    color: #000000;
    border: 2px solid rgba(212, 175, 55, 0.3);
    transition: all 0.3s ease;
    overflow: hidden;
}

.post-card:hover .user-avatar {
    transform: scale(1.1) rotate(5deg);
    box-shadow: 0 4px 12px rgba(212, 175, 55, 0.4);
}

.avatar-image {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.user-details {
    display: flex;
    flex-direction: column;
    gap: 2px;
}

.user-name {
    font-size: 0.95rem;
    font-weight: 600;
    color: #ffffff;
    transition: all 0.3s ease;
    text-shadow: 0 0 2px rgba(255, 255, 255, 0.3); 
}

.post-card:hover .user-name {
    color: #D4AF37;
    text-shadow: 0 0 5px rgba(212, 175, 55, 0.6);
}

.post-time {
    font-size: 0.75rem;
    color: rgba(255, 255, 255, 0.5);
}

.post-options-button {
    background: none;
    border: none;
    color: rgba(255, 255, 255, 0.6);
    font-size: 1.2rem;
    cursor: pointer;
    padding: 8px;
    border-radius: 50%;
    transition: all 0.3s ease;
}

.post-options-button:hover {
    background: rgba(255, 255, 255, 0.1);
    color: #D4AF37;
    transform: scale(1.1);
}

/* ========================================================================= */
/* TEXTO DE LA PUBLICACIÓN (MODERNO, SERIO Y NÍTIDO - CORRECCIÓN) */
/* ========================================================================= */
.post-description {
    padding: 16px 20px; /* Un poco menos de padding para hacerlo más compacto */
    font-size: 0.95rem; /* Más compacto y nítido */
    line-height: 1.5; /* Espaciado ajustado para seriedad (menos 'airy') */
    color: #E0E0E0; /* Gris muy claro, más moderno que el blanco puro */
    font-weight: 300; /* Peso de fuente ligero para un look minimalista y profesional */
    letter-spacing: 0; /* Espaciado normal de letras */
    text-shadow: none; /* Eliminado el text-shadow para un aspecto más plano y moderno */
    transition: color 0.5s ease;
}

.post-description p {
    margin: 0;
    padding: 0;
}

.read-more-toggle {
    color: #FFD700; /* Dorado brillante */
    font-weight: 600;
    cursor: pointer;
    margin-left: 8px;
    text-decoration: underline; /* Usar subrayado para modernidad */
    text-underline-offset: 3px;
    transition: color 0.3s ease;
}

.read-more-toggle:hover {
    color: #ffffff; /* Blanco al pasar el mouse para mayor contraste */
}

/* ========================================================================= */
/* MEDIA (IMAGEN/VIDEO) */
/* ========================================================================= */
.post-media-wrapper {
    width: 100%;
    background: #000000;
    cursor: pointer;
    overflow: hidden;
    position: relative;
}

.media-overlay {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    background: rgba(212, 175, 55, 0.9);
    width: 60px;
    height: 60px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    opacity: 0;
    transition: all 0.3s ease;
    pointer-events: none;
    z-index: 10;
}

.media-overlay i {
    color: #000000;
    font-size: 1.5rem;
}

.post-media-wrapper:hover .media-overlay {
    opacity: 1;
    transform: translate(-50%, -50%) scale(1.1);
}

.media-container {
    width: 100%;
    position: relative;
}

.post-media {
    width: 100%;
    height: auto;
    display: block;
    max-height: 600px;
    object-fit: contain;
    transition: transform 0.3s ease;
}

.post-media-wrapper:hover .post-media {
    transform: scale(1.02); /* Ajustado a un zoom más sutil */
}


/* ========================================================================= */
/* ESTADO VACÍO Y CARGANDO */
/* ========================================================================= */
.no-posts-message {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 400px;
    padding: 40px;
}

.empty-state {
    text-align: center;
    color: rgba(255, 255, 255, 0.6);
    animation: fadeIn 0.8s ease-out;
}

.empty-state i {
    font-size: 5rem;
    color: rgba(212, 175, 55, 0.3);
    margin-bottom: 20px;
    animation: float 3s ease-in-out infinite;
}

@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-20px); }
}

.empty-state h3 {
    font-size: 1.4rem;
    font-weight: 600;
    color: rgba(255, 255, 255, 0.8);
    margin-bottom: 8px;
}

.empty-state p {
    font-size: 0.95rem;
    color: rgba(255, 255, 255, 0.5);
}

.loading-more-posts {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 10px;
    padding: 20px;
    color: #D4AF37;
}

/* El spinner ya está definido en la sección de loading-overlay */


/* ========================================================================= */
/* MODALES */
/* ========================================================================= */
.modal-overlay {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0, 0, 0, 0.85);
    backdrop-filter: blur(8px);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 1000;
    padding: 20px;
    animation: fadeIn 0.3s ease;
}

.modal-content {
    background: linear-gradient(135deg, #1a1a1a 0%, #0f0f0f 100%);
    border: 1px solid rgba(212, 175, 55, 0.3);
    border-radius: 20px;
    padding: 32px;
    max-width: 450px;
    width: 100%;
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.7);
    animation: slideUp 0.3s ease;
}

.modal-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 20px;
}

.modal-header i {
    font-size: 1.8rem;
    color: #ff6b6b;
    animation: pulse 2s ease-in-out infinite;
}

.modal-header h3 {
    font-size: 1.3rem;
    font-weight: 600;
    color: #ffffff;
}

.modal-message {
    font-size: 1rem;
    color: rgba(255, 255, 255, 0.8);
    margin-bottom: 20px;
    line-height: 1.6;
}

.modal-post-preview {
    background: rgba(255, 255, 255, 0.05);
    padding: 16px;
    border-radius: 12px;
    margin-bottom: 24px;
    border-left: 3px solid #D4AF37;
}

.modal-post-preview strong {
    color: #D4AF37;
    display: block;
    margin-bottom: 8px;
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.modal-post-preview span {
    color: rgba(255, 255, 255, 0.9);
    font-size: 0.95rem;
}

.modal-actions {
    display: flex;
    gap: 12px;
    justify-content: flex-end;
}

.modal-button {
    padding: 12px 24px;
    border: none;
    border-radius: 10px;
    font-size: 0.95rem;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s ease;
    display: flex;
    align-items: center;
    gap: 8px;
    font-family: 'Poppins', sans-serif;
}

.modal-button.cancel-button {
    background: rgba(255, 255, 255, 0.05);
    color: #ffffff;
    border: 1px solid rgba(255, 255, 255, 0.2);
}

.modal-button.cancel-button:hover {
    background: rgba(255, 255, 255, 0.1);
    transform: translateY(-2px);
}

.delete-button {
    background: linear-gradient(135deg, #ff6b6b 0%, #ee5a52 100%);
    color: #ffffff;
    box-shadow: 0 4px 15px rgba(255, 107, 107, 0.3);
}

.delete-button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(255, 107, 107, 0.4);
}

.media-modal-overlay {
    background: rgba(0, 0, 0, 0.95);
}

.media-modal-content {
    position: relative;
    max-width: 90vw;
    max-height: 90vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    animation: zoomIn 0.3s ease;
}

@keyframes zoomIn {
    from { opacity: 0; transform: scale(0.8); }
    to { opacity: 1; transform: scale(1); }
}

.close-media-button {
    position: absolute;
    top: -50px;
    right: 0;
    background: rgba(212, 175, 55, 0.2);
    border: 1px solid #D4AF37;
    color: #D4AF37;
    width: 48px;
    height: 48px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.5rem;
    cursor: pointer;
    transition: all 0.3s ease;
    backdrop-filter: blur(10px);
}

.close-media-button:hover {
    background: rgba(212, 175, 55, 0.3);
    transform: scale(1.1) rotate(90deg);
}

.enlarged-media-container {
    display: flex;
    justify-content: center;
    align-items: center;
    max-width: 100%;
    max-height: 90vh;
}

.enlarged-media {
    max-width: 100%;
    max-height: 90vh;
    object-fit: contain;
    border-radius: 12px;
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.8);
    border: 3px solid rgba(212, 175, 55, 0.4); 
}

/* ========================================================================= */
/* CARGA (LOADING) */
/* ========================================================================= */
.loading-overlay {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0, 0, 0, 0.9);
    backdrop-filter: blur(10px);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    z-index: 2000;
    gap: 20px;
}

.loading-spinner {
    width: 60px;
    height: 60px;
    border: 4px solid rgba(212, 175, 55, 0.2);
    border-top: 4px solid #D4AF37;
    border-radius: 50%;
    animation: spin 1s linear infinite;
}

@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

.loading-text {
    font-size: 1.1rem;
    color: #D4AF37;
    font-weight: 500;
    letter-spacing: 0.5px;
    animation: pulse 1.5s ease-in-out infinite;
}


/* ========================================================================= */
/* RESPONSIVE DESIGN (MEJORADO) */
/* ========================================================================= */
@media (max-width: 768px) {
    .fixed-back-button {
        top: 10px;
        left: 10px;
        padding: 10px 16px;
        font-size: 0.85rem;
    }

    .fixed-back-button .back-text {
        display: none; /* Oculta el texto en móviles para ahorrar espacio */
    }

    .fixed-back-button i {
        font-size: 1.2rem;
    }

    .gallery-main-content {
        padding: 12px;
        padding-top: 60px; /* Ajusta el padding para que el botón fijo no lo cubra */
    }

    .gallery-header {
        padding: 20px 16px;
    }

    .gallery-title {
        font-size: 1.5rem;
    }

    .gallery-actions {
        flex-direction: column;
    }

    .action-button {
        width: 100%;
    }

    .upload-card {
        padding: 20px;
    }

    .upload-options {
        flex-direction: column;
    }

    .modal-content {
        padding: 24px;
        margin: 20px;
    }

    .modal-actions {
        flex-direction: column;
    }

    .modal-button {
        width: 100%;
        justify-content: center;
    }

    .close-media-button {
        top: 10px;
        right: 10px;
    }
}
</style>