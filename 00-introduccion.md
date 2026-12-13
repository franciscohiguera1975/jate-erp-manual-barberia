# Introducción al módulo de Barbería

![Pantalla de inicio de sesión del sistema](images/00-login.png)

El módulo de **Barbería** es la parte del ERP (jate-erp) pensada para administrar
el día a día de una barbería: quiénes son los barberos, qué servicios ofrecen,
cuánto gana cada uno por su trabajo, qué se les cobra a los clientes, cuánto se
les adelanta o se les paga a los barberos, y cómo se organiza la agenda de
citas del local.

No reemplaza al resto del ERP (por ejemplo, la facturación formal sigue
pasando por el módulo de Ventas), pero conecta con él cuando corresponde: una
orden de servicio de barbería puede generar, con un clic, una orden de venta
para facturar al cliente.

## Qué incluye

- **Barberos**: la ficha de cada barbero, con sus datos personales y, de forma
  opcional, un acceso de usuario para que consulte su propia información.
  Ver [Registrar barberos](01-registrar-barberos.md).
- **Servicios y comisiones**: el catálogo de cortes, tintes, afeitados, etc.,
  organizados por categorías, y las reglas de cuánto cobra cada barbero por su
  trabajo. Ver [Servicios y comisiones](02-servicios-y-comisiones.md).
- **Agenda de citas**: un calendario tipo Google Calendar, con una columna por
  barbero, para programar y dar seguimiento a las citas de los clientes. Ver
  [Agenda de citas](03-agenda-de-citas.md).
- **Órdenes de servicio**: el registro de lo que efectivamente se le hizo a un
  cliente (y con qué barbero), que al confirmarse genera la producción y
  comisión de cada barbero. Ver
  [Órdenes y servicios realizados](04-ordenes-y-servicios-realizados.md).
- **Adelantos, pagos y liquidaciones**: el manejo del dinero que se le adelanta
  o se le paga a cada barbero, y el cierre de cuentas por periodos. Ver
  [Adelantos, pagos y liquidaciones](05-adelantos-pagos-liquidaciones.md).

## Para quién es cada parte

El módulo está pensado para dos tipos de personas muy distintas:

- **El dueño o administrador del negocio**: tiene acceso a todo — puede
  registrar barberos, configurar servicios y comisiones, manejar la agenda,
  crear y confirmar órdenes, registrar adelantos y pagos, y hacer las
  liquidaciones. Es quien ve la información de todos los barberos a la vez.
- **Un barbero con acceso de usuario**: si el dueño decidió darle acceso al
  sistema (es opcional, ver [Registrar barberos](01-registrar-barberos.md)),
  el barbero puede entrar con su propio correo y contraseña, pero solo ve
  *su propia* información — su agenda, su producción y su estado de cuenta —
  nunca la de sus compañeros, y no puede registrar adelantos ni pagos (eso
  sigue siendo tarea exclusiva del dueño). Ver
  [Vista del barbero](06-vista-del-barbero.md).

Además, si el negocio trabaja con más de una empresa o sucursal dentro del
mismo sistema, cada una ve únicamente su propia información — ver
[Empresas y acceso](07-empresas-y-acceso.md). Y si alguien administra la
plataforma completa (no un negocio en particular, sino el proveedor del
sistema), existe un panel aparte descrito en
[Panel de plataforma](08-panel-de-plataforma.md).

Para dudas puntuales, revisa las
[Preguntas frecuentes](09-preguntas-frecuentes.md).
