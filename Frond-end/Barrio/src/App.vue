<template>
  <div id="root">
    <div class="caja_principal5">
      <Principal></Principal>
    </div>

    <router-view v-slot="{ Component }">
      <KeepAlive :include="['PartidosCreados']">
        <component :is="Component" />
      </KeepAlive>
    </router-view>
  </div>
</template>

<script setup>
import Principal from './components/Principal.vue';
import 'leaflet/dist/leaflet.css';
import { useUsuarios } from './stores/usuario';

// Inicialización de tu store
const movieStore = useUsuarios(); 

// No se requiere código adicional aquí. La lógica de navegación 
// y persistencia ocurre en el template y en Partidos_creado.vue.

</script>

<style>
/* Estilo para el body */

body {
  
background: 
  linear-gradient(rgba(0, 0, 0, 0.3), rgba(0, 0, 0, 0.3)), 
  url('../src/assets/imagenes/fondo.jpeg');
background-size: cover;
background-attachment: fixed;
background-position: center;
display: flex;
justify-content: center; /* Centrado horizontal */
align-items: flex-start; /* Centrado vertical */
width: auto;
height: auto;
padding: 0;
margin: 0;

}

@media (max-width: 320px) {
  /* Estilos para pantallas muy pequeñas */

  /* Estilo para el body */

  body{

    width: 100%;
    height: 100%;

  }

}

</style>