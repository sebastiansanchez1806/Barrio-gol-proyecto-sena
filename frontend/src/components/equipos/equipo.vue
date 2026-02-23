<template>
  <header>
    <div class="d-none d-md-block">
      <Headerapp></Headerapp>
    </div>

    <div class="d-block d-md-none">
      <headermobile></headermobile>
    </div>
  </header>

  <div :key="movistore.usuario.equipo_tiene">
    
    <!-- ✅ Caso 1: Usuario SIN equipo (equipo_tiene === 0) -->
    <div v-if="movistore.usuario.equipo_tiene === 0">
      <div class="crear-equipo-container">
        <router-link to="/creacionequipo" class="boton-crear">
          + CREA TU EQUIPO
        </router-link>
      </div>
      
      <Equipos_container />
    </div>

    <!-- ✅ Caso 2: Usuario CON equipo (equipo_tiene > 0) -->
    <Equipo_lider v-else />

  </div>
</template>

<script>
import { watch, onMounted, onBeforeUnmount } from "vue";
import { useUsuarios } from "@/stores/usuario";
import Headerapp from "../layout/Headerapp.vue";
import headermobile from "../layout/headermobile.vue";
import Equipo_lider from "./equipo_lider.vue";
import Equipos_container from "./equipos_container.vue";
import { useRouter, useRoute } from "vue-router";

export default {
  components: {
    Headerapp,
    headermobile,
    Equipo_lider,
    Equipos_container,
  },
  setup() {
    const movistore = useUsuarios();
    const router = useRouter();
    const route = useRoute();

    // --- WebSocket para expulsión ---
    let ws = null;

    onMounted(() => {
      // 🎯 Conectar al WebSocket de FastAPI (puerto 8000)
      ws = new WebSocket("ws://localhost:8000/ws");
      
      ws.onopen = () => {
        console.log("🟢 Conectado al WebSocket de FastAPI");
      };

      ws.onmessage = (event) => {
        const mensaje = event.data;
        console.log("📩 Mensaje recibido:", mensaje);
        
        // Detectar si es un mensaje de expulsión
        // Formato: "expulsion:DOCUMENTO:NOMBRE"
        if (mensaje.startsWith("expulsion:")) {
          const partes = mensaje.split(":");
          const documentoExpulsado = partes[1];
          const nombreExpulsado = partes[2] || "Usuario";
          
          // Verificar si el expulsado soy yo
          if (documentoExpulsado === movistore.usuario.documento) {
            console.log("🔴 EXPULSIÓN: Has sido expulsado del equipo");
            
            // 🎯 Actualizar store ANTES de navegar
            movistore.expulsarDelEquipo();
            
            // ✅ Forzar actualización reactiva navegando primero
            router.push('/').then(() => {
              // Mostrar alerta después de navegar
              alert(`Has sido expulsado del equipo por el líder.`);
            });
          }
        }
      };

      ws.onerror = (error) => {
        console.error("❌ Error en WebSocket:", error);
      };

      ws.onclose = () => {
        console.log("🔴 WebSocket desconectado");
      };
      
      // Llamamos a verificarLider por si el usuario ya tenía el equipo cargado
      verificarLider(); 
    });

    onBeforeUnmount(() => {
      if (ws) {
        ws.close();
        console.log("🔌 WebSocket cerrado al desmontar componente");
      }
    });

    // --- Lógica de líder y watcher original ---
    const verificarLider = async () => {
      // Usamos el estado del store para saber si somos líder
      if (movistore.usuario.equipo_tiene !== 0) {
        // Al tener el chequeo en el store, simplemente llamamos la acción
        await movistore._verificarSiEsLider(movistore.usuario.documento);
      }
    };
    
    // Este watcher garantiza que si `equipo_tiene` cambia, se verifique la función de líder
    watch(
      () => movistore.usuario.equipo_tiene,
      (nuevoValor, valorAnterior) => {
        console.log("Watcher equipo_tiene:", valorAnterior, "->", nuevoValor);
        // Si tiene equipo, verifica si es líder
        if (nuevoValor !== 0) {
          verificarLider(); 
        } else {
          // Si el valor es 0, asegura que 'esLider' sea falso
          movistore.setUsuario({ ...movistore.usuario, esLider: false });
        }
      },
      { immediate: true } 
    );

    return {
      movistore,
    };
  },
  mounted() {
    // Fondo base con más profundidad espacial
    document.body.style.background = `
      radial-gradient(ellipse at 20% 30%, rgba(218, 165, 32, 0.12) 0%, transparent 50%),
      radial-gradient(ellipse at 80% 20%, rgba(128, 128, 128, 0.1) 0%, transparent 45%),
      radial-gradient(ellipse at 60% 70%, rgba(218, 165, 32, 0.08) 0%, transparent 40%),
      radial-gradient(ellipse at 30% 80%, rgba(169, 169, 169, 0.06) 0%, transparent 35%),
      linear-gradient(135deg, 
        #080808 0%, 
        #1a1a1a 20%, 
        #0f0f0f 40%, 
        #1f1f1f 60%, 
        #121212 80%, 
        #0a0a0a 100%
      )
    `;
    
    const spaceContainer = document.createElement('div');
    spaceContainer.style.cssText = `
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: -1;
    `;
    
    const numberOfGoldStars = 45;
    for (let i = 0; i < numberOfGoldStars; i++) {
      const star = document.createElement('div');
      const size = Math.random() * 3 + 1;
      const x = Math.random() * 100;
      const y = Math.random() * 100;
      const opacity = Math.random() * 0.8 + 0.3;
      const delay = Math.random() * 4;
      const duration = Math.random() * 3 + 3;
      
      star.style.cssText = `
        position: absolute;
        left: ${x}%;
        top: ${y}%;
        width: ${size}px;
        height: ${size}px;
        background: radial-gradient(circle, 
          rgba(218, 165, 32, ${opacity}) 0%, 
          rgba(255, 215, 0, ${opacity * 0.7}) 30%,
          rgba(218, 165, 32, ${opacity * 0.4}) 70%, 
          transparent 100%
        );
        border-radius: 50%;
        box-shadow: 0 0 ${size * 2}px rgba(218, 165, 32, ${opacity * 0.3});
        animation: goldTwinkle ${duration}s ease-in-out infinite;
        animation-delay: ${delay}s;
      `;
      
      spaceContainer.appendChild(star);
    }
    
    const numberOfSilverStars = 30;
    for (let i = 0; i < numberOfSilverStars; i++) {
      const star = document.createElement('div');
      const size = Math.random() * 2 + 0.5;
      const x = Math.random() * 100;
      const y = Math.random() * 100;
      const opacity = Math.random() * 0.6 + 0.2;
      const delay = Math.random() * 5;
      const duration = Math.random() * 4 + 4;
      
      star.style.cssText = `
        position: absolute;
        left: ${x}%;
        top: ${y}%;
        width: ${size}px;
        height: ${size}px;
        background: radial-gradient(circle, 
          rgba(192, 192, 192, ${opacity}) 0%, 
          rgba(128, 128, 128, ${opacity * 0.6}) 50%, 
          transparent 100%
        );
        border-radius: 50%;
        box-shadow: 0 0 ${size * 1.5}px rgba(192, 192, 192, ${opacity * 0.2});
        animation: silverTwinkle ${duration}s ease-in-out infinite;
        animation-delay: ${delay}s;
      `;
      
      spaceContainer.appendChild(star);
    }
    
    const numberOfDust = 60;
    for (let i = 0; i < numberOfDust; i++) {
      const dust = document.createElement('div');
      const size = Math.random() * 1 + 0.3;
      const x = Math.random() * 100;
      const y = Math.random() * 100;
      const opacity = Math.random() * 0.4 + 0.1;
      const delay = Math.random() * 8;
      
      dust.style.cssText = `
        position: absolute;
        left: ${x}%;
        top: ${y}%;
        width: ${size}px;
        height: ${size}px;
        background: rgba(169, 169, 169, ${opacity});
        border-radius: 50%;
        animation: dustFloat 8s linear infinite;
        animation-delay: ${delay}s;
      `;
      
      spaceContainer.appendChild(dust);
    }
    
    const numberOfGlints = 5;
    for (let i = 0; i < numberOfGlints; i++) {
      const glint = document.createElement('div');
      const x = Math.random() * 100;
      const y = Math.random() * 100;
      const delay = Math.random() * 10;
      
      glint.style.cssText = `
        position: absolute;
        left: ${x}%;
        top: ${y}%;
        width: 2px;
        height: 8px;
        background: linear-gradient(0deg, 
          transparent 0%, 
          rgba(218, 165, 32, 0.8) 50%, 
          transparent 100%
        );
        border-radius: 2px;
        opacity: 0;
        animation: glintFlash 12s ease-in-out infinite;
        animation-delay: ${delay}s;
      `;
      
      spaceContainer.appendChild(glint);
    }
    
    if (!document.getElementById('advancedSpaceStyle')) {
      const style = document.createElement('style');
      style.id = 'advancedSpaceStyle';
      style.textContent = `
        @keyframes goldTwinkle {
          0%, 100% { opacity: 0.3; transform: scale(1); }
          25% { opacity: 0.8; transform: scale(1.3); }
          50% { opacity: 1; transform: scale(1.5); }
          75% { opacity: 0.6; transform: scale(1.1); }
        }
        
        @keyframes silverTwinkle {
          0%, 100% { opacity: 0.2; transform: scale(1); }
          33% { opacity: 0.6; transform: scale(1.2); }
          66% { opacity: 0.8; transform: scale(1.1); }
        }
        
        @keyframes dustFloat {
          0%, 100% { opacity: 0.1; }
          50% { opacity: 0.4; }
        }
        
        @keyframes glintFlash {
          0%, 90%, 100% { opacity: 0; transform: scale(1); }
          5% { opacity: 1; transform: scale(1.2) rotate(45deg); }
          10% { opacity: 0.7; transform: scale(1) rotate(45deg); }
        }
      `;
      document.head.appendChild(style);
    }
    
    document.body.appendChild(spaceContainer);
    spaceContainer.id = 'advancedSpaceEffect';
  },

  unmounted() {
    document.body.style.background = "";
    
    const container = document.getElementById('advancedSpaceEffect');
    const style = document.getElementById('advancedSpaceStyle');
    
    if (container) container.remove();
    if (style) style.remove();
  }
};
</script>
<style scoped>
.crear-equipo-container {
  text-align: center;
  margin-bottom: 2rem;
  margin-top: 10rem;
}

.boton-crear,
.boton-crear2 {
  display: inline-block;
  color: black;
  font-weight: bold;
  padding: 1rem 1.5rem;
  border-radius: 12px;
  text-decoration: none;
  font-size: 1rem;
  transition: background 0.3s, transform 0.2s, box-shadow 0.3s;
  border: 2px solid black;
  text-transform: uppercase;
  font-family: 'Audiowide', cursive;
  position: relative;
  overflow: hidden;
  margin-top: 10%;
  max-width: 90%;
  box-sizing: border-box;
  word-wrap: break-word;
}

/* Estilo botón dorado */
.boton-crear {
  background-color: gold;
  box-shadow: 0 4px 10px rgba(255, 215, 0, 0.3);
}

.boton-crear:hover {
  background-color: #d4af37;
  transform: scale(1.1) rotate(-2deg);
  box-shadow: 0 6px 15px rgba(255, 215, 0, 0.7);
}

/* Estilo botón azul */
.boton-crear2 {
  background-color: rgb(0, 213, 255);
  font-size: 0.9rem;
  margin-left: 5%;
  box-shadow: 0 4px 10px rgba(0, 213, 255, 0.3);
}

.boton-crear2:hover {
  background-color: #6137d4;
  transform: scale(1.1) rotate(-2deg);
  box-shadow: 0 6px 15px rgba(0, 213, 255, 0.7);
}.invitar {
  display: inline-flex;
  justify-content: center;
  align-items: center;
  background: linear-gradient(45deg, #00bcd4, #0097a7); /* Azul agua marina */
  border: none;
  border-radius: 30px;
  width: auto;
  height: 60px;
  max-width: 80px;
  min-width: 60px;
  margin: 3vh auto;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
  transition: all 0.3s ease;
  margin-left: 20%;
}

.invitar .icono {
  width: 40px;
  height: 40px;
}

.invitar:hover {
  background: linear-gradient(45deg, #26c6da, #007c91); /* Azul más brillante para hover */
  transform: translateY(-4px);
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.2);
}

.invitar:active {
  transform: translateY(2px);
}

/* Efecto brillo animado */
.boton-crear::before,
.boton-crear2::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: rgba(255, 255, 255, 0.3);
  transform: skewX(-45deg);
  transition: left 0.5s;
}

.boton-crear:hover::before,
.boton-crear2:hover::before {
  left: 100%;
}

/* Contenedor de búsqueda */
.busqueda-container {
  display: flex;
  justify-content: center;
  flex-wrap: wrap;
  margin-bottom: 1rem;
}

/* Responsivo */
@media (max-width: 768px) {
  .boton-crear,
  .boton-crear2 {
    padding: 0.8rem 1.2rem;
    font-size: 0.95rem;
    margin-top: 10%;
    margin-left: 0;
  }

  .crear-equipo-container {
    margin-bottom: 1.5rem;
  }
}

@media (max-width: 480px) {
  .boton-crear,
  .boton-crear2 {
    width: 90%;
    font-size: 0.85rem;
    padding: 0.7rem 1rem;
    margin-top: 1rem;
  }

  .busqueda-container {
    flex-direction: column;
    align-items: center;
  }
}
</style>
