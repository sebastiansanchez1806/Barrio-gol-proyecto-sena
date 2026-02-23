<template>
  <div id="root">
    <div class="caja_principal5">
      <Principal></Principal>
    </div>

<<<<<<< HEAD:Frond-end/Barrio/src/App.vue
    <router-view v-slot="{ Component }">
      <KeepAlive :include="['PartidosCreados']">
        <component :is="Component" />
      </KeepAlive>
    </router-view>
  </div>
</template>

<script setup>
import Principal from './components/Principal.vue';
=======
import Principal from './components/vistas/Principal.vue';
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/App.vue
import 'leaflet/dist/leaflet.css';
import { useUsuarios } from './stores/usuario';

// Inicialización de tu store
const movieStore = useUsuarios(); 

// No se requiere código adicional aquí. La lógica de navegación 
// y persistencia ocurre en el template y en Partidos_creado.vue.

</script>

<style>
<<<<<<< HEAD:Frond-end/Barrio/src/App.vue
/* Estilo para el body */

=======
>>>>>>> b528a8b6586f820b9aebb21684c807b3bd85968e:frontend/src/App.vue
body {
  
background: 
  linear-gradient(rgba(0,  0, 0, 0.3), rgba(0, 0, 0, 0.3)), 
  url('../src/assets/imagenes/fondo.jpeg');
background-size: cover;
background-attachment: fixed;
background-position: center;
display: flex;
justify-content: center;
align-items: flex-start; 
width: auto;
height: auto;
padding: 0;
margin: 0;

}

@media (max-width: 320px) {
  
  body{
    width: 100%;
    height: 100%;
  }

}

</style>