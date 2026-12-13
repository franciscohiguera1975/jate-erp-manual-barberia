# Adelantos, pagos y liquidaciones

Esta sección explica cómo se maneja el dinero que se le adelanta o se le paga
a cada barbero, y cómo se calcula en todo momento cuánto se le debe.

## El estado de cuenta: nunca un número editable a mano

Cada barbero tiene un **estado de cuenta**, visible en la pestaña
**"Estado de cuenta"** dentro de su propia ficha (pantalla **Barberos**). Ahí
se ve una tabla con cada movimiento (fecha, tipo, descripción, monto) y, al
final, el **saldo** resultante.

Este saldo **no es un campo que alguien pueda escribir directamente**: es el
resultado de ir sumando y restando, uno por uno, todos los movimientos que se
le han registrado al barbero:

- Suma lo que produjo (su comisión de las órdenes confirmadas).
- Resta los adelantos que se le han dado.
- Resta los pagos que se le han hecho.

Por eso, para corregir un saldo, nunca se edita el número directamente: se
**anula** el movimiento que esté mal (un adelanto o un pago), lo cual deja un
reverso registrado en el mismo estado de cuenta, en vez de simplemente borrar
el dato.

## Adelantos

Un **adelanto** es un monto que se le entrega al barbero por adelantado,
antes del pago normal, a cuenta de lo que vaya a producir o a cobrar más
adelante.

Para registrar uno, en la pantalla **Adelantos**:

1. Pulsa **Registrar Adelanto**.
2. Selecciona el **Barbero**.
3. Completa **Fecha**, **Monto** y **Concepto** (por defecto dice
   "Adelanto", pero se puede cambiar).
4. Agrega **Observaciones** si hace falta.
5. Pulsa **Registrar**.

![Lista de adelantos](images/11-adelantos.png)

El adelanto queda listado con su estado ("Registrado" o, si se anuló,
"Anulado"). Para anular uno, usa el botón correspondiente en su fila; el
sistema advierte: *"¿Anular este adelanto? Se registrará un reverso en el
estado de cuenta."*

> Un barbero **no puede registrar sus propios adelantos**, ni anularlos —
> esta acción es exclusiva de quien administra el negocio. Un barbero con
> acceso de usuario solo puede ver sus adelantos, no crearlos ni anularlos
> (ver [Vista del barbero](06-vista-del-barbero.md)).

## Pagos

Un **pago** es el dinero que efectivamente se le entrega al barbero por su
trabajo, normalmente al cierre de un periodo (semanal, quincenal, mensual, o
un periodo personalizado).

Para registrar uno, en la pantalla **Pagos a Barberos**:

1. Pulsa **Registrar Pago**.
2. Selecciona el **Barbero** — al hacerlo, se muestra de inmediato el
   **"Saldo pendiente actual"** de ese barbero, para que el monto a pagar se
   decida con esa referencia a la vista.
3. Completa:
   - **Tipo de período** (Semanal, Quincenal, Mensual o Personalizado).
   - **Fecha de pago**.
   - **Período desde** / **Período hasta**.
   - **Monto a pagar**: el campo aclara explícitamente que *"puede ser
     parcial"* — es decir, no es obligatorio pagar todo el saldo pendiente
     de una vez.
   - **Referencia** (por ejemplo, número de comprobante o transferencia).
   - **Concepto**.
4. Pulsa **Registrar**.

![Lista de pagos a barberos](images/12-pagos.png)

Igual que con los adelantos, un pago se puede **anular** (con el mismo aviso
de que se registrará un reverso), y un barbero con acceso de usuario solo
puede consultar sus pagos, nunca registrarlos ni anularlos.

## Liquidaciones

Una **liquidación** es el cierre formal de cuentas de un barbero para un
periodo determinado: resume cuánto produjo, cuánto se le adelantó, cuánto se
le pagó antes, y cuánto queda pendiente — y permite, en el mismo acto,
registrar el pago de ese saldo.

El cálculo que hace el sistema es:

```
Saldo disponible = Producción del periodo − Adelantos del periodo − Pagos previos del periodo
```

Para crear una liquidación, en la pantalla **Liquidaciones**:

1. Pulsa **Nueva Liquidación**.
2. Selecciona el **Barbero**.
3. Indica **Período desde** y **Período hasta**.
4. En **"Pago a realizar ahora (0 si solo es de revisión)"**, ingresa el
   monto que se le va a pagar en este momento — o déjalo en 0 si solo quieres
   revisar el cálculo, sin registrar ningún pago todavía.
5. Agrega **Notas** si hace falta.
6. Pulsa **Crear en borrador**.

La liquidación aparece en la lista con todas sus columnas: Producción,
Adelantos, Pagos previos, Saldo disponible, Pago y Saldo pendiente, en estado
**Borrador**.

![Lista de liquidaciones](images/13-liquidaciones.png)

### Confirmar la liquidación

Mientras está en borrador, se puede revisar. Al pulsar el botón de confirmar
(ícono de visto bueno en su fila), el sistema advierte:

> ¿Confirmar esta liquidación? Quedará congelada y, si hay pago, se
> registrará en el estado de cuenta.

Al confirmar:

- La liquidación queda **congelada** (sus montos ya no cambian).
- Si se indicó un monto de pago mayor a 0, se crea automáticamente un pago
  real para ese barbero por ese monto, y ese pago queda registrado en su
  estado de cuenta.

Una liquidación en borrador que no se necesite puede simplemente no
confirmarse; para anularla una vez confirmada, consulta con quien administra
el sistema, ya que esta pantalla no ofrece esa opción.
