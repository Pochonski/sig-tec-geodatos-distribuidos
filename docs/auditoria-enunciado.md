# Auditoría contra el enunciado - 28 de noviembre de 2026

**Conclusión:** no se encontraron pendientes funcionales en el alcance
revisado y la implementación pasó las pruebas descritas aquí. Tras aclarar
que el profesor no indicó un EPSG específico, se documentó EPSG:8908 como
referencia común elegida para SIG-TEC. Los archivos están preparados;
la entrega efectiva en Moodle sigue pendiente. Esta auditoría no garantiza
una nota de 100: la calificación cualitativa corresponde al profesor.

Se contrastaron las siete páginas y las imágenes del
[enunciado](../Tercer%20Proyecto%20Enunciado.pdf), el código, los informes
históricos, la instalación original y una instalación nueva extraída del ZIP
del commit `e3b4ac76acbbac7f8e70f03949d60ae5658deea0`.
Las [evidencias estructuradas](auditoria-evidencias-20261128.json) registran
el alcance, los resultados y la corrección aplicada durante la revisión.

## Matriz de cobertura

Los porcentajes son los pesos de la rúbrica; no son puntos ya otorgados.

| Rubro | Peso | Comprobación | Estado |
| --- | ---: | --- | --- |
| Arquitectura y modelo geográfico | 15 % | Cinco propietarios y un central; ocho capas con los atributos del modelo, tipos `Polygon`, `LineString` y `Point`, ID `BIGINT` global, campus y geometrías válidas. | Verificado; EPSG:8908 adoptado y documentado como decisión del proyecto. |
| Nodos y estructura PostGIS | 15 % | El ZIP arrancó seis bases nuevas con PostGIS, puertos distintos, volúmenes independientes y 40 semillas. | Verificado desde cero. |
| Replicación y vistas | 20 % | 40 casos SQL de cinco campus por ocho capas: altas, cambios, bajas, dos saltos, permisos y `ROLLBACK`. Reejecución de bootstrap después de editar y eliminar semillas y de ejecutar 2PC. | Verificado; datos, auditorías, secuencias y slots se conservaron. |
| QGIS y complemento | 20 % | 40 vistas del proveedor; CRUD y geometría en las ocho capas. Diez pruebas de contrato, ocho del complemento sin omisiones, siete de mapas y una de publicación de estilos. Autenticación de una cuenta sin campus incluida en el laboratorio de auditoría. | Verificado; validación manual previa del 27–28 de noviembre documentada. |
| Transacciones, respaldos y recuperación | 20 % | Cuatro casos de CLI, nueve de recuperación y operación idempotente en los cinco campus. Se volvieron a verificar los seis respaldos originales lógicos y físicos. PITR y reincorporación reales están acreditados por los informes históricos del laboratorio. | Verificado con el alcance de cada evidencia identificado. |
| Documentación y demostración | 10 % | Enlaces internos revisados, fuentes y licencia OSM, ZIP íntegro y video menor que diez minutos con capturas auténticas, voz sintética y subtítulos. | Archivos preparados; falta entrega en Moodle. |

## Hallazgo corregido

Al ejecutar `ops/test_recovery.py` desde el ZIP, **los nueve escenarios
pasaron**, pero la generación del informe terminó con error porque ejecutaba
`git rev-parse HEAD` en un directorio sin `.git`. Ese fallo hacía incorrecto
presentar todos los comandos como reproducibles directamente desde el ZIP.

El informe ahora lee el commit de `ENTREGA.txt` cuando no hay checkout. Si no
existe ninguna procedencia disponible, registra `base_commit: null` y lo
explica. No inventa una revisión ni modifica el protocolo 2PC. Se añadieron
tres pruebas de regresión y se volvieron a ejecutar los nueve escenarios en
la copia aislada: terminaron con código cero y guardaron el informe con
`source_type: zip`.

También se aclaró que las herramientas vigiladas de WAL, PITR y planificación
de reincorporación requieren un checkout Git por sus controles de rama o
referencias. La auditoría no eliminó esos controles para hacerlas funcionar
desde un archivo sin historial. Se actualizaron dos recomendaciones de la
documentación que todavía describían capturas pendientes o el perfil antiguo.

## Aclaración del CRS y cierre de entrega

La página 3 pide una referencia espacial común definida institucionalmente,
sin proporcionar un EPSG. Joseph confirmó el 28 de noviembre que no hubo
otra indicación del profesor. Para la implementación institucional simulada,
SIG-TEC adopta EPSG:8908 de forma expresa en [diseño](diseno.md), respaldado
por la documentación del IGN. La elección no acredita una política oficial
del TEC ni una aprobación docente; tampoco equivale a decir que el profesor
exige 8908. Las ocho capas usan ese SRID y la referencia OSM se transforma.
No se detectaron fallos de tipo geométrico o de SRID.

**Moodle sigue pendiente.** El ZIP y el video existen y están comprobados,
pero no hay constancia de su carga ni comprobante de entrega.

El PDF no exige aprobar por adelantado el caso concreto de renombre auditado
ni prohíbe las pruebas en un laboratorio aislado. Consultar al profesor sobre
ese escenario es prudente, pero no se presenta aquí como un requisito
adicional inventado. El 2PC está implementado y probado. Tampoco se exige un
inventario real completo de OSM, una aplicación web, una licencia de código
determinada o tres voces humanas en el video.

El video presenta capturas y resultados registrados; no es una grabación
continua de todos los procedimientos. El enunciado exige demostrar
arquitectura y funcionamiento, pero no prescribe ese formato continuo. La
claridad y suficiencia de la demostración forman parte de la evaluación
docente; la duración o una prueba automática no garantizan los puntos del
rubro.

## Conservación de la instalación original

La auditoría creó un proyecto Compose distinto en puertos 60430–60435 y
generó credenciales propias fuera de Git. Solo se adaptaron los puertos en
los arneses para ejecutar las pruebas existentes contra ese laboratorio.
Al terminar se detuvieron sus seis nodos, conservando volúmenes y evidencias.

La instalación `iiiproyectobasesii` conservó seis servicios saludables,
cinco filas por cada una de las ocho capas, cero transacciones preparadas,
archivado WAL activo sin fallos y las cinco cuentas del central con permisos
de consulta. La auditoría no restauró ni sustituyó sus nodos.
