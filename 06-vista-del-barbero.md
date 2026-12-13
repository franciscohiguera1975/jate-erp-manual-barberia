# Vista del barbero

Este documento describe qué ve y qué puede hacer un barbero que **sí** tiene
acceso de usuario al sistema (ver [Registrar barberos](01-registrar-barberos.md)
sobre cómo se le da ese acceso). Recuerda que darle acceso es opcional: un
barbero sin acceso simplemente no entra al sistema, y todo se gestiona por
él desde el lado del dueño/administrador.

Cuando un barbero entra con su propio correo y contraseña, el sistema lo
reconoce automáticamente como un usuario con el rol **"Barbero"**, y limita
todo lo que ve a su propia información — nunca la de sus compañeros.

## Su propio dashboard

![Dashboard "Mi Producción" visto por un barbero](images/15-dashboard-barbero.png)

Al entrar, el barbero ve la pantalla **"Mi Producción"** (la misma pantalla
de Dashboard de Barbería, pero mostrando solo sus propios números), con:

- **Producción de hoy**
- **Producción de esta semana**
- **Producción del mes**
- **Adelantos** (total de adelantos que se le han dado)
- **Pagos recibidos**
- **Saldo pendiente**

A diferencia del dueño/administrador, el barbero **no ve** la tabla
comparativa con la producción de los demás barberos — esa tabla solo aparece
para quien tiene una vista de toda la empresa.

## Su propia agenda

El barbero puede consultar la pantalla **Agenda**, pero solo ve las citas en
las que él es el barbero asignado — no las de sus compañeros.

![Agenda vista por un barbero: solo su propia columna](images/16-agenda-barbero.png)

## Su propio estado de cuenta

Desde su ficha de barbero puede consultar su **"Estado de cuenta"** (ver
[Adelantos, pagos y liquidaciones](05-adelantos-pagos-liquidaciones.md)), con
el detalle de cada movimiento (producción, adelantos, pagos) y su saldo
actual.

![Ficha propia de un barbero, con su acceso de usuario y estado de cuenta](images/17-estado-cuenta-barbero.png)

## Qué NO puede hacer un barbero

Para que quede claro: un barbero con acceso de usuario tiene una vista de
**solo consulta** sobre casi todo lo financiero. En concreto, no puede:

- **Ver información de otros barberos** — ni su agenda, ni su producción, ni
  su estado de cuenta. Todo lo que ve está limitado a sus propios datos.
- **Crear ni anular adelantos** — esta acción está reservada exclusivamente
  para quien administra el negocio; si un barbero con acceso intenta
  registrar un adelanto, el sistema lo rechaza.
- **Crear ni anular pagos** — igual que con los adelantos, solo el
  administrador puede registrarlos o anularlos.
- **Crear ni confirmar liquidaciones** — las liquidaciones de periodo son
  una tarea exclusiva del administrador.

En otras palabras: el barbero puede **ver** su propia producción, sus citas
y su estado de cuenta, pero todo lo relacionado con dinero (adelantos, pagos,
liquidaciones) solo lo puede **registrar y modificar el dueño o
administrador** del negocio.
