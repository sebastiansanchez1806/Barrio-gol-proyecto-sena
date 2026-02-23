<template>
  <header class="header1">
    <div class="nav-item" @click="mostrarNombre('perfil')" @mouseenter="mostrarTooltip('Perfil')" @mouseleave="ocultarTooltip">
      <router-link class="link" to="/Perfil">
        <img class="api1" src="../assets/iconos header/perfil-del-usuario.png" alt="Perfil" />
      </router-link>
      <span v-if="seleccionado === 'perfil'" class="nav-label">Perfil</span>
      <div v-if="tooltipVisible" class="tooltip">Perfil</div>
    </div>

    <div class="nav-item" @click="mostrarNombre('home')" @mouseenter="mostrarTooltip('Inicio')" @mouseleave="ocultarTooltip">
      <router-link class="link" to="/home">
        <img class="api2" src="../assets/iconos header/hogar.png" alt="Home" />
      </router-link>
      <span v-if="seleccionado === 'home'" class="nav-label">Inicio</span>
      <div v-if="tooltipVisible" class="tooltip">Inicio</div>
    </div>

    <div class="nav-item" @click="mostrarNombre('torneos')" @mouseenter="mostrarTooltip('Torneos')" @mouseleave="ocultarTooltip">
      <router-link class="link" to="/torneos">
        <img class="api3" src="../assets/iconos header/torneo.png" alt="Torneo" />
      </router-link>
      <span v-if="seleccionado === 'torneos'" class="nav-label">Torneos</span>
      <div v-if="tooltipVisible" class="tooltip">Torneos</div>
    </div>

    <div class="nav-item" @click="mostrarNombre('equipos')" @mouseenter="mostrarTooltip('Equipos')" @mouseleave="ocultarTooltip">
      <router-link class="link" to="/equipos">
        <img class="api5" src="../assets/iconos header/clan.png" alt="Equipo" />
      </router-link>
      <span v-if="seleccionado === 'equipos'" class="nav-label">Equipos</span>
      <div v-if="tooltipVisible" class="tooltip">Equipos</div>
    </div>

    <div class="nav-item" @click="mostrarNombre('jugadores')" @mouseenter="mostrarTooltip('Jugadores')" @mouseleave="ocultarTooltip">
      <router-link class="link" to="/jugadores">
        <img class="api4" src="../assets/imagenes/personas.png" alt="Jugadores" />
      </router-link>
      <span v-if="seleccionado === 'jugadores'" class="nav-label">Jugadores</span>
      <div v-if="tooltipVisible" class="tooltip">Jugadores</div>
    </div>

    <div class="nav-item" @click="mostrarNombre('videos')" @mouseenter="mostrarTooltip('Videos')" @mouseleave="ocultarTooltip">
      <router-link class="link" to="/videos">
        <img class="api4" src="../assets/imagenes/video.png" alt="Videos" />
      </router-link>
      <span v-if="seleccionado === 'videos'" class="nav-label">Videos</span>
      <div v-if="tooltipVisible" class="tooltip">Videos</div>
    </div>

    <div class="nav-item" @click="mostrarNombre('tienda')" @mouseenter="mostrarTooltip('Tienda')" @mouseleave="ocultarTooltip">
      <router-link class="link" to="/stores">
        <img class="api4" src="../assets/imagenes/futbol.png" alt="Tienda" />
      </router-link>
      <span v-if="seleccionado === 'tienda'" class="nav-label">Tienda</span>
      <div v-if="tooltipVisible" class="tooltip">Tienda</div>
    </div>

    <div class="nav-item" @click="mostrarNombre('logo')" @mouseenter="mostrarTooltip('Logo')" @mouseleave="ocultarTooltip">
      <router-link class="link" to="/home">
        <img class="api8" src="../assets/imagenes/logo.png" alt="Logo" />
      </router-link>
      <span v-if="seleccionado === 'logo'" class="nav-label">Logo</span>
      <div v-if="tooltipVisible" class="tooltip">Logo</div>
    </div>
  </header>
</template>

<script setup>
import { ref } from 'vue'

const seleccionado = ref(null)
const tooltipVisible = ref(false)
const tooltipText = ref('')

function mostrarNombre(nombre) {
  seleccionado.value = seleccionado.value === nombre ? null : nombre
}

function mostrarTooltip(texto) {
  tooltipVisible.value = true
  tooltipText.value = texto
}

function ocultarTooltip() {
  tooltipVisible.value = false
}
</script>
<style scoped>
.loader {
width: fit-content;
height: fit-content;
background-color: rgb(58, 58, 58);
border-radius: 7px;
padding: 10px;
display: flex;
align-items: center;
justify-content: center;
position: relative;
cursor: pointer;
transition: 0.2s;
}

.loader:hover {
background-color: rgb(26, 26, 26);
}

.loader:hover svg {
color: white;
}
nav-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin: 5px;
  cursor: pointer;
  transition: transform 0.3s ease;
}
.tooltip {
  position: absolute;
  background-color: rgba(0, 0, 0, 0.75);
  color: white;
  padding: 5px;
  border-radius: 4px;
  font-size: 12px;
  margin-top: 5px;
  transition: opacity 0.3s;
  z-index: 10;
}
.nav-item:hover {
  transform: scale(1.05);
}

.nav-label {
  margin-top: 4px;
  font-size: 12px;
  color: #717171;
  font-weight: bold;
  font-family: 'Segoe UI', Tahoma, sans-serif;
  text-align: center;
}

.loader svg {
color: rgba(255, 255, 255, 0.651);
transform: scale(1.2);
transition: 0.2s;
}

.point {
position: absolute;
bottom: 5px;
left: 5px;
width: 6px;
height: 6px;
background-color: rgb(0, 255, 0);
border-radius: 25px;
display: flex;
align-items: center;
justify-content: center;
}

.point::before {
content: "";
position: absolute;
width: 1px;
height: 1px;
background-color: rgb(0, 255, 0);
border-radius: 25px;
animation: loop 1s 0s infinite;
}

.notification {
position: absolute;
left: 50%;
transform: translateX(-50%);
background-color: #333;
color: white;
padding: 8px;
border-radius: 5px;
white-space: nowrap;
display: none;
font-size: 12px;
z-index: 10;
top: 45px;
}

.loader:hover .notification {
display: block;
}

@keyframes loop {
0% {
  background-color: rgb(0, 255, 0);
  width: 1px;
  height: 1px;
}
100% {
  background-color: rgba(0, 255, 0, 0);
  width: 30px;
  height: 30px;
}
}
.header1 {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  padding: 0px 5px;
  z-index: 1000;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  height: auto;
  overflow: hidden;
  background: linear-gradient(to right, #000000, #4a4a4a); /* gris claro a medio */
  box-shadow: 0 10px 20px rgba(5, 5, 5, 0.2);
  border-bottom: 1px solid rgba(255, 215, 0, 0.2); /* línea dorada sutil */
}
.header1:hover {

  box-shadow: 0 12px 25px rgba(255, 255, 255, 0.1); /* sombra un poco más marcada */
  border-bottom: 1px solid rgba(255, 215, 0, 0.4); /* línea dorada un poco más visible */
}


.header1 h1, .header1 a {
  color: #fff;
  text-shadow: 0 0 3px #000;
  font-weight: bold;
}

/* Puedes agregar esto si tienes un logo o ícono */
.header1 .logo {
  color: #d4af37; /* toque dorado en el logo */
}




  .api1, .api2, .api3, .api4, .api5, .api6 {
    opacity: 0.85;
filter: invert(0.7) brightness(0.7) contrast(1);
    transition: transform 0.5s;
    height: 39px;
    width: auto;
    margin: 0 5px;
      filter: invert(0.95) brightness(0.95) contrast(1.1); 
  }
  

  .api8 {
    position: relative;
    height: 110px;
    width: auto;
    border-right: black;
    border-right-style: solid;
    border-right-width: 1px;
  }
  .api11 {
    position: relative;
    height: 110px;
    width: auto;

  }

  .api8:hover {
  animation: bounce 0.6s ease-in-out;
}

@keyframes bounce {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-10px); } 
}


  .api1:hover, .api2:hover, .api3:hover, .api4:hover, .api5:hover, .api6:hover {
    transform: scale(1.2);
  }


a.router-link-active,
a.router-link-exact-active {
  filter: invert(0.) brightness(0.20) contrast(1);
  text-decoration: none;
  padding: 8px 12px;
  border-radius: 12px;
  background-color: rgba(87, 87, 87, 0.8); /* gris translúcido */
  display: flex;
  justify-content: center;
  align-items: center;
  font-weight: bold;
  transition: background-color 0.3s ease, transform 0.2s ease;
  box-shadow: 0 0 30px rgb(90, 90, 90);
  border-bottom: #d4af37 4px solid;
}

  .link {
    display: inline-block;
    margin: 0;
    padding: 0;
  }
  .link:hover {
  background: none;
}



@media  (min-width: 320px ) and (max-width: 480px) {
  /* Estilos para pantallas con un ancho máximo de 480px */

  .api1, .api2, .api3, .api4, .api5, .api6 {

    transition: transform 0.5s;
    height:20px;
    width: auto;
  }

  .api8 {
    position: relative;
    height: 36px;
    width: auto;
    border-right: black;
    border-right-style: solid;
    border-right-width: 1px;
  }
}


@media (min-width: 481px) and (max-width: 600px) {
  /* Estilos para pantallas entre 481px y 600px */

  .api1, .api2, .api3, .api4, .api5, .api6 {

    transition: transform 0.5s;
    height:38px;
    width: auto;
  }

  .api8 {
    position: relative;
    height: 70px;
    width: auto;
    border-right: black;
    border-right-style: solid;
    border-right-width: 1px;
  }
}


@media (min-width: 601px) and (max-width: 768px) {

  .api1, .api2, .api3, .api4, .api5, .api6 {

    transition: transform 0.5s;
    height:38px;
    width: auto;
  }

  .api8 {
    position: relative;
    height: 70px;
    width: auto;
    border-right: black;
    border-right-style: solid;
    border-right-width: 1px;
  }
}


@media (min-width: 769px) and (max-width: 1024px) {
  /* Estilos para pantallas entre 769px y 1024px */

  .api1, .api2, .api3, .api4, .api5, .api6 {

    transition: transform 0.5s;
    height:38px;
    width: auto;
  }

  .api8 {
    position: relative;
    height: 70px;
    width: auto;
    border-right: black;
    border-right-style: solid;
    border-right-width: 1px;
  }
}


@media (min-width: 1025px) and (max-width: 1280px) {
  /* Estilos para pantallas entre 1025px y 1280px */

  .api1, .api2, .api3, .api4, .api5, .api6 {
    transition: transform 0.5s;
    height:38px;
    width: auto;
  }

  .api8 {
    position: relative;
    height: 70px;
    width: auto;
    border-right: black;
    border-right-style: solid;
    border-right-width: 1px;
  }
}

@media (min-width: 1281px) and (max-width: 1440px) {
  /* Estilos para pantallas entre 1281px y 1440px */
}



@media (min-width: 1441px) and (max-width: 1920px) {
  /* Estilos para pantallas entre 1441px y 1920px */
}

@media (min-width: 1921px) and (max-width: 2560px) {
  /* Estilos para pantallas entre 1921px y 2560px */
}

@media (min-width: 2561px) and (max-width: 3840px) {
  /* Estilos para pantallas entre 2561px y 3840px */
}


@media (min-width: 3841px) and (max-width: 5120px) {
  /* Estilos para pantallas entre 3841px y 5120px */
}
</style>

