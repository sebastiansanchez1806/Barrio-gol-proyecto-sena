<template>
  <header>
    <div class="d-none d-md-block">
      <Headerapp></Headerapp>
    </div>
    <div class="d-block d-md-none">
      <headermobile></headermobile>
    </div>
  </header>
  <div class="profile-viewer">
    <div class="search-bar" :class="{ 'searching': searchQuery }">
      <input
        v-model="searchQuery"
        type="text"
        placeholder="Buscar por nombre, ciudad o posición..."
        class="search-input"
        @input="handleSearchInput"
      />
    </div>
    <div class="profiles" :class="{ 'search-active': searchQuery }">
      <template v-if="filteredProfiles.length > 0">
        <div
          v-for="profile in filteredProfiles"
          :key="profile.id"
          class="profile-card"
          :class="{
            'highlight': isHighlighted(profile.nombre),
            'single-match': filteredProfiles.length === 1
          }"
          @click="verPerfil(profile.documento)">
          <img
            :src="getImagenUrl(profile.imagen)"
            alt="Foto de perfil"
            class="profile-photo"
            @click.stop="openModal(getImagenUrl(profile.imagen))"
          />
          <div class="profile-info">
            <h3 class="tituloo" v-html="highlightName(profile.nombre)"></h3>
            <p class="profile-city">Ciudad: {{ profile.ciudad }}</p>
            <p class="profile-position">Posición: {{ profile.posicion }}</p>
          </div>
        </div>
        <div class="observer" ref="observer"></div>
      </template>
      <p v-else class="no-results">
        {{ searchQuery ? `No hay resultados para "${searchQuery}"` : 'Comienza a escribir para buscar...' }}
      </p>
    </div>
    <div v-if="loading" class="loading-spinner">Cargando...</div>
    
    <div v-if="isModalOpen" class="modal-overlay" @click="closeModal">
      <div class="modal-content">
        <img
          :src="selectedImage"
          alt="Imagen completa"
          class="modal-image"
        />
      </div>
    </div>
  </div>
</template>

<script>
import Headerapp from "../layout/Headerapp.vue";
import headermobile from "../layout/headermobile.vue";
import axios from "axios";
import { useUsuarios } from "@/stores/usuario";

export default {
  name: "ProfileViewer",
  components: {
    Headerapp,
    headermobile,
  },
  data() {
    return {
      searchQuery: "",
      profiles: [],
      isModalOpen: false,
      selectedImage: "",
      
      // NUEVAS PROPIEDADES PARA EL SCROLL INFINITO
      page: 1, // Página actual
      perPage: 20, // Cantidad de elementos por página (debe coincidir con el backend)
      hasMore: true, // Indica si hay más datos para cargar
      loading: false, // Indicador de carga
      observer: null, // Instancia del IntersectionObserver
    };
  },
  computed: {
    filteredProfiles() {
      // Si hay una búsqueda activa, filtramos los perfiles ya cargados
      if (this.searchQuery) {
        const normalizedQuery = this.removeAccents(this.searchQuery.toLowerCase());
        return this.profiles.filter(
          (profile) =>
            this.removeAccents(profile.nombre.toLowerCase()).includes(normalizedQuery) ||
            this.removeAccents(profile.ciudad.toLowerCase()).includes(normalizedQuery) ||
            this.removeAccents(profile.posicion.toLowerCase()).includes(normalizedQuery)
        );
      }
      // Si no hay búsqueda, mostramos todos los perfiles cargados
      return this.profiles;
    },
  },
  methods: {
    isHighlighted(name) {
      const normalizedQuery = this.removeAccents(this.searchQuery.toLowerCase());
      return normalizedQuery && this.removeAccents(name.toLowerCase()).includes(normalizedQuery);
    },
    highlightName(name) {
      if (!this.searchQuery) return name;
      const regex = new RegExp(`(${this.searchQuery})`, "gi");
      return name.replace(regex, '<span class="highlight-text">$1</span>');
    },
    verPerfil(documento) {
      this.$router.push(`/perfiles/${documento}`);
    },
    removeAccents(str) {
      return str.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    },
    openModal(imageUrl) {
      this.selectedImage = imageUrl;
      this.isModalOpen = true;
    },
    closeModal() {
      this.isModalOpen = false;
      this.selectedImage = "";
    },
    getImagenUrl(path) {
      return `http://127.0.0.1:8000/${path}`;
    },
    
    // NUEVAS FUNCIONES PARA EL SCROLL INFINITO
    async getUsuarios(reset = false) {
      if (this.loading || !this.hasMore) return;
      
      this.loading = true;
      const movistore = useUsuarios();
      
      // Si reset es true, reiniciamos la paginación y la lista
      if (reset) {
        this.page = 1;
        this.profiles = [];
        this.hasMore = true;
      }
      
      try {
        const skip = (this.page - 1) * this.perPage;  
        // CÓDIGO CORREGIDO
        const response = await axios.get(
          `http://localhost:8000/usuarios?documento_user=${movistore.usuario.documento}&skip=${skip}&limit=${this.perPage}`
        );
        
        const newProfiles = response.data;
        this.profiles = [...this.profiles, ...newProfiles];
        this.hasMore = newProfiles.length === this.perPage; // Si el array es más corto, no hay más datos
        this.page++;
        
      } catch (error) {
        console.error('Error al obtener los usuarios:', error);
        // Si hay un error, asumimos que no hay más datos para evitar bucles infinitos
        if (error.response && error.response.status === 404) {
          this.hasMore = false;
        }
      } finally {
        this.loading = false;
      }
    },
    
    // Función para manejar la búsqueda de manera óptima
    handleSearchInput() {
      // Si la búsqueda está activa, no hacemos nada con la paginación
      if (this.searchQuery) {
        this.hasMore = false; // Deshabilitamos la carga por scroll mientras se busca
      } else {
        // Si se borra la búsqueda, reiniciamos el scroll infinito
        this.hasMore = true;
        this.getUsuarios(true); // Reinicia la carga desde la página 1
      }
    },
    
    // Inicializa el IntersectionObserver
    initObserver() {
      // Desconecta el observador anterior si existe
      if (this.observer) {
        this.observer.disconnect();
      }
      
      this.observer = new IntersectionObserver(entries => {
        // Si el "sentinela" está visible en la pantalla
        if (entries[0].isIntersecting && !this.loading && this.hasMore && !this.searchQuery) {
          this.getUsuarios();
        }
      }, {
        root: this.$refs.viewer, // El contenedor con scroll
        rootMargin: '100px', // Cargar antes de llegar al final
        threshold: 0
      });
      
      // Observa el elemento 'observer'
      this.observer.observe(this.$refs.observer);
    }
  },
  watch: {
    // Escucha los cambios en searchQuery
    searchQuery(newVal) {
      if (!newVal) {
        this.profiles = []; // Limpia la lista si se borra la búsqueda
      }
    },
  },
  async mounted() {
    const movistore = useUsuarios();
    this.searchQuery = movistore.usuario.searchQuery || "";

    // Carga inicial de usuarios
    await this.getUsuarios();

    // Inicializa el observador después de la primera carga y si hay un contenedor de scroll
    if (this.$refs.observer && this.profiles.length > 0) {
      this.initObserver();
    }
  },
  beforeUnmount() {
    // Desconecta el observador para evitar fugas de memoria
    if (this.observer) {
      this.observer.disconnect();
    }
  },
};
</script>

<style scoped>
/* Estilos generales para el contenedor principal */
header {
  margin-bottom: 20%;
}

.profile-viewer {
  max-width: 1200px; /* Aumentado para PC */
  min-width: 900px; /* Aumentado para PC */
  max-height: 800px;
  min-height: 400px;
  width: 90%;
  margin: 5% auto;
  padding: 20px;
  font-family: Arial, sans-serif;
  background-color: #000000;
  border: 3px solid #d4af37;
  border-radius: 10px;
  box-shadow: 0 0 15px #d4af37;
  transition: box-shadow 0.3s ease-in-out;
  overflow-y: auto; /* Permite scroll vertical */
}

.profile-viewer:hover {
  box-shadow: 0 0 25px #d4af37;
}

/* Barra de búsqueda */
.search-bar {
  position: sticky;
  top: 0;
  z-index: 10;
  margin: -20px -20px 20px -20px;
  padding: 20px;
  background-color: #000000;
  border-bottom: 1px solid #d4af37;
}

.search-input {
  width: 100%;
  padding: 12px;
  font-size: 16px;
  border: 1px solid #d4af37;
  border-radius: 5px;
  background-color: #000000;
  color: #ffffff;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  transition: box-shadow 0.3s, border-color 0.3s;
  text-align: center;
}

.search-input::placeholder {
  color: rgba(255, 255, 255, 0.5);
}

.search-input:focus {
  border-color: #d4af37;
  box-shadow: 0 0 10px #d4af37;
  outline: none;
}

/* Lista de perfiles */
.profiles {
  display: flex;
  flex-direction: column;
  gap: 20px;
  padding-top: 50px; /* Para evitar que la barra de búsqueda tape el primer elemento */
}

/* Tarjeta de perfil */
.profile-card {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 15px;
  border: 2px solid #ffffff;
  border-radius: 10px;
  background: linear-gradient(to right, #1a1a1a, #2a2a2a);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
  transition: transform 0.3s, box-shadow 0.3s, background 0.3s;
  cursor: pointer;
}

.profile-card:hover {
  transform: translateY(-5px);
  background: linear-gradient(to right, #2a2a2a, #3a3a3a);
  box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2), 0 0 15px #d4af37;
}

.profile-card.highlight {
  border-color: #d4af37;
  background: linear-gradient(to right, #222222, #333333);
}

.profile-card.single-match {
  border-color: #d4af37;
  box-shadow: 0 0 20px #d4af37;
}

/* Foto de perfil */
.profile-photo {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #d4af37;
  cursor: pointer;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.profile-photo:hover {
  transform: scale(1.05);
  box-shadow: 0 0 15px #d4af37;
}

/* Información del perfil */
.profile-info {
  flex-grow: 1;
}

.tituloo {
  color: #d4af37;
  font-family: 'Georgia', 'Times New Roman', Times, serif;
  font-size: 1.2rem;
  margin: 0;
  text-shadow: 0 0 5px rgba(212, 175, 55, 0.5);
  text-transform: uppercase;
}

.tituloo:hover {
  color: rgba(212, 175, 55, 0.8);
}

.profile-city, .profile-position {
  font-size: 0.9rem;
  font-family: Georgia, 'Times New Roman', Times, serif;
  color: rgba(255, 255, 255, 0.6);
  margin: 0;
}

.highlight-text {
  color: #ffffff;
  background-color: #d4af37;
  padding: 0 5px;
  border-radius: 3px;
  font-weight: bold;
}

/* Sin resultados */
.no-results {
  text-align: center;
  color: rgba(255, 255, 255, 0.7);
  font-style: italic;
  margin-top: 20px;
  font-size: 1.2rem;
}

/* Modal de imagen */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background: rgba(0, 0, 0, 0.9);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  cursor: pointer;
}

.modal-content {
  position: relative;
  max-width: 90%;
  max-height: 90%;
}

.modal-image {
  max-width: 100%;
  max-height: 100%;
  border: 5px solid #ffffff;
  border-radius: 10px;
  box-shadow: 0 0 20px rgba(255, 255, 255, 0.5);
}

/* --- Media Queries para responsividad --- */
@media (max-width: 768px) {
  .profile-viewer {
    width: 95%; 
    min-width: unset; 
    max-width: unset;
    min-height: 300px;
    max-height: 600px;
    padding: 10px;
    margin-top: 50px; 
    margin-bottom: 50px;
  }
  
  .search-bar {
    margin: -10px -10px 10px -10px;
    padding: 10px;
  }

  .search-input {
    padding: 10px;
    font-size: 14px;
  }

  .profiles {
    gap: 15px; 
    padding-top: 40px; 
  }

  .profile-card {
    flex-direction: column;
    text-align: center;
    padding: 10px;
  }

  .profile-photo {
    width: 80px;
    height: 80px;
    margin-bottom: 5px;
  }

  .profile-info {
    text-align: center;
  }
  
  .tituloo {
    font-size: 1rem;
  }

  .profile-city, .profile-position {
    font-size: 0.8rem;
  }
}
</style>