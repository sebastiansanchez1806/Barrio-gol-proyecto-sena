<template>
  <nav class="navbar navbar-dark fixed-top navbar-personalizada">
  <div class="container-fluid">
    <a class="navbar-brand" href="#">Barrio Gol</a>
    <button class="navbar-toggler" type="button" data-bs-toggle="offcanvas" data-bs-target="#offcanvasDarkNavbar" aria-controls="offcanvasDarkNavbar" aria-label="Toggle navigation">
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="offcanvas offcanvas-end offcanvas-personalizado" tabindex="-1" id="offcanvasDarkNavbar" aria-labelledby="offcanvasDarkNavbarLabel">
  <div class="offcanvas-header">
    <h5 class="offcanvas-title text-white" id="offcanvasDarkNavbarLabel">Menú</h5>
    <button type="button" class="btn-close btn-close-white" data-bs-dismiss="offcanvas" aria-label="Close"></button>
  </div>
  
  <div class="offcanvas-body d-flex flex-column align-items-start">
    <router-link class="menu-link" to="/Perfil">
      <img class="menu-img" src="../assets/iconos header/perfil-del-usuario.png" alt="Perfil"> Perfil
    </router-link>

    <router-link class="menu-link" to="/home">
      <img class="menu-img" src="../assets/iconos header/hogar.png" alt="Home"> Home
    </router-link>

    <router-link class="menu-link" to="/torneos">
      <img class="menu-img" src="../assets/iconos header/torneo.png" alt="Torneo"> Torneos
    </router-link>

    <router-link class="menu-link" to="/equipos">
      <img class="menu-img" src="../assets/iconos header/clan.png" alt="Equipo"> Equipos
    </router-link>

    <router-link class="menu-link" to="/jugadores">
      <img class="menu-img" src="../assets/imagenes/personas.png" alt="Jugadores"> Jugadores
    </router-link>

    <router-link class="menu-link" to="/videos">
      <img class="menu-img" src="../assets/imagenes/video.png" alt="Videos"> Videos
    </router-link>

    <router-link class="menu-link" to="/stores">
      <img class="menu-img" src="../assets/imagenes/futbol.png" alt="Tienda"> Tienda
    </router-link>

    <router-link class="logo-link mt-4" to="/home">
      <img class="logo-img" src="../assets/imagenes/logo.png" alt="Logo">
    </router-link>
  </div>
</div>

    

  </div>
</nav>
     </template>
     <script setup>
     import 'bootstrap/dist/css/bootstrap.css'
     // PARA IMPORTAR EL CODIGO DE JAVASCRIPT DE BOOTSTRAP PARA COMPONENTES QUE LO REQUIERAN Y REACTIVOS 
      import 'bootstrap/dist/js/bootstrap.bundle.js'
     </script>
     
<style scoped>
  /* Estilo para el body */
  .offcanvas-personalizado {
  background-color: #000000 !important; /* Negro puro */
  color: white;
  margin-bottom: 20%;
  
}

  
  #cerrar_sesion_link {
    top: 35%;
    left: 0;
    width: 100%;
    height:100%;
    z-index: 1;
    background: transparent; 
    border: none; 
    
  }
.api8 {
    position: relative;
    height: 110px;
    width: auto;
    border-right: black;
    border-right-style: solid;
    border-right-width: 1px;
  }
  .api8:hover {
  animation: bounce 0.6s ease-in-out;
}
.navbar-personalizada {
  background-color: #000000; /* Fondo negro */
  border-bottom: 2px solid rgba(255, 217, 0, 0.574); /* Línea dorada */
  padding: 10px 20px;
  box-shadow: 0 0 2px rgb(255, 244, 32);
  
}

.navbar-personalizada .navbar-brand,
.navbar-personalizada .nav-link {
  color: white !important; /* Texto blanco */
  transition: color 0.3s ease;
  font-family: Georgia, 'Times New Roman', Times, serif;
}

.navbar-personalizada .nav-link:hover {
  color: gold !important; /* Dorado al pasar el mouse */
}
.menu-link {
  display: flex;
  align-items: center;
  color: white;
  font-weight: 500;
  text-decoration: none;
  padding: 10px 15px;
  border-radius: 8px;
  transition: all 0.3s ease;
  width: 100%;
}

.menu-link:hover {
  background-color: #1e1e1e; /* gris oscuro */
  color: gold;
  transform: translateX(5px);
}
.menu-link:active {
  background-color: #333333; /* un poco más oscuro */
  color: #ffd700; /* dorado intenso */
  transform: translateX(2px) scale(0.98);
}

.menu-img {
  filter: invert(1) brightness(1.2) contrast(1.2);
  width: 30px;
  height: 30px;
  margin-right: 10px;
}

.logo-link {
  align-self: center;
}

.logo-img {
  width: 100px;
  height: auto;
  margin-top: 20px;
  filter: drop-shadow(0 0 5px gold);
  transition: transform 0.3s ease;
}

.logo-img:hover {
  transform: scale(1.05);
}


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
         padding: 10px;
         z-index: 1000;
         background: linear-gradient(rgb(129, 126, 126), rgb(255, 255, 255));
         display: flex;
         align-items: center;
         justify-content: space-around;
         flex-wrap: wrap;
         height: auto;
         overflow: hidden;
     
       }
     
       
     
       .api1, .api2, .api3, .api4, .api5, .api6 {
         filter: drop-shadow(0 0 1px rgb(0, 0, 0));
         transition: transform 0.5s;
         height: 55px;
         width: auto;
         margin: 0 5px;
       }
       
     
     
       .api11 {
         position: relative;
         height: 110px;
         width: auto;
     
       }
     
 
     @keyframes bounce {
       0%, 100% { transform: translateY(0); }
       50% { transform: translateY(-10px); } 
     }
     
     
       .api1:hover, .api2:hover, .api3:hover, .api4:hover, .api5:hover, .api6:hover {
         transform: scale(1.2);
     
       }
     
     
       a.router-link-active, a.router-link-exact-active {
         color: inherit;
         text-decoration: none;
         background-color: none;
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
       .header1 {
         background: linear-gradient(rgb(56, 118, 103), rgb(255, 255, 255));
         width: 100%;
      
       }
       .api1, .api2, .api3, .api4, .api5, .api6 {
         filter: drop-shadow(0 0 1px rgb(0, 0, 0));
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
       .header1 {
         background: linear-gradient(rgb(56, 118, 103), rgb(255, 255, 255));
 
      
       }
       .api1, .api2, .api3, .api4, .api5, .api6 {
         filter: drop-shadow(0 0 1px rgb(0, 0, 0));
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
       /* Estilos para pantallas entre 601px y 768px */
       .header1 {
         background: linear-gradient(rgb(56, 118, 103), rgb(255, 255, 255));
      
       }
       .api1, .api2, .api3, .api4, .api5, .api6 {
         filter: drop-shadow(0 0 1px rgb(0, 0, 0));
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
       .header1 {
         background: linear-gradient(rgb(56, 118, 103), rgb(255, 255, 255));
      
       }
       .api1, .api2, .api3, .api4, .api5, .api6 {
         filter: drop-shadow(0 0 1px rgb(0, 0, 0));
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
       .header1 {
         background: linear-gradient(rgb(56, 118, 103), rgb(255, 255, 255));
      
       }
       .api1, .api2, .api3, .api4, .api5, .api6 {
         filter: drop-shadow(0 0 1px rgb(0, 0, 0));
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
     
     
     