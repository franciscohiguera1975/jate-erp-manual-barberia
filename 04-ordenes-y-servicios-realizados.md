# Órdenes y servicios realizados

Una **orden de servicio** es el registro de lo que efectivamente se le hizo a
un cliente en la barbería: qué servicios y/o productos recibió, con qué
barbero, y por cuánto. Es la base para calcular la producción y la comisión
de cada barbero, y opcionalmente para facturar al cliente.

Una orden puede crearse manualmente desde cero, o generarse automáticamente a
partir de una cita atendida con el botón **Convertir en orden** (ver
[Agenda de citas](03-agenda-de-citas.md)).

![Lista de órdenes de servicio](images/10-ordenes-lista.png)

## Crear una orden manualmente

1. En la pantalla **Órdenes de Servicio**, pulsa **Nueva Orden**.
2. Selecciona el **Cliente** (opcional al guardar, pero recomendable).
3. Agrega una **Nota** si hace falta.
4. En la pestaña **Servicios**, pulsa **Agregar Servicio** por cada línea de
   servicio prestado, y para cada línea indica:
   - El **servicio** (o escribe el nombre si no está en el catálogo).
   - El **barbero** que lo realizó.
   - **Cantidad**, **Precio** y **Descuento**.
   - El **Total** de la línea y la **Comisión** del barbero se calculan
     automáticamente.
5. En la pestaña **Productos** se agregan de la misma forma los productos
   vendidos (por ejemplo, pomadas o ceras), también con su propio barbero
   asignado.
6. Pulsa **Guardar**.

Al guardar, la orden queda en estado **Borrador**. Mientras está en borrador
se puede seguir editando libremente.

## Confirmar una orden

Cuando el servicio ya fue realizado y los datos de la orden son correctos,
pulsa **Confirmar**. Esto hace dos cosas:

1. Cambia el estado de la orden a **Confirmada**.
2. Registra la producción (y la comisión correspondiente) de cada barbero
   involucrado en el **estado de cuenta** de cada uno — ver
   [Adelantos, pagos y liquidaciones](05-adelantos-pagos-liquidaciones.md).

El sistema lo confirma con el mensaje: *"Orden confirmada — producción
registrada para cada barbero"*.

**Importante: una vez confirmada, la orden ya no se puede editar.** Si se
necesita corregir algo después de confirmar, debe manejarse por otra vía (por
ejemplo, anulando y creando una nueva orden), no editando la ya confirmada.

## Facturar una orden

Una vez que la orden está **Confirmada**, aparece el botón **Generar
factura**. Al pulsarlo:

- La orden pasa al estado **Facturada**.
- Se genera, de forma automática, una **orden de venta** aparte en el módulo
  de Ventas, con las mismas líneas de servicios y productos, para que desde
  ahí se continúe con el proceso normal de facturación al cliente.
- La orden de barbería queda marcada con una etiqueta **"Facturada"** y ya no
  puede volver a enviarse a facturar.

Facturar es un paso **aparte y opcional** — una orden puede quedarse
confirmada (y su producción ya contabilizada para el barbero) sin
necesidad de facturarse formalmente al cliente, si así lo decide el negocio.

## Estados de una orden

| Estado | Significado |
|---|---|
| **Borrador** | Recién creada, se puede editar libremente. |
| **Confirmada** | La producción ya quedó registrada para cada barbero; ya no se puede editar. |
| **Facturada** | Se generó una orden de venta en el módulo de Ventas para facturar al cliente. |
| **Anulada** | La orden fue anulada. |

La lista de **Órdenes de Servicio** permite filtrar por cualquiera de estos
estados usando las pestañas de la parte superior.
