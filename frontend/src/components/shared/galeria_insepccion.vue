<template>
    <div class="team-gallery-wrapper">
        <div class="team-inspection-alert" v-if="showAlert">
            <i class="fas fa-exclamation-triangle alert-icon"></i>
            <p class="alert-message">
                Estás inspeccionando la galería del equipo. Solo lectura.
            </p>
        </div>

        <main class="gallery-main-content">
            <header class="gallery-header">
                <div class="team-logo-container" v-if="teamInfo.logo">
                    <img :src="teamInfo.logo" alt="Logo del equipo" class="team-logo" />
                </div>
                <h1 class="gallery-title">
                    <i class="fas fa-images"></i>
                    Galería De
                    {{ teamInfo.nombre || 'GALERÍA DEL EQUIPO' }}
                </h1>
            </header>

            <button class="fixed-back-button" @click="$router.go(-1)">
                <i class="fas fa-arrow-left"></i>
                <span class="back-text">Volver</span>
            </button>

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
                        <p v-else>No hay contenido en la galería de este equipo.</p>
                    </div>
                </div>
            </section>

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

            <div v-if="isLoading" class="loading-overlay">
                <div class="loading-spinner"></div>
                <p class="loading-text">Cargando...</p>
            </div>
        </main>
    </div>
</template>

<script>
<<<<<<< HEAD:Frond-end/Barrio/src/components/galeria_insepccion.vue
=======
import Headerapp from "../layout/Headerapp.vue";
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/components/shared/galeria_insepccion.vue
import axios from "axios";

export default {
    data() {
        return {
            posts: [],
            searchQuery: "",
            filteredPosts: [],
            showMediaModal: false,
            currentMedia: {},
            isLoading: false,
            teamInfo: {
                nombre: '',
                logo: ''
            },
            showAlert: true,
            VISUAL_CUTOFF: 80,
            currentPage: 0,
            pageSize: 10,
            hasMorePosts: true,
            isFetching: false,
            totalPosts: 0,
            observer: null,
            teamId: null,
            isUploading: false
        };
    },
    mounted() {
        // Obtener el ID del equipo de la URL
        this.teamId = this.$route.params.id;

        if (!this.teamId) {
            console.error("No se encontró el ID del equipo en la URL");
            return;
        }

        this.initIntersectionObserver();
        this.getTeamInfo().then(() => {
            this.getGaleria(true);
        });

        // Ocultar alerta después de 3 segundos
        setTimeout(() => {
            this.showAlert = false;
        }, 3000);

        // Configuración de estilos del body
        document.body.style.background = 'linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%)';
        document.body.style.backgroundAttachment = 'fixed';
        document.body.style.minHeight = '100vh';
        document.body.style.margin = '0';
        document.body.style.padding = '0';

        // Carga de hojas de estilo y scripts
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
            this.$refs.postCardRef?.forEach(card => { 
                this.observer.observe(card);
            });
        },
        async getGaleria(isInitialLoad = false) {
            if (!this.teamId) {
                console.warn("No se encontró un equipo asignado para cargar la galería.");
                this.posts = [];
                this.applyFilters();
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
                const url = `http://localhost:8000/galeria/${this.teamId}?skip=${skip}&limit=${limit}`;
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
            if (!this.teamId) {
                this.teamInfo = { nombre: 'Equipo', logo: '' };
                return;
            }

            try {
                const response = await axios.get(`http://localhost:8000/equipos/${this.teamId}/detalle`);
                const logoPath = response.data.equipo.logo;
                
                this.teamInfo = {
                    nombre: response.data.equipo.nombre,
                    logo: this.normalizeUrl(logoPath)
                };
            } catch (err) {
                console.error("Error al obtener información del equipo:", err);
                this.teamInfo = { nombre: 'Equipo', logo: '' };
            }
        },
        
        handleScroll() {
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
    font-family: 'Poppins', sans-serif; 
    min-height: 100vh;
    background: transparent;
    color: #ffffff;
}

.team-inspection-alert {
    position: fixed;
    top: 80px;
    left: 50%;
    transform: translateX(-50%);
    background: rgba(212, 175, 55, 0.15);
    border: 2px solid #D4AF37;
    border-radius: 12px;
    padding: 12px 20px;
    display: flex;
    align-items: center;
    gap: 10px;
    z-index: 100;
    max-width: 90%;
    animation: slideDownFade 3.5s ease-in-out forwards;
}

@keyframes slideDownFade {
    0% {
        opacity: 1;
        transform: translateX(-50%) translateY(0);
    }
    85% {
        opacity: 1;
        transform: translateX(-50%) translateY(0);
    }
    100% {
        opacity: 0;
        transform: translateX(-50%) translateY(-30px);
    }
}

.alert-icon {
    font-size: 1.2rem;
    color: #D4AF37;
}

.alert-message {
    color: #ffffff;
    font-size: 0.9rem;
    font-weight: 500;
    margin: 0;
}

.gallery-main-content {
    max-width: 680px;
    margin: 0 auto;
    padding: 20px;
    margin-top: 60px;
}


/* ========================================================================= */
/* BOTÓN VOLVER FIJO */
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


/* ========================================================================= */
/* BÚSQUEDA */
/* ========================================================================= */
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
    background: rgba(212, 175, 55, 0.15);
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


/* ========================================================================= */
/* TEXTO DE LA PUBLICACIÓN */
/* ========================================================================= */
.post-description {
    padding: 16px 20px;
    font-size: 0.95rem;
    line-height: 1.5;
    color: #E0E0E0;
    font-weight: 300;
    letter-spacing: 0;
    text-shadow: none;
    transition: color 0.5s ease;
}

.post-description p {
    margin: 0;
    padding: 0;
}

.read-more-toggle {
    color: #FFD700;
    font-weight: 600;
    cursor: pointer;
    margin-left: 8px;
    text-decoration: underline;
    text-underline-offset: 3px;
    transition: color 0.3s ease;
}

.read-more-toggle:hover {
    color: #ffffff;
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
    transform: scale(1.02);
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

.end-of-feed-message {
    text-align: center;
    padding: 40px 20px;
    color: rgba(212, 175, 55, 0.6);
    font-size: 0.95rem;
    animation: fadeIn 0.5s ease-out;
}


/* ========================================================================= */
/* MODAL MEDIA */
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
/* RESPONSIVE DESIGN */
/* ========================================================================= */
@media (max-width: 768px) {
    .fixed-back-button {
        top: 10px;
        left: 10px;
        padding: 10px 16px;
        font-size: 0.85rem;
    }

    .fixed-back-button .back-text {
        display: none;
    }

    .fixed-back-button i {
        font-size: 1.2rem;
    }

    .gallery-main-content {
        padding: 12px;
        padding-top: 60px;
    }

    .team-inspection-alert {
        top: 70px;
        font-size: 0.8rem;
        padding: 10px 15px;
    }

    .gallery-header {
        padding: 20px 16px;
    }

    .gallery-title {
        font-size: 1.5rem;
    }

    .close-media-button {
        top: 10px;
        right: 10px;
    }
}
</style>