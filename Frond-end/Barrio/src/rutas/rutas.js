import AboutUs from "@/components/AboutUs.vue";
import iniciosesion from "@/components/Iniciosesion.vue";
import Perfil from "@/components/Perfil.vue";
import Videohome from "@/components/videohome.vue";
import actualizar_perfil from "@/components/actualizar_perfil.vue";
import home from "@/components/home.vue";
import Contacto from "@/components/Contacto.vue";
import equipo from "@/components/equipo.vue";
import Eventos from "@/components/Eventos.vue";
import subir_video from "@/components/subir_video.vue";
import crearequipo from "@/components/crearequipo_form.vue";
import crearpartido from "@/components/crearpartido.vue";
import diegos from "@/components/diegos.vue";
import { createRouter,createWebHistory } from "vue-router";
import Torneos_guardado from "@/components/torneos_guardado.vue";
import Torneos_creados from "@/components/torneos_creados.vue";
import Perfiles from "@/components/perfiles.vue";
import Jugadores from "@/components/jugadores.vue";
import Invitar from "@/components/invitar.vue";
import Videos from "@/components/videos.vue"; // El componente Videos es el que maneja todo ahora
import Pagos from "@/components/pagos.vue";
import ganadortorneo from "@/components/ganadortorneo.vue";
import jugadorestorneo from "@/components/jugadorestorneo.vue";
import targetas from "@/components/targetas.vue";
import Galeria from "@/components/galeria.vue";
import Vender from "@/components/vender.vue";
import Creartorneo from "@/components/creartorneo.vue";
// Ya no necesitas importar One_video
import Stores from "@/components/stores.vue";
import Partidos_creado from "@/components/partidos_creado.vue";
import Sala_espera_partidos from "@/components/sala_espera_partidos.vue";
import Ganador_partido from "@/components/ganador_partido.vue";
import Resultados_partidos from "@/components/resultados_partidos.vue";
import Partidos_finalizados from "@/components/partidos_finalizados.vue";
import Inpeccion_equipo from "@/components/inpeccion_equipo.vue";
import Torneos_finalizados from "@/components/torneos_finalizados.vue";
import Torneo_sala_espera from "@/components/torneo_sala_espera.vue";
import Galeria_insepccion from "../components/galeria_insepccion.vue";
import Solicitud_teams from "@/components/solicitud_teams.vue";
import Torneoensorteo from "@/components/torneoensorteo.vue";
import statustorneos from "@/components/statustorneos.vue";
import Torneoscreador from "@/components/torneoscreador.vue";
import Centro_seguridad from "@/components/Centro_seguridad.vue";
import Reproduccion from "@/components/reproduccion.vue";
import Partidos_guardado from "@/components/partidos_guardado.vue";
import Pyt_fin from "@/components/pyt_fin.vue";
import ver_partidos from "@/components/ver_partidos.vue";
import Dar_resultados_torn from "@/components/dar_resultados_torn.vue";
import Historial_torneos from "@/components/historial_torneos.vue";
import Sorteo_espectador from "@/components/sorteo_espectador.vue";
import Torneo_espectador_sala from "@/components/torneo_espectador_sala.vue";
import Informacion_de_perfil from "@/components/informacion_de_perfil.vue";
import Olvide_contraseña from "@/components/olvide_contraseña.vue";
import Configuracion_equipo from "@/components/configuracion_equipo.vue";


const routes=[
    {
        path: '/contactanos',//sobre nosotros
        name: 'contactanos',
        component: AboutUs,
        
      },
      {
        path: '/videohome',//video de inicio
        name: 'videohome',
        component: Videohome,
        
      },
      {
        path: '/partidos_creados',//partidos ver los creados
        name: 'partidos_creados',
        component: Partidos_creado,
      },
      


        {
          path: '/sala_partidos/:id', // ← aquí está la diferencia
          name: 'sala_partidos',
          component: Sala_espera_partidos,
          props: true // opcional: pasa el id como prop
        },      
           {
          path: '/ver_partidos/:id', // ← aquí está la diferencia
          name: 'ver_partidos',
          component: ver_partidos,
          props: true // opcional: pasa el id como prop
        },  
      {
        path: '/iniciosesion',//form inicio de sesion
        name: 'iniciosesion',
        component: iniciosesion,
        
      },
      {
        path: '/Perfil',//perfil del usuario
        name: 'Perfil',
        component: Perfil,
        
      },
      {
        path: '/solicitud_teams',//perfil del usuario
        name: 'soliicitud_teams',
        component: Solicitud_teams,
        
      },
      {
        path: '/actualizar_perfil',//donde se actualiza
        name: 'actualizar_perfil',
        component: actualizar_perfil,
        
      },
      {
        path: '/home',//donde se ve la hora , ayuda, cerrar sesion y mas
        name: 'home',
        component: home,
        
      },
   {
        path: '/configuracion_equipo',//donde se ve la hora , ayuda, cerrar sesion y mas
        name: 'configuracion_equipo',
        component: Configuracion_equipo,
        
      },
      {
        path: '/contacto',//para enviar pqrs
        name: 'contacto',
        component: Contacto,
        
      },
    
      {
        path: '/torneos',// interfaz base de partidos torneos
        name: 'torneos',
        component: Eventos,
        
      },
      {
        path: '/equipos',//interfaz lider equipo
        name: 'equipos',
        component: equipo,
      },
      
      {
        path: '/videos',//tik tok barrio gol
        name: 'videos',
        component: Videos,
      },
      {
        path: '/videos/:id', // Ruta dinámica para un video individual
        name: 'one_video',
        component: Videos, // Usa el mismo componente Videos.vue
        props: true, // Esto pasa el 'id' a la prop del componente
      },
      {
        path: '/subirvideo',
        name: 'subirvideo',
        component: subir_video,
        
      },
      {
        path: '/creartorneo',
        name: 'creartorneo',
        component: Creartorneo,
        
      },
      {
        path: '/creacionequipo',
        name: 'creacionequipo',
        component: crearequipo,
        
      },
      {
        path: '/resultados_partidos/:id',
        name: 'resultados_partidos',
        component: Resultados_partidos,
        props: true 
      },
    
      {
        path: '/reproduccion/:id',
        name: 'reproduccion',
        component: Reproduccion,
        props: true
      },      
      {
        path: '/crearpartido',
        name: 'crearpartido',
        component: crearpartido,
      },
 
      {
        path: '/partido_finalizados',
        name: 'partidos_finalizados',
        component: Partidos_finalizados,
        
      },
      {
        path: '/ganador_partido/:id',
        name: 'ganador_partido',
        component: Ganador_partido,
        props: true
      },
      {
        path: '/diegos',
        name: 'diegos',
        component: diegos,
        
      },
      {
  path: '/statustorneos/:id_torneo',
  name: 'statustorneos',
  component: statustorneos,
  props: true 
},

      {
        path: '/torneo_guardado',
        name: 'torneo_guardado',
        component: Torneos_guardado,
      },
      {
        path: '/partidos_guardado',
        name: 'partidos_guardado',
        component: Partidos_guardado,
      },
      {
        path: '/eventos_guardado',
        name: 'eventos_guardado',
        component: Pyt_fin,
      },
      
      {
        path: '/torneo_sala_espera/:id_torneo', 
        name: 'torneo_sala_espera',
        component: Torneo_sala_espera,
        props: true,
      },      
      {
        path: '/torneo_creados',
        name: 'torneo_creados',
        component: Torneos_creados,
      },
      {
        path: '/torneos_finalizados',
        name: 'torneos_finalizados',
        component: Torneos_finalizados,
      },
      { path: '/perfiles/:documento',
        name: 'perfiles',
        component: Perfiles,
      },
      { path: '/inspeccion_equipo/:id',
        name: 'inspeccion_equipo',
        component: Inpeccion_equipo,
      },
      {
        path: '/jugadores',
        name: 'jugadores',
        component: Jugadores,
      },
      {
        path: '/Centro_seguridad',
        name: 'centro_seguridad',
        component: Centro_seguridad,
      },
      {
        path: '/invitar',
        name: 'invitar',
        component: Invitar,
      },
      {
        path: '/pay',
        name: 'pay',
        component: Pagos,
      },
      {
        path: '/torneoscreador/:id_torneo', 
        name: 'torneoscreador',
        component: Torneoscreador,
      },
      {
        path: '/gana',
        name: 'ganadortorneo', 
        component: ganadortorneo,
      },
       {
        path: '/sorteo',
        name: 'sorteo', 
        component: Torneoensorteo,
      },
      {
        path: '/sorteo_espectador',
        name: 'sorteo_espectador', 
        component: Sorteo_espectador,
        
      },
       {
  path: '/historial/:id',
  name: 'historial',
  component: Historial_torneos,
  props: true,
},
           {
      path: '/result_torneo/:id_enfrentamiento',
      name: 'result_torneo',
      component: Dar_resultados_torn,
      props: true, 
    },
      {
        path: '/jugadorestorneo',
        name: 'jugadorestorneo',
        component: jugadorestorneo,
      },
      {
        path: '/espectador_sala_torneo',
        name: 'espectador_sala_torneo',
        component: Torneo_espectador_sala,
      },
      {
        path: '/informacion_perfil',
        name: 'informacion_perfil',
        component: Informacion_de_perfil,
      },
      {
        path: '/targetas',
        name: 'targetas',
        component: targetas,
      },
      {
        path: '/olvide_contra',
        name: 'olvide_contra',
        component: Olvide_contraseña,
      },
      {
        path: '/galeria',
        name: 'galeria',
        component: Galeria
      },
      {
        path: '/galeria-insepccion/:id',
        name: 'GaleriaInsepccion',
        component: () => import('@/components/galeria_insepccion.vue')
      },      
      {
        path: '/stores',
        name: 'stores',
        component: Stores
      },
      {
        path: '/vendedor',
        name: 'vendedor',
        component: Vender
      }
];
const router=createRouter({
    history:createWebHistory(),
    routes,
    // 💡 Implementación de scrollBehavior para mantener la posición
    scrollBehavior(to, from, savedPosition) {
        if (savedPosition) {
            // Si hay una posición guardada (al volver)
            return savedPosition;
        } else {
            // Si no hay posición guardada (navegación nueva), ir al inicio
            return { top: 0, left: 0 };
        }
    },
})
export default router