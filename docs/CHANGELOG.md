# Historial de funcionamiento

Este historial registra cambios ya aplicados. El comportamiento vigente se
documenta en `CURRENT_SYSTEM.md` y los procedimientos en `OPERATIONS.md`.

## 2026-12-04 — Pausa nocturna de Render (1.18.0)

- GitHub Actions admite suspender la tienda de 04:00 a 05:00, hora de Buenos
  Aires, con reintentos de reactivación y verificación de `/healthz`.
- La programación queda desactivada hasta habilitarla en el Environment de
  producción. Staging admite una prueba manual del ciclo completo.

## 2026-12-04 — Ajuste de espaciado en la portada móvil (1.17.5)

- La descripción luce más cerca de los botones de portada. El control de
  pausa ocupa menos espacio visual y conserva su altura táctil de 44 px.

## 2026-12-04 — Ancho del video de portada en celular (1.17.4)

- La altura de la ventana adapta el degradado y los controles. El video
  ocupa el ancho disponible en proporción 9:16 hasta el límite de 700 px.

## 2026-12-04 — Portada, catálogo y fichas más compactos en celular (1.17.3)

- La navegación y la franja de envío ocupan menos altura en celular. El video
  conserva su encuadre y el acceso a Tienda aparece más arriba.
- Las tarjetas destacan la presentación, alinean cada precio con su medio de
  pago y ensanchan **Comprar** en celular. La ficha presenta el nombre antes
  de la foto en celular y alinea la foto con el encabezado en escritorio.
- El fondo crema continúa al desplazarse y WhatsApp deja visibles el stock,
  los precios y los controles de compra cuando coinciden con la burbuja en celular.

## 2026-12-03 — Paleta cálida y acceso al premio BAIOOC (1.17.2)

- El banner usa crema y dorado y presenta **Ver premio** como único enlace.

## 2026-12-03 — Banner claro para la medalla BAIOOC (1.17.1)

- La medalla se integra a un fondo crema y salvia con un acento dorado. Una
  máscara oculta el fondo negro de la imagen y conserva el arte del premio.

## 2026-12-03 — Medalla de oro BAIOOC 2026 (1.17.0)

- El inicio destaca el oro del blend RaSel con la medalla, una explicación
  breve de la cata a ciegas y accesos a la tienda y a la cobertura del premio.
- Tienda enlaza al reconocimiento desde una mención encima del catálogo.

## 2026-11-24 — Checkout, conciliación manual y disponibilidad (1.16.6)

- Cada ciclo del carrito recupera el pedido o la reserva existente al repetir
  el envío. Mercado Pago conserva la preferencia del mismo borrador.
- El comando y el admin comparten la conciliación. Los lotes priorizan reservas
  vencidas y los estados dudosos conservan el stock para revisión.
- El workflow de Meta admite una comprobación externa de catálogo con
  validación de frescura. La comprobación programada requiere activación.

## 2026-11-23 — Menos consultas de navegación y Meta (1.16.5)

- La analítica actualiza los totales diarios juntos, omite nuevas señales de
  visitas activas y ejecuta la limpieza por lotes cada quince minutos con tráfico.
- Carrito y checkout reutilizan las variantes cargadas. Volver a una pestaña
  conserva una cotización reciente mientras la promoción aplicable siga igual.
- El despachador evita diagnósticos duplicados y limita la limpieza automática
  a una ejecución cada 24 horas. La limpieza manual sigue disponible.

## 2026-11-23 — Límites de cómputo de Neon (1.16.4)

- La organización `rasel` pasó a Neon Launch y se activaron avisos de gasto
  mensual a USD 16 y USD 20.
- Producción autoescala de 0,25 a 1 CU y staging usa 0,25 CU fijos. Ambos
  se suspenden tras cinco minutos de inactividad.
- Se verificaron catálogo y checkout móvil en ambos entornos hasta el paso
  anterior al pago. El respaldo histórico sigue archivado.

## 2026-11-23 — Consultas de promociones y cuota de Neon (1.16.2)

- El regalo vencido detiene el refresco en el navegador. Su endpoint devuelve
  inactivo sin consultar PostgreSQL, también para pestañas antiguas.
- El estado de envío se consulta solo en páginas que lo usan. Se elimina la
  recarga inicial redundante del estado incluido en el HTML.
- La analítica omite la lectura de sesión en respuestas que no registran
  páginas ni etapas de compra.
- Se documenta cómo verificar errores de cuota y contrastar actividad de Neon,
  accesos de Render y ejecuciones internas durante un incidente.

## 2026-11-14 — Cartel de envío gratis sin fechas (1.16.1)

- El cartel de envío gratis en CABA muestra «Sin mínimo de compra». Las fechas
  se consultan desde «Ver condiciones».

## 2026-11-02 — Elegir cómo continuar después de agregar al carrito (1.16.0)

- Compra rápida y detalle confirman el producto, la presentación y la cantidad
  con acceso directo al checkout, seguir comprando y ver carrito. El contador
  cambia sin recargar la página ni perder el lugar en el catálogo.
- Confirmación accesible con foco en checkout, cierre visible, Escape, retorno
  del foco y controles táctiles; funciona desde 320 px y permite desplazarse en
  pantallas bajas. Sin JavaScript ofrece las mismas opciones en una página,
  con redirección posterior al POST para no repetirlo al actualizar.
- Se evita reenviar mientras hay una solicitud pendiente y se valida el stock
  acumulado. Ante pérdida de respuesta o espera agotada se invita a revisar el
  carrito antes de agregar otra vez. AddToCart conserva consentimiento y
  deduplicación también sin recargar; agregar no reserva stock ni crea pedidos.
- `promotion-gate` incorpora la prueba JavaScript de agregado: doble toque,
  errores, espera agotada y recuperación ante respuesta perdida.

## 2026-11-02 — Totales del carrito por medio de pago (1.15.3)

- El carrito identifica por separado efectivo/transferencia y tarjeta/Mercado
  Pago, antes y después de aplicar un cupón. Cada importe desglosa sus descuentos
  reales y efectivo/transferencia aparece primero, como en el catálogo.
- Precio base y subtotal de cada producto se distinguen de los totales finales;
  el envío y la elección del medio se confirman en checkout. Mercado Pago no se
  anuncia en el resumen si ese medio está deshabilitado.
- Registro operativo: el propietario habilitó y renombró el cupón productivo a
  **cyberrasel** (5%, 50 usos, ambas cajas y acumulable). La prueba pública
  verificó el descuento de ambas cajas, exclusión de botellas, regalo y envío
  CABA, sin crear pedidos ni consumir cupo. La semilla original conserva su nombre.

## 2026-11-02 — Condiciones de cybercajarasel11 (1.15.2)

- Configuración confirmada: 5%, 50 pedidos, ambas cajas (6 × 500 ml y
  9 × 250 ml), acumulable con efectivo/transferencia y sin fecha de cierre.
- Staging recibe dos cajas ficticias y el código habilitado para validación.
  Producción recibe un borrador deshabilitado asociado solo a las dos fichas
  verificadas; si el catálogo no coincide o es ambiguo, queda sin elegibilidad
  para revisión manual. No se crean productos ni se modifican precios/stock.
- Reejecutar la preparación conserva configuración, suspensiones y cupo
  administrados; no repone usos. Activar en producción requiere el despliegue
  aprobado y la revisión del cupón en su admin.

## 2026-11-02 — Carrito y cupones en celulares angostos (1.15.1)

- Cantidad y acciones del carrito se ajustan al ancho disponible sin dejar
  controles fuera de pantalla a 320 px.
- El código del cupón puede envolver y su importe permanece completo,
  sin separar el signo, la moneda y el monto entre líneas.

## 2026-11-02 — Cupones con cupo global por pedido (1.15.0)

- Cupones administrables por código, porcentaje, presentaciones, cupo, vigencia
  y acumulación. Un pedido descuenta todas sus cajas elegibles y consume un uso.
- Aplicación y retiro en carrito/checkout con conservación del formulario;
  desglose por medio de pago, envío, regalo y cupón, también sin JavaScript.
- Asignación transaccional del último uso, reservas MP, liberación idempotente
  al cancelar sin pago y revisión de cobros tardíos sin cupo disponible.
- Snapshots de código/importes en pedidos y borradores; emails, confirmaciones,
  admin y preferencia MP coinciden con el precio aceptado. Historial de usos y
  contadores disponibles/reservados/consumidos; roles operativos actualizados.
- Fixture exclusiva de staging con caja y cupón ficticios. No se crean ni
  habilitan cupones productivos por migración; no cambian accesos ni servicios.

## 2026-11-02 — Publicación de la promo en staging (1.14.3)

- Una migración publica la mini de regalo únicamente en el servicio conocido
  de staging y dentro de la semana de campaña, sin requerir acceso al admin.
- Se conserva la primera fecha de publicación y cualquier suspensión manual;
  reintentos no reinician la campaña. Producción y otros sitios no se activan.
- No cambia usuarios, contraseñas ni permisos. Se agregan pruebas de aislamiento
  de producción, fechas y conservación de la configuración existente.

## 2026-11-02 — Mini RaSel de regalo por Cyber Monday (1.14.0)

- Campaña administrable, apagada por defecto, desde su publicación hasta el
  final del 08/11 de Argentina: una mini de 28 ml por pedido, sin mínimo,
  acumulable, para todos los medios habilitados y entrega o retiro.
- Franja pública, bloque del inicio con la foto original, regalo automático en
  carrito y checkout, y constancia histórica en confirmaciones, emails y admin.
- Pedidos offline y borradores MP guardan el beneficio al confirmar checkout;
  la aprobación posterior lo conserva una sola vez, sin cambiar importes.
- Cierre automático, refresco de pestañas y reconfirmación cuando cambia la
  oferta, preservando datos y evitando reservas o pedidos con condiciones viejas.
- Migraciones aditivas, pruebas de fechas/pagos/historial y validación móvil.

## 2026-10-21 — Portada sin rótulo de ubicación (1.13.2)

- Se retiró “Andalgalá, Catamarca” de la parte superior del inicio en celular
  y escritorio, para evitar que se interprete como una limitación del área de
  venta o entrega. El origen se conserva en la sección institucional del inicio.
- El control de pausa del video móvil sube al borde superior, sin dejar el
  espacio reservado para el rótulo anterior.
- En celulares de 320 px el logo se adapta al ancho disponible para que el
  carrito y el menú no desborden la pantalla.

## 2026-10-05 — Validación real del despachador automático (1.13.1)

- Secrets y variables separados configurados en GitHub; las políticas admiten
  solo `main` en `meta-production` y `bundle_work` en `meta-staging`. No se
  modificó el Environment de aprobación humana.
- Actions envió únicamente la orden sintética #9 de staging, creada mediante
  checkout consentido y confirmación simulada de pago. Meta recibió ARS 900
  una vez, un intento y `events_received_1`. El candidato `4e3e9b2` (1.13.0)
  quedó Live en staging. Sin cobro real ni envíos productivos/históricos.
- Check Django, 41 pruebas de marketing (dos de concurrencia omitidas en
  SQLite), 14 pruebas de scripts y actionlint correctos. Sin cambios visibles.
- Automatización productiva pausada hasta promoción aprobada, deploy y
  actualización del SHA operativo; los secretos ya están preparados.

## 2026-10-05 — Despacho automático de Purchase con GitHub Actions (1.13.0)

- Workflow cada quince minutos, sin cron/worker pago en Render. Environments
  con secretos y ramas separados; producción queda pausada hasta publicar,
  desplegar y fijar el SHA aprobado. Validación de staging limitada a una orden
  sintética y código de prueba.
- Se reutiliza la cola persistente, sin llamadas a Meta en pagos ni backfill.
  Se valida SHA, rama, huella de DB, TLS y modo de prueba; ejecuciones
  simultáneas bloqueadas por entorno y reclamos persistentes.
- `--fail-on-problems` convierte errores y atrasos de entrega en runs fallidos,
  conservando reintentos, importes y pagos. Diagnósticos sin secretos ni PII;
  notificaciones nativas de Actions sujetas a las preferencias del responsable.
- Documentados activación, pausa, cambio de SHA, revisión de ejecuciones y la
  limitación de sesenta días sin actividad de GitHub. Sin cambios visibles.

## 2026-10-05 — Token CAPI configurado y Purchase de prueba recibido

- Configuración operativa, sin cambios en el código productivo: token privado
  y CAPI habilitados en producción y staging; código de prueba solo en staging.
  Redeploy productivo del commit aprobado `560dcfd` (1.11.1) verificado Live.
- Orden sintética #8 de staging: creada con consentimiento, sin Purchase
  pendiente de pago, confirmada como simulación desde el admin y recibida por
  Meta una sola vez, ARS 900 después de descuento. Repetir el envío no generó
  otra solicitud. Sin cobro real ni envíos productivos o históricos.
- Documentada la operación desde un entorno externo a Render Free, que no
  ofrece Shell/SSH ni tareas One-Off. Activación y redeploy no despachan la
  cola; continúan siendo necesarias las ejecuciones manuales y sus reintentos.

## 2026-10-05 — Botones móviles separados de WhatsApp (1.12.5)

- La burbuja flotante se oculta mientras los botones de la portada móvil están
  visibles y reaparece después, para que la franja de promoción no cause una
  superposición con «Quiénes somos». No afecta escritorio ni otras páginas.
- Sin JavaScript, el inicio móvil omite la burbuja y conserva el enlace de
  WhatsApp de compras mayoristas.
- Verificadas pausa/reanudación, pausa fuera de pantalla y reaparición de
  WhatsApp al dejar atrás los botones; `manage.py check` y 43 pruebas de `shop`
  correctos.

## 2026-10-05 — Información comercial sobre la mesa del video móvil (1.12.4)

- Título y botones sobre la zona de mesa con degradado crema; origen arriba,
  descripción y beneficios debajo. Se conserva el video completo sin recortes
  ni deformación, con un límite de altura de 700 px y centrado cuando corresponde.
- Botones en dos columnas con tamaño táctil de 50 px, tipografía móvil ajustada
  y pausa/reanudación arriba a la izquierda, separada del texto y de WhatsApp.
- Escritorio conserva la foto y la disposición actual de su contenido.
- Verificado en Chrome a 360, 390, 430, 768, 769 y 1280 px, sin desbordes;
  a 390 px, el acceso a tienda sube aproximadamente 416 px respecto de la
  portada anterior. Fotograma comprobado sin scripts, con movimiento reducido
  y ahorro de datos simulados. `manage.py check`, las 248 pruebas Django
  (ocho omitidas por requerir PostgreSQL) y las tres suites JavaScript correctos.

## 2026-10-04 — Control del video separado de WhatsApp (1.12.3)

- Control de pausa/reanudación ubicado en la esquina inferior izquierda del
  video vertical para evitar su superposición con WhatsApp cuando aparece
  una franja sobre la portada. Conserva el tamaño táctil de 44 px.

## 2026-10-04 — Proporciones originales del video móvil (1.12.2)

- Corregida la deformación causada al convertir el MOV a 1280 × 720: el
  archivo guarda cuadros horizontales con una rotación de 90° y su orientación
  visible es vertical. La conversión anterior forzaba esa escena vertical a
  16:9 y ensanchaba la imagen.
- MP4 regenerado respetando la rotación, en 720 × 1280, proporción 9:16 y
  píxeles cuadrados, con un peso de 530 KB. Fotograma, dimensiones HTML y
  contenedor móvil actualizados a la misma proporción, mostrando la escena
  completa. Se conservan los textos debajo, la reproducción y sus alternativas.
- Verificados metadatos de orientación, tamaño y píxeles cuadrados; en Chrome
  el video y su contenedor coinciden en 9:16 a 360, 390, 430 y 768 px, sin
  desbordes. Fotograma sin JavaScript comprobado visualmente. `manage.py check`
  y las 43 pruebas existentes de `shop` correctos.

## 2026-10-04 — Límite del encabezado compacto (1.12.1)

- Extendida la navegación compacta hasta 1279 px después de detectar un
  desborde a 1201 px en la validación de staging. Desde 1280 px se conserva la
  navegación completa. La portada sigue diferenciando video/foto a 768/769 px.

## 2026-10-04 — Video completo en la portada móvil (1.12.0)

- Hasta 768 px, video 16:9 completo con el contenido comercial debajo sobre
  fondo crema. Escritorio conserva la foto original desde 769 px.
- MP4 H.264 de 1280 × 720, sin audio, de unos doce segundos y 558 KB; fotograma
  WebP de 34 KB. Ambos usan los archivos estáticos existentes.
- Reproducción automática en bucle dentro de la página, pausa/reanudación
  accesible y pausa al salir de pantalla o al ocultar la pestaña. Imagen
  alternativa sin JavaScript, ante errores o bloqueo del navegador; movimiento
  reducido y ahorro de datos informado evitan descargar el video. Escritorio
  tampoco descarga el video ni el fotograma móvil.
- Menú compacto hasta 1200 px para corregir el desborde previo del encabezado
  en anchos intermedios, sin modificar el corte de la portada.
- Verificación local: `manage.py check`, 248 pruebas Django (ocho omitidas por
  requerir PostgreSQL), tres suites JavaScript y `collectstatic` correctos.
  Chrome validado a 360, 390, 430, 768, 769 y 1280 px, pausa/reanudación,
  navegación y compra rápida hasta carrito; alternativas probadas con
  movimiento reducido, ahorro de datos, bloqueo y fallo de video simulados.
  La reproducción en Safari de iPhone y Chrome de Android reales requiere
  comprobación en esos dispositivos.

## 2026-10-04 — Estado operativo de Meta Pixel y CAPI (1.11.1)

- Documentación actualizada con el despliegue aprobado del PR #18: píxel
  habilitado en staging y producción 1.11.0, migraciones aplicadas, HTTP 200 y
  consentimiento inicial sin aceptación. Auto-Deploy productivo continúa apagado.
- Las 248 pruebas pasaron en PostgreSQL sin omisiones; las tres suites
  JavaScript también pasaron. CAPI continúa desactivada por falta de token;
  la recepción real en Meta requiere validación del responsable.
- Cambio documental compatible; preserva el comportamiento de la integración.

## 2026-10-04 — Meta Pixel y Purchase por CAPI, apagados por defecto (1.11.0)

- Publicado mediante PR #18 con aprobación personal y checks verdes, seguido
  de deploy manual productivo del commit `8fef46a`. El píxel se habilitó mediante
  configuración de cada entorno; CAPI sigue apagada. No se enviaron pedidos
  históricos ni se validó todavía recepción productiva en el conjunto real.
- Aviso opcional mobile-first con **OK, aceptar**, **Rechazar** y preferencias;
  aceptación firmada por 180 días, retiro, cancelación de pendientes y privacidad
  actualizada. Comprar y la analítica propia no dependen de aceptar Meta.
- Código oficial del píxel y eventos públicos con IDs de variantes, ARS y
  acciones confirmadas. Admin, staff, endpoints y páginas privadas excluidos;
  reclamos únicos para carrito/checkout sin repeticiones por recarga.
- Contexto consentido y snapshots en checkout/MP, primera fecha de cobro y cola
  transaccional con Purchase único común a MP y cobros offline. No hay eventos
  históricos ni Purchase de navegador; IP omitida por confianza de proxies
  aún no verificada. Valores finales incluyen descuentos y envío cobrado.
- CAPI v26.0 mediante comando manual, apagada sin token. Reclamos recuperables,
  reintentos temporales limitados, modo de prueba congelado, diagnóstico sin
  secretos, revisión de fallos y retención de contexto/payloads/auditoría.
- Migraciones aditivas, pruebas Django/JavaScript y cobertura de marketing
  incorporada al promotion-gate; guía de activación y Probar eventos.
- Verificación local: 248 pruebas Django pasan, con ocho omitidas por requerir
  bloqueos de PostgreSQL; tres suites JavaScript, checks y migraciones sin
  diferencias. Recorrido mobile a 390 y 360 px y aviso en escritorio con SDK
  simulado. El promotion-gate completó las 248 pruebas en PostgreSQL sin
  omisiones; la recepción real en Meta requiere la prueba controlada documentada.

## 2026-10-04 — Campañas programadas de envío gratis en CABA (1.10.0)

- Admin de campañas con fechas argentinas, publicación e historial permanentes,
  permisos de Operador/Solo lectura y bloqueo de activaciones superpuestas.
- Envío gratis temporal exclusivo para CABA, sin mínimo y acumulable; se
  conservan las tarifas de Moreno y demás zonas. Cotización firmada y
  revalidación transaccional con reconfirmación cuando falta o cambia.
- Snapshots en pedidos y reservas MP, filtros de campaña y ahorro adicional.
  Pagos posteriores, conciliación y emails conservan el beneficio obtenido.
- Franja mobile-first crema/oliva, condiciones por campaña, estados públicos,
  actualización al vencer o volver a pestañas, ajuste de Envíos/Términos,
  integración analítica y respuestas comerciales sin caché.
- Migraciones aditivas sin campañas activadas, pruebas de fechas, cobertura,
  checkout, pagos tardíos, concurrencia PostgreSQL y respuestas AJAX desordenadas.
  No se agregan datos fiscales ni se corrige el reintento MP tras el 503 inicial.

## 2026-09-17 — Fixtures de analítica en PostgreSQL (1.9.1)

- Las pruebas de cobertura histórica y retención crean explícitamente los
  registros únicos de medición con el mismo identificador que utiliza la
  aplicación. Evita depender de secuencias que PostgreSQL no reinicia al
  deshacer cada prueba. No cambia el comportamiento de los reportes.

## 2026-09-16 — Calidad del tráfico y atribución de compras (1.9.0)

- Filtros compartidos para visitas, actividad y atribución: clientes automatizados,
  monitoreo, precargas y staff. Descartes diarios por motivo solo para páginas
  públicas; health check continúa sin escrituras analíticas.
- Reportes con visitas filtradas y con actividad, porcentaje sobre la nueva
  metodología, ambas series de evolución y cobertura histórica explícita.
  Señales propias con CSRF y token por página, idempotentes y sin extender visitas.
- Último origen externo de 30 días en cookie firmada; snapshots opcionales en
  pedidos y borradores que sobreviven a pagos asincrónicos. Tabla de compras por
  origen según estado financiero actual, con totales reconciliados y sin atribuir
  pedidos históricos ni prometer identificación de personas.
- Migraciones aditivas y limpieza por lotes de atribución técnica a doce meses;
  se mantienen los pedidos y el detalle de visitas a 90 días. Privacidad y
  documentación operativa actualizadas. Verificación de monitores pendiente de
  acceso autenticado a sus paneles.

## 2026-09-07 — Exclusión de comprobaciones de Render (1.8.1)

- La medición excluye también agentes HTTP automatizados con guion o guion
  bajo en su nombre, incluido Go-http-client usado por las comprobaciones de
  Render. Se agrega cobertura de regresión para evitar visitas de despliegue.

## 2026-09-07 — Reportes de visitas y compras (1.8.0)

- Admin: nueva sección Reportes para administrador, Operador y Solo lectura,
  diseñada para celular, con filtros diarios y mensuales, visitas, páginas,
  etapas de compra, fichas consultadas, procedencia, dispositivos y ventas netas.
- Medición propia en Django: sesiones de 30 minutos, exclusión de staff y bots
  reconocibles, etapas idempotentes y fallas aisladas del checkout. Sin scripts
  externos, identificación entre dispositivos ni atribución de ventas a campañas.
- Persistencia: migración aditiva de tablas de analítica, 90 días de detalle,
  resúmenes de 12 meses y fuentes acotadas. Limpieza por lotes con bloqueo entre
  workers, incluidas sesiones vencidas, y comando manual sin cron pago.
- Operación: interruptor de medición, permiso específico de reportes y suite de
  CI sobre PostgreSQL para comprobar concurrencia. Se documentan los criterios
  de ventas y la limitación previa del reintento MP después de un error 503.
- Documentación: sistema actual, operaciones y privacidad describen la medición
  y su retención. No cambian reglas de precio, stock o aprobación de pagos.

## 2026-09-05 — Aclaración del descuento adicional (1.7.2)

- Vidrieras: la burbuja del precio por efectivo o transferencia pasa de
  **X% ADICIONAL** a **X% OFF ADICIONAL** en inicio, tienda, recomendados,
  detalle y compra rápida.
- Alcance: solo cambia la leyenda visible y accesible; no se modifican el
  porcentaje administrable, los precios, el redondeo, el checkout, Mercado
  Pago, modelos ni variables de entorno. Se actualizan `CURRENT_SYSTEM.md`,
  `OPERATIONS.md` y este historial.

## 2026-09-04 — Botón Comprar más claro (1.7.1)

- Vidrieras: el botón **Comprar** de las tarjetas adopta un verde oliva medio,
  ligeramente más claro, y conserva texto blanco y un estado hover más oscuro.
- Alcance: no cambian precios, promociones, cálculos, checkout, admin, modelos
  ni variables de entorno. Se actualizan `CURRENT_SYSTEM.md` y este historial.

## 2026-09-04 — Jerarquía editorial del precio (1.7.0)

- Vidrieras: inicio, tienda, recomendados, detalle y compra rápida presentan el
  comparativo como **Precio de lista**, ubican la campaña administrable dentro
  del panel y la muestran en mayúsculas sin modificar el texto guardado.
- Mercado Pago: el precio de venta gana tamaño y conserva su OFF contra el
  precio de lista; debajo vuelve la leyenda “Pagando a través de” junto al logo
  horizontal transparente.
- Efectivo y transferencia: el precio principal ocupa una sección con fondo
  oliva suave y reemplaza el descuento total calculado por **X% ADICIONAL**,
  usando exactamente la tasa global del admin incluso sin campaña de lista.
- Consistencia: detalle y compra rápida actualizan juntos los datos propios de
  cada variante. El badge adicional es global; con 0% se ocultan tanto el
  precio offline como esa comunicación.
- Alcance: no cambian el cálculo, el redondeo hacia abajo a múltiplos de $50,
  carrito, checkout, Mercado Pago, órdenes, modelos ni variables de entorno.
  Se actualizan `CURRENT_SYSTEM.md`, `OPERATIONS.md` y este historial.

## 2026-09-04 — Identificación visual de Mercado Pago (1.6.1)

- Vidrieras: la fila del precio de venta conserva el logo horizontal de Mercado
  Pago y retira la palabra “Con”, ya que la marca identifica por sí sola el
  medio de pago y deja más aire al bloque responsive.
- Alcance: no cambian precios, descuentos, admin, checkout, esquema ni variables
  de entorno. Se actualizan `docs/CURRENT_SYSTEM.md` y `docs/CHANGELOG.md`.

## 2026-09-04 — Doble descuento por medio de pago (1.6.0)

- Jerarquía: el precio regular permanece tachado; el OFF entre precio regular y
  precio de venta pasa a la fila de Mercado Pago, y la fila principal de
  transferencia o efectivo incorpora un segundo OFF total.
- Cálculo: ambos porcentajes comparten una única regla de redondeo al entero más
  cercano. El segundo utiliza el precio offline efectivo ya redondeado hacia
  abajo al múltiplo de $50; diferencias menores a 0,5% muestran **<1% OFF**.
- Responsive: los importes conservan una columna de ancho natural y los badges,
  medios de pago y logo ocupan una columna lateral flexible. Las copias se
  acortan al logo de Mercado Pago y “Transferencia o efectivo” para admitir
  importes de cinco cifras en anchos de 320 px y 390 px sin superposición.
- Consistencia: tarjeta, detalle y compra rápida obtienen los tres importes y
  ambos porcentajes de una misma variante; detalle y modal los actualizan juntos
  al cambiar la presentación. Sin precio regular se ocultan ambos OFF y con 0%
  offline se oculta toda la fila inferior.
- Alcance: no cambian admin, carrito, checkout, Mercado Pago, órdenes, esquema ni
  variables de entorno. Se actualizan `docs/CURRENT_SYSTEM.md` y
  `docs/CHANGELOG.md`.

## 2026-09-04 — Precio más conveniente en selectores (1.5.2)

- Producto y compra rápida: los selectores de presentación muestran el precio
  por transferencia o efectivo en lugar del precio de Mercado Pago.
- Contingencia: cuando el descuento offline está en 0%, los selectores vuelven
  a mostrar el precio de venta vigente.
- Alcance: el cambio es únicamente informativo; `price_ars` continúa siendo la
  base de carrito, checkout, Mercado Pago y órdenes.
- Migraciones o variables: no se agregan migraciones ni variables de entorno.
  Se actualizan `docs/CURRENT_SYSTEM.md` y `docs/CHANGELOG.md`.

## 2026-09-04 — Corrección responsive de precios de cinco cifras (1.5.1)

- Vidrieras: las filas de precio reservan el ancho real de cada importe y dejan
  que la leyenda del medio de pago use el espacio restante.
- Responsive: importes de cinco cifras ya no se dibujan encima de “Pagando con”
  en tarjetas, detalle ni compra rápida, incluso en pantallas móviles angostas.
- Alcance: no cambian precios, cálculos, medios de pago, admin, migraciones ni
  variables de entorno.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md` y `docs/CHANGELOG.md`.

## 2026-09-03 — Jerarquía de precios por medio de pago (1.5.0)

- Vidrieras: inicio, tienda, recomendaciones, detalle y compra rápida muestran
  primero el precio regular tachado con el porcentaje promocional calculado,
  luego el precio de venta identificado con Mercado Pago y finalmente el precio
  destacado por transferencia o efectivo.
- Composición: los tres niveles se agrupan dentro de un panel delineado; cada
  importe queda alineado con su forma de pago, Mercado Pago utiliza su logo
  horizontal transparente y la opción offline suma un separador y la leyenda
  discreta “Mejor precio”.
- Promociones: la leyenda administrable se conserva y el nuevo porcentaje se
  deriva de los dos precios de la misma variante, redondeado al entero más
  cercano; diferencias menores a 0,5% se comunican como **<1% OFF**.
- Claridad: se retira del detalle la segunda insignia del descuento offline para
  no confundirla con el descuento del precio regular. El importe, checkout,
  textos legales, órdenes y correos continúan usando el porcentaje administrable.
- Contingencias: sin Mercado Pago el importe intermedio se presenta como precio
  de venta; con descuento offline en 0% ese precio pasa a ser el principal.
- Migraciones o variables: no se agregan migraciones ni variables de entorno.
  Se actualizan `docs/CURRENT_SYSTEM.md` y `docs/CHANGELOG.md`.

## 2026-09-03 — Porcentaje de descuento sin “mínimo” (1.4.2)

- Comunicación: producto, checkout, medios de pago, totales, instrucciones de
  efectivo, Términos y correos muestran el porcentaje configurado sin la palabra
  “mínimo”; la insignia principal queda como, por ejemplo, **10% OFF**.
- Consistencia: el texto continúa tomando el valor administrable y cada orden
  conserva el porcentaje con el que fue creada.
- Cálculo: no cambia la regla comercial ni el redondeo hacia abajo al múltiplo
  de $50; tampoco se modifican precios, envío ni Mercado Pago.
- Migraciones o variables: se agrega `shop.0008` para actualizar la ayuda del
  campo en el admin; no se agregan variables de entorno.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md`, `docs/OPERATIONS.md` y
  `docs/CHANGELOG.md`.

## 2026-09-03 — Pago y entrega separados en órdenes (1.4.0)

- Administración: las órdenes muestran por separado **Situación**, **Pago** y
  **Entrega**, con filtros y botones contextuales tanto en el detalle como para
  selecciones masivas.
- Operación: se agregan las etapas despachada, lista para retirar y completada.
  **Cobrar y completar** registra conjuntamente pago y entrega para métodos
  offline; Mercado Pago sigue dependiendo de la aprobación de su API.
- Notificaciones: pago, despacho y finalización tienen correos idempotentes
  separados. La acción conjunta envía solo una confirmación final de entrega o
  retiro.
- Seguridad: las transiciones se centralizan y bloquean estados incompatibles.
  El stock de pedidos despachados o completados no se repone sin devolución
  física confirmada.
- Indicadores: el dashboard separa cobros pendientes de pedidos para preparar;
  ventas y KPI usan el estado financiero y descuentan reintegros parciales.
- Migraciones o variables: se agrega `orders.0016`, que conserva el pago
  histórico y migra la logística sin presumir que un envío fue entregado. No se
  agregan variables de entorno.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md`, `docs/OPERATIONS.md` y
  `docs/CHANGELOG.md`.

## 2026-09-03 — Descuento offline administrable (1.3.0)

- Administración: se incorpora una configuración comercial global para editar
  entre 0% y 50% el descuento por transferencia o efectivo; la migración lo
  establece inicialmente en 10% y los operadores pueden modificarlo sin deploy.
- Consistencia: catálogo, detalle, compra rápida, checkout, opciones de pago,
  totales, Términos y emails obtienen porcentaje y cálculos de la misma fuente.
  Se conserva el redondeo por variante al múltiplo de $50.
- Desactivación: 0% elimina descuento y redondeo, oculta precios y leyendas
  promocionales y mantiene transferencia y efectivo disponibles al precio de
  venta completo.
- Historial: cada orden guarda el porcentaje aplicado. Las órdenes offline
  existentes con descuento se migran a 5% y las demás a 0%, evitando que un
  cambio posterior altere pantallas o emails históricos.
- Migraciones o variables: se agregan `shop.0007` y `orders.0015`; no se agregan
  variables de entorno.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md`, `docs/OPERATIONS.md` y
  `docs/CHANGELOG.md`.

## 2026-09-03 — Promoción de precio administrable (1.2.0)

- Catálogo: cada variante admite un precio regular y un texto de promoción que
  aparecen como importe tachado y burbuja administrable en inicio, tienda,
  recomendaciones, detalle y compra rápida. La leyenda puede cambiarse, por
  ejemplo, entre “Precio de lanzamiento” y “Black Friday”.
- Consistencia: las tarjetas comparan importes de una misma variante y los
  precios y el texto cambian juntos al elegir otra presentación. El comparativo
  no aparece ni interviene en carrito, checkout, Mercado Pago, órdenes o emails.
- Administración: “Stock y precios” permite editar juntos precio de venta,
  precio regular y texto de promoción; la validación de Django y restricciones
  de base exigen que los dos campos promocionales estén completos o vacíos y
  rechazan comparativos iguales o menores al precio cobrado.
- Operación: el alta y el retiro son manuales desde cada admin. Al finalizar el
  período promocional se coloca el importe definitivo como precio de venta y se
  vacían juntos el comparativo y el texto.
- Migraciones o variables: se agrega `shop.0006`; no se agregan variables de
  entorno y las variantes existentes quedan sin comparativo ni texto.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md`, `docs/OPERATIONS.md` y
  `docs/CHANGELOG.md`.

## 2026-08-20 — Aprobación obligatoria del propietario en GitHub (1.1.3)

- Aprobación: cada push candidato a `bundle_work` genera el check
  `owner-approval`, que espera la decisión personal de `@tomascalomino` en el
  Environment protegido `production-promotion-approval` de GitHub.
- Protección: `Protect main` exige ese check además de `app-version`,
  `promotion-gate`, PR actualizado, conversaciones resueltas y merge commit. Un
  nuevo SHA exige una nueva aprobación y el fast-forward post-merge no la pide.
- Control: los agentes no pueden aprobar o rechazar el deployment, iniciar jobs
  pendientes, saltar la protección ni simular la decisión mediante ninguna
  interfaz. El Environment no permite bypass administrativo.
- Merge: aprobar no activa auto-merge; **Create a merge commit** continúa
  siendo una acción posterior y el deploy productivo sigue siendo manual.
- Migraciones o variables: no se agregan migraciones ni variables de entorno.

## 2026-08-18 — Buscador unificado del encabezado (1.1.2)

- Corrección visual: el campo y la lupa forman una única píldora, con borde
  fino y uniforme, sin la sombra ni el contorno nativo pixelado del navegador.
- Interacción: el botón de texto separado se reemplaza por una lupa integrada;
  el foco de teclado sigue siendo visible y la búsqueda conserva el parámetro
  `q` y su valor al mostrar resultados.
- Responsive y accesibilidad: el control ocupa todo el ancho del menú móvil,
  ofrece un nombre accesible y evita duplicar el identificador del filtro de la
  tienda.
- Migraciones o variables: no se agregan migraciones ni variables de entorno.

## 2026-08-17 — Avisos compactos y ordenados en el inicio (1.1.1)

- Corrección visual: el aviso mayorista adopta el mismo ancho, tipografía y
  espaciado compacto que el aviso de Mercado Pago, sin superarlo visualmente.
- Jerarquía: cuando Mercado Pago está habilitado, su aviso aparece primero y el
  de compras mayoristas queda inmediatamente debajo.
- Responsive: en pantallas pequeñas el aviso mayorista usa copias breves y un
  botón reducido en una sola fila, sin superar el tamaño del aviso de pago ni
  desbordar el contenedor.
- Migraciones o variables: no se agregan migraciones ni variables de entorno.

## 2026-08-17 — Consultas para compras mayoristas (1.1.0)

- Experiencia: el inicio incorpora, debajo de la selección de productos, un
  aviso compacto para comercios con precios preferenciales en compras
  mayoristas y acceso directo a WhatsApp con un mensaje precargado.
- Contacto: la introducción de la página menciona expresamente las consultas
  mayoristas; si WhatsApp no está configurado, el aviso del inicio dirige a
  **Contacto** en lugar de generar un enlace incompleto.
- Alcance comercial: no se publican porcentajes, cantidades mínimas ni listas
  de precios; las condiciones se coordinan directamente con la empresa.
- Pruebas: se cubren el contenido, el enlace a WhatsApp, el fallback y el orden
  del aviso respecto de la selección y Mercado Pago.
- Migraciones o variables: no se agregan migraciones ni variables de entorno.

## 2026-08-17 — Promoción con merge commit y ramas idénticas (1.0.6)

- Promoción: los PR `bundle_work` → `main` pasan a integrarse exclusivamente
  con **Create a merge commit**, preservando todos los commits del candidato y
  un punto explícito de promoción.
- Sincronización: después del merge, `bundle_work` avanza por fast-forward hasta
  el mismo SHA de `main`; se eliminan el reset y el force-push post-squash.
- Versionado: `Version check` admite el merge commit generado por GitHub sin un
  incremento adicional únicamente cuando tiene dos padres, conserva exactamente
  el árbol y la versión del candidato, y esa versión supera la de `main`.
- Protección: `Protect main` deja de exigir historial lineal, requiere el método
  merge y conserva PR obligatorio, rama actualizada, conversaciones resueltas,
  checks `app-version` y `promotion-gate`, y bloqueo de borrado y force-push.
- Repositorio: se habilitan únicamente merge commits; squash y rebase quedan
  deshabilitados para evitar métodos de promoción alternativos.
- Pruebas: se cubren el merge válido y los rechazos por reutilización ordinaria
  de versión, árbol alterado, versión no incremental o ausencia de dos padres.
- Migraciones o variables: no se agregan migraciones ni variables de entorno.

## 2026-08-17 — Integración de rama para promoción (1.0.5)

- Integración: `bundle_work` incorpora el commit squash vigente de `main` para
  que la promoción de la portada social parta de una rama actualizada y el PR
  muestre únicamente el cambio nuevo.
- Versionado: el merge de mantenimiento incrementa `app_version`, tal como
  exige la validación por commit, sin agregar comportamiento funcional al de
  la versión 1.0.4.
- Migraciones o variables: no se agregan migraciones ni variables de entorno.

## 2026-08-17 — Portada social con fotografía real (1.0.4)

- Corrección: las vistas previas de WhatsApp, Instagram, Facebook y Twitter
  dejan de usar el antiguo paisaje generado con IA y muestran una fotografía
  real de la botella RaSel junto al aceite.
- Caché: la nueva portada usa un nombre de archivo distinto para que el deploy
  publique una URL estática versionada nueva y no reutilice el recurso anterior;
  el archivo viejo generado con IA se elimina del proyecto.
- Metadatos: Open Graph declara formato, dimensiones de 1200 × 800 y texto
  alternativo; Twitter recibe explícitamente la misma imagen y descripción.
- Pruebas: se verifica la referencia social, la ausencia de la portada vieja y
  que el recurso final sea un JPEG con las dimensiones declaradas.
- Copy: el aviso de medios de pago del inicio cambia a “Pagá como prefieras”.
- Migraciones o variables: no se agregan migraciones ni variables de entorno.

## 2026-08-17 — Política de publicación auditada (1.0.3)

- Documentación: se auditó toda la documentación rastreada contra los
  workflows, hooks, scripts de versionado, configuración Django, comandos de
  Render y estado operativo verificado de GitHub y producción.
- Versionado: se explicita que cada commit normal, incluidos documentación y
  configuración, incrementa SemVer; los nombres obligatorios de los status
  checks son `app-version` y `promotion-gate`.
- Promoción: se consolida el único recorrido permitido: `bundle_work`, staging
  automático, PR a `main`, checks verdes, aprobación manual, **Squash and
  merge**, realineación segura y deploy productivo manual.
- Producción: `rasel_ecommerce_2` quedó confirmado en la rama `main`, con
  Auto-Deploy apagado. Cada despliegue debe volver a validar rama, SHA, versión
  y estado del control automático.
- Operación futura: se corrige el Cron Job productivo de conciliación para que,
  cuando se implemente, ejecute `main` y no la rama de staging. También se
  distingue el valor seguro del Blueprint del estado activo en el panel de
  Render.
- Referencias: se verificó que las guías oficiales enlazadas de Checkout Pro,
  webhooks, credenciales, pruebas, salida a producción y Cron Jobs continúan
  disponibles.
- Transferencia: el operador rotó conjuntamente en Render los valores
  productivos de titular, banco, alias y CBU/CVU. No se registran sus valores ni
  se modifican los nombres de las variables existentes.
- Código, migraciones o variables: no cambia el comportamiento de la
  aplicación ni el esquema; el único cambio de configuración es la rotación de
  valores de transferencia informada arriba.
- Documentación actualizada: `AGENTS.md`, `README.md`, la plantilla de PR,
  `docs/CURRENT_SYSTEM.md`, `docs/OPERATIONS.md` y `docs/CHANGELOG.md`.

## 2026-08-16 — Sincronización post-squash segura (1.0.2)

- Corrección: `Version check` distingue los pushes normales de la realineación
  forzada de `bundle_work` posterior a **Squash and merge**. La excepción solo
  acepta el mismo árbol Git completo y exactamente el mismo `app_version`; no
  permite cambios de contenido, otras ramas ni actualizaciones no forzadas.
- Robustez: el workflow recupera explícitamente el commit anterior cuando el
  force-push lo deja fuera de las referencias remotas y devuelve un error claro
  si un rango no puede resolverse.
- Pruebas: se cubren sincronización válida, árbol o versión diferentes, commit
  ausente y SemVer inválido. Los tests del validador se ejecutan dentro del job
  obligatorio `app-version`.
- CI: `actions/checkout` y `actions/setup-python` pasan a sus versiones mayores
  oficiales `v7`, eliminando la advertencia por el runtime Node.js anterior.
- Operación: se documenta la comparación de árboles y el force-push con lease
  exacto que realinea la rama persistente de staging antes del siguiente cambio.
- Migraciones o variables: no se agregan migraciones ni variables de entorno.

## 2026-08-16 — Versionado SemVer visible y obligatorio

- Cambio aplicado: `app_version` se incorpora como fuente única de la versión
  de RaSel y comienza en `1.0.0`; Django valida que exista y use el formato
  estable `MAJOR.MINOR.PATCH`.
- Administración: el encabezado del admin muestra la versión desplegada en
  todas sus páginas y permite identificar el código activo sin consultar
  Render ni Git.
- Flujo de commits: `bump_version.py` incrementa `patch`, `feature`/`minor`,
  `major` o fija una versión exacta mayor. El hook versionado y GitHub Actions
  rechazan commits sin incremento, con formato inválido o con una versión
  repetida o decreciente.
- Promoción: todo cambio pasa primero por `bundle_work` y staging. El workflow
  `Promotion gate` solo admite PRs `bundle_work` → `main` y ejecuta el check y
  la suite completa antes de que el responsable pueda promover la versión con
  **Squash and merge**. Render productivo conserva el deploy manual desde
  `main` como segunda aprobación.
- Verificación: se agregan pruebas para la lectura del archivo y la presencia
  de la versión en el admin; el arranque y `collectstatic` fallan temprano si
  la fuente de versión desaparece o queda inválida.
- Migraciones o variables: no se agregan migraciones ni variables de entorno.
- Configuración externa: el ruleset activo `Protect main` ya exige PR, historial
  lineal, resolución de conversaciones y squash, sin bypass, y bloquea borrado
  y force-push. También exige los status checks `app-version` y
  `promotion-gate` y que la rama esté actualizada antes del merge. La
  vinculación de `rasel_ecommerce_2` a `main` y Auto-Deploy apagado quedó
  confirmada posteriormente el 16 de agosto de 2026.
- Documentación actualizada: `AGENTS.md`, `README.md`,
  `docs/CURRENT_SYSTEM.md`, `docs/OPERATIONS.md` y `docs/CHANGELOG.md`.

## 2026-08-16 — Rotación productiva de Mercado Pago validada

- Cambio operativo: se reemplazaron directamente en Render el Access Token y
  la clave del webhook productivos por los de la cuenta vendedora activa, sin
  exponer ni versionar sus valores. `MP_ENVIRONMENT` permanece en `production`
  y el checkout quedó habilitado con `MP_CHECKOUT_ENABLED=1`.
- Verificación: `healthz` respondió `200`, el GET del webhook respondió `405` y
  una compra real controlada produjo una sola orden pagada, descuento cero,
  un único descuento de stock y un evento firmado procesado sin error.
- Reintegro: el reintegro total se sincronizó en la misma orden y el producto y
  la variante temporales quedaron inactivos, sin una venta neta pendiente.
- Operación: continúa la conciliación manual intensiva durante las primeras 48
  horas y la rutina diaria posterior porque todavía no existe el Cron Job
  productivo `rasel-mp-reconcile`.
- Migraciones o código: no se modificaron código, esquema ni nombres de
  variables; el cambio se limitó a configuración productiva y documentación.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md`, `docs/OPERATIONS.md` y
  `docs/CHANGELOG.md`.

## 2026-08-09 — Logo del header con área visible ampliada

- Cambio aplicado: el header usa una versión WebP transparente, sin pérdida y
  recortada alrededor del contenido real del logo.
- Experiencia: la marca ocupa mejor las cajas existentes de escritorio y móvil
  sin aumentar la altura del header ni desplazar la navegación.
- Respaldo: se conserva el asset original y no se redibujaron la tipografía,
  los ornamentos ni los colores de la marca.
- Migraciones o variables: no se agregan migraciones ni variables nuevas.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md` y `docs/CHANGELOG.md`.

## 2026-08-09 — Baja acidez destacada en el hero

- Cambio aplicado: la descripción principal deja de presentar el aceite como
  “pensado para uso diario” y conserva la definición breve “Aceite de oliva
  premium”.
- Experiencia: la barra de beneficios del hero incorpora “Acidez menor a 0,3%”
  con un ícono de verificación y el mismo estilo responsive existente.
- Migraciones o variables: no se agregan migraciones ni variables nuevas.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md` y `docs/CHANGELOG.md`.

## 2026-08-09 — Simplificación de navegación y textos institucionales

- Cambio aplicado: el hero identifica el origen como “Andalgalá, Catamarca”,
  sin el prefijo “Blend”, y se eliminó el badge “Blend Catamarca” del footer.
- Navegación: **Quiénes Somos** aparece antes de **Conservación**, manteniendo
  enlaces, estados activos y el resto del menú sin cambios.
- Migraciones o variables: no se agregan migraciones ni variables nuevas.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md` y `docs/CHANGELOG.md`.

## 2026-08-09 — Compra rápida desde las tarjetas de producto

- Cambio aplicado: las tarjetas del inicio, la tienda y las recomendaciones
  incorporan un botón **Comprar** que abre un modal sin exigir entrar al detalle.
- Experiencia: el modal muestra imagen, precio de lista, precio offline,
  cantidad y únicamente las presentaciones activas con stock; cuando hay una
  sola disponible queda preseleccionada.
- Carrito: el formulario reutiliza el POST protegido por CSRF y vuelve de forma
  segura a la página de origen, donde se actualizan el mensaje y el contador del
  carrito. Las URLs externas de retorno se rechazan.
- Migraciones o variables: no se agregan migraciones ni variables nuevas.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md` y `docs/CHANGELOG.md`.

## 2026-08-09 — Precio offline en todas las tarjetas de producto

- Cambio aplicado: las previews del inicio, la tienda y las recomendaciones
  muestran el precio de lista y debajo el importe exacto pagando por
  transferencia o efectivo.
- Consistencia: todas las tarjetas comparten la preparación de precio mínimo,
  precio offline y stock a partir de variantes activas; el importe promocional
  reutiliza la regla central de descuento y redondeo.
- Experiencia: se retiró del inicio el banner general de descuento para evitar
  duplicar el beneficio que ahora comunica cada producto. El detalle dinámico y
  el aviso de Mercado Pago no cambian.
- Migraciones o variables: no se agregan migraciones ni variables nuevas.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md` y `docs/CHANGELOG.md`.

## 2026-08-07 — Botellas primero en la selección del inicio

- La sección **Nuestra selección** deja de heredar el orden alfabético
  inverso del modelo y selecciona hasta tres productos activos por nombre
  ascendente.
- Con el catálogo actual aparecen primero las botellas de 250 ml y 500 ml, y
  luego el primer pack; la tienda conserva sus controles de orden propios.
- No requiere migraciones ni cambios de datos.

## 2026-08-07 — Precio offline redondeado por variante

- Cambio comercial: transferencia y efectivo conservan un descuento mínimo del
  5%; después de aplicarlo, el precio promocional de cada variante se redondea
  hacia abajo al múltiplo de $50.
- Consistencia: el checkout multiplica el precio promocional unitario por la
  cantidad, por lo que coincide con el valor mostrado en producto aun al comprar
  varias unidades o presentaciones. Mercado Pago y el envío no reciben descuento.
- Comunicación: inicio, producto, checkout, totales, emails y términos indican
  “mínimo 5%” y muestran el importe efectivo descontado.
- Migraciones o variables: no se agregan migraciones ni variables nuevas; tasa
  y múltiplo permanecen centralizados en `config/pricing.py`.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md`, `docs/OPERATIONS.md` y
  `docs/CHANGELOG.md`.

## 2026-08-07 — Descuento de 5% por transferencia y efectivo

- Cambio comercial: transferencia y efectivo aplican un 5% de descuento sobre
  los productos; el envío mantiene su valor y Mercado Pago conserva el precio
  completo.
- Experiencia: el inicio incorpora dos viñetas compactas y centradas para el
  descuento y Mercado Pago, con el 5% destacado en alto contraste. En el detalle
  de producto ambos avisos reducen considerablemente su altura; el precio
  promocional sigue en negrita y se actualiza al cambiar de presentación. El
  checkout recalcula visualmente descuento y total al alternar el medio de pago.
- Seguridad e historial: el servidor recalcula precios y descuento dentro de la
  transacción de stock. La orden guarda `payment_discount_amount`, los emails y
  pantallas posteriores desglosan subtotal, descuento, envío y total, y los
  ítems conservan el precio de lista.
- Datos: se agrega la migración `orders.0014`; las órdenes existentes y de
  Mercado Pago quedan con descuento cero.
- Verificación: `manage.py check`, `makemigrations --check` y las 88 pruebas de
  `shop`, `cart`, `orders`, `payments` y `shipping` finalizaron correctamente
  (una prueba dependiente de PostgreSQL se omite en SQLite).

## 2026-08-07 — Lanzamiento inicial de Mercado Pago con conciliación manual

- Operación de despliegues: se desactivó Auto-Deploy en `rasel_ecommerce_2`.
  Los cambios se publican primero automáticamente en staging y solo llegan a
  `rasel.ar` mediante un deploy manual después de la aprobación explícita.
- Se incorporó el logo horizontal oficial de Mercado Pago debajo del precio en
  el detalle de producto y un aviso compacto en el inicio. Los dos elementos
  aparecen únicamente cuando el checkout de Mercado Pago está habilitado.
- Decisión comercial: la cuenta productiva de Checkout queda configurada para
  liberar el dinero a los 18 días corridos. Se mantienen cuotas con interés
  para el comprador y no se habilitan cuotas sin interés financiadas por
  RaSel. Al decidirlo, el panel mostraba un costo de 3,39% + IVA para los medios
  ofrecidos.
- Decisión operativa: producción comenzará sin el Cron Job pago de Render. La
  conciliación segura permanece disponible desde el admin y por comando, con
  controles intensivos durante las primeras 48 horas y una rutina diaria
  obligatoria posterior.
- Próximo desarrollo: provisionar `rasel-mp-reconcile` cada diez minutos para
  automatizar webhooks perdidos, pagos pendientes y liberación de reservas. El
  costo mínimo vigente de Render queda aceptado como una mejora futura, no como
  parte del lanzamiento inicial.
- Configuración: el servicio productivo real es `rasel_ecommerce_2`; el
  Blueprint se alinea con ese nombre y deja de declarar el Cron Job para evitar
  su creación y facturación accidental. Mercado Pago continúa apagado con
  `MP_CHECKOUT_ENABLED=0` hasta la compra real controlada.
- Recuperación: se creó en Neon la rama
  `backup-pre-mp-production-2026-08-07` desde el estado actual de `production`,
  con datos y esquema y sin eliminación automática.
- Documentación actualizada: `render.yaml`, `docs/CURRENT_SYSTEM.md`,
  `docs/OPERATIONS.md` y `docs/CHANGELOG.md`.

## 2026-08-07 — Firma sandbox vinculada al vendedor de prueba

- Cambio operativo: se comprobó que las notificaciones reales de Checkout Pro
  sandbox pertenecen a la `TestApp-*` de la cuenta vendedora de prueba y se
  firman con su clave de Webhooks en modo productivo.
- Verificación: un rechazo `OTHE` llegó sin retorno del navegador, respondió
  `200`, liberó stock y creó un evento con firma válida y procesamiento
  correcto.
- Incidente resuelto: usar claves de la aplicación principal producía `401`,
  aunque sus simuladores fueran exitosos. El simulador además reutiliza el ID
  `123456`, por lo que no sustituye una compra sandbox real.
- Migraciones o variables: no se agregan migraciones ni variables; se corrigió
  el origen operativo del valor existente `MP_WEBHOOK_SECRET` de staging.
- Documentación actualizada: `docs/OPERATIONS.md` y `docs/CHANGELOG.md`.

## 2026-08-04 — Webhook fijado por preferencia de Checkout Pro

- Cambio aplicado: cada preferencia incluye la URL HTTPS del webhook de RaSel
  con `source_news=webhooks`, que tiene prioridad sobre la ruta general del
  panel de Mercado Pago.
- Flujo afectado: los cambios de pago pueden llegar sin que el comprador vuelva
  al sitio; el retorno y la conciliación continúan como defensas adicionales.
  Un estado pendiente ahora extiende efectivamente el vencimiento vigente de
  la reserva, manteniendo el límite operativo máximo de 48 horas.
- Migraciones o variables: no se agregan migraciones ni variables; la URL se
  deriva de la `SITE_URL` HTTPS ya obligatoria.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md`, `docs/OPERATIONS.md` y
  `docs/CHANGELOG.md`.

## 2026-08-03 — Liberación manual segura de reservas vencidas

- Cambio aplicado: el admin de borradores incorpora **Conciliar y liberar
  reservas vencidas** para consultar Mercado Pago y reponer stock únicamente
  cuando la reserva venció y no existe un pago.
- Seguridad: una falla de API conserva el stock y registra el error; pagos
  encontrados se procesan mediante el mismo servicio idempotente del webhook.
- Operación: staging puede omitir un Cron Job pago y usar esta acción para sus
  pruebas. El Cron cada diez minutos continúa siendo obligatorio en producción.
- Migraciones o variables: no se agregan migraciones ni variables nuevas.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md`, `docs/OPERATIONS.md` y
  `docs/CHANGELOG.md`.

## 2026-08-03 — Validación de entorno de Checkout Pro

- Cambio aplicado: `live_mode` se valida contra el endpoint de Checkout Pro
  emitido por Mercado Pago, ya que una compra con cuentas y tarjetas de prueba
  mediante el `init_point` regular puede informar `true`.
- Recuperación: una orden puesta en revisión exclusivamente por la regla
  anterior puede reconciliarse a pagada sin crear otra orden, descontar stock
  nuevamente ni repetir el email.
- Seguridad: siguen siendo obligatorios la referencia, metadata, importe, ARS,
  collector, token de prueba y aislamiento de la base staging.
- Migraciones o variables: no se agregan migraciones ni variables nuevas.
- Documentación actualizada: `docs/CURRENT_SYSTEM.md`, `docs/OPERATIONS.md` y
  `docs/CHANGELOG.md`.

## 2026-08-02 — Checkout Pro seguro y conciliable

- Cambio aplicado: se reemplazó el flujo legado de Mercado Pago por Checkout
  Pro con SDK oficial, preferencias idempotentes, reservas de stock, retorno
  verificado por API, webhook firmado antes de toda escritura, estados
  financieros, reintegros sincronizados y revisión manual de anomalías.
- Flujo afectado: checkout, stock, pagos, retornos, webhooks, emails, admin,
  conciliación e incidentes. Transferencia y efectivo conservan su flujo.
- Migraciones o variables: `orders.0013` y `payments.0007`; se sustituye
  `MP_ENABLED` por `MP_CHECKOUT_ENABLED`, ambiente, límites de cuotas/reserva,
  plazo pendiente y email de alertas. Se agrega `mercadopago==3.3.0`.
- Operación: se agrega `reconcile_mp_payments` y el Blueprint declara
  `rasel-mp-reconcile` cada diez minutos. Checkout continúa apagado por defecto
  hasta completar staging, credenciales, webhook, cron y prueba controlada.
- Documentación actualizada: `README.md`, `docs/CURRENT_SYSTEM.md`,
  `docs/OPERATIONS.md` y `docs/CHANGELOG.md`.

## Formato para nuevas entradas

```md
## AAAA-MM-DD — Título breve

- Cambio aplicado: ...
- Flujo afectado: ...
- Migraciones o variables: ...
- Documentación actualizada: ...
```

## 2026-08-02 — Baseline documental auditado

- Cambio aplicado: se reemplazó la documentación histórica fragmentada por una
  descripción del sistema actual, un manual de operación y este historial.
- Flujo afectado: despliegue, catálogo, checkout, pedidos, emails,
  administración, recuperación y servicios externos.
- Migraciones o variables: no se modificaron migraciones ni valores de
  producción; se documentaron las variables existentes.
- Documentación actualizada: `README.md`, `AGENTS.md`, `CLAUDE.md`,
  `docs/CURRENT_SYSTEM.md` y `docs/OPERATIONS.md`.
- Base auditada: `bundle_work` en `384e455`; producción en `rasel.ar`.
