# Registrar barberos

Esta guía explica cómo dar de alta un barbero en la pantalla **Barberos**, y
cómo funciona el acceso de usuario que le permite consultar sus propias citas
y producción.

## Idea clave: primero persona, después (opcional) acceso

Un barbero siempre se registra **primero como persona** (su nombre,
identificación, correo, teléfono). El acceso al sistema — es decir, que el
barbero pueda entrar con su propio correo y contraseña — es **siempre un paso
aparte y opcional**. Se puede:

- Activar en el mismo momento de crear al barbero, marcando una casilla, o
- Dejar para después, y activarlo en cualquier momento desde la ficha del
  barbero, o
- No activarlo nunca — el barbero queda registrado solo como persona, y el
  dueño gestiona todo por él (sus citas, sus órdenes, sus pagos) sin que el
  barbero necesite entrar al sistema.

## Paso a paso: crear un barbero nuevo

![Lista de barberos](images/02-barberos-lista.png)

1. Ve a la pantalla **Barberos** y pulsa **Nuevo Barbero**.
2. En el campo **Persona**, busca y selecciona a la persona (si esa persona
   aún no existe en el sistema, primero debe crearse como tal, con su nombre,
   identificación, correo y teléfono).
3. Completa los datos del barbero:
   - **Código interno** (opcional, para tu propia referencia).
   - **Fecha de ingreso** y, si aplica, **Fecha de salida**.
   - **Tipo de comisión general**: Porcentaje (%) o Valor fijo — ver
     [Servicios y comisiones](02-servicios-y-comisiones.md) para más detalle.
   - **Porcentaje general (%)** o **Valor fijo general**, según lo anterior —
     se aplica a todo servicio o producto que no tenga una comisión
     específica configurada.
   - **Color en la agenda**: el color con el que se distinguirá a este
     barbero en el calendario de citas.
   - **Observaciones** (opcional).
   - El interruptor **Activo** debe estar encendido para que el barbero
     aparezca disponible en la agenda y en las órdenes.
4. En la sección **Acceso de usuario**, decide si quieres darle acceso ahora:
   marca la casilla **"Crear acceso de usuario para que el barbero consulte
   sus citas y producción"** si quieres que pueda entrar al sistema. Si la
   dejas sin marcar, el barbero queda registrado solo como persona.
5. Pulsa **Guardar**.

![Formulario de nuevo barbero con la casilla de acceso de usuario](images/03-barbero-nuevo-acceso.png)

### Si marcaste la casilla de acceso

Al guardar aparece un cuadro titulado **"Acceso de usuario creado"**, con el
correo y una **contraseña temporal**. El mensaje en pantalla lo advierte
claramente:

> Copia esta contraseña y entrégasela al barbero ahora — no se volverá a
> mostrar.

Anota o copia esa contraseña y entrégasela al barbero en persona (o por un
medio seguro) antes de cerrar el cuadro, porque el sistema no la vuelve a
mostrar en ningún otro lugar.

**Requisito importante**: para poder crear el acceso, la persona debe tener
un correo electrónico registrado. Si no lo tiene, el sistema no permitirá
crear el acceso hasta que se agregue un correo a esa persona.

## Dar acceso a un barbero que ya existía sin acceso

Si un barbero fue registrado sin acceso de usuario y más adelante quieres
dárselo:

1. Abre la ficha del barbero (pantalla **Barberos**, selecciónalo de la
   lista).
2. En la sección **Acceso de usuario** verás el mensaje "Este barbero aún no
   tiene acceso de usuario" junto a un botón **Crear acceso**.

![Ficha de un barbero sin acceso, con el botón Crear acceso](images/04-barbero-sin-acceso-boton.png)

3. Pulsa **Crear acceso**. Aparecerá el mismo cuadro con el correo y la
   contraseña temporal, que debes copiar y entregar al barbero de inmediato,
   por la misma razón: no se vuelve a mostrar después.

## Si el barbero ya tiene acceso

Al abrir la ficha de un barbero que ya tiene acceso, en lugar del botón
verás simplemente el correo con el que entra al sistema, de solo lectura
("Tiene acceso con el correo …"). Por ahora, desde esta pantalla **no es
posible quitarle el acceso** a un barbero una vez creado — ver
[Preguntas frecuentes](09-preguntas-frecuentes.md).

![Ficha de un barbero que ya tiene acceso de usuario](images/05-barbero-con-acceso.png)

## Para quien conoce Odoo

Si ya has usado Odoo, este diseño te resultará familiar:

> En Odoo, cualquier contacto (`res.partner`) puede existir sin tener una
> cuenta de usuario asociada; solo se crea una cuenta de usuario cuando ese
> contacto necesita entrar al sistema (típicamente un empleado). Aquí pasa
> exactamente lo mismo: la **"persona"** equivale al contacto/`res.partner`,
> y el botón **"Crear acceso"** equivale a la acción de crear la cuenta de
> usuario de ese contacto. No todo barbero (igual que no todo contacto en
> Odoo) necesita un login — solo los que vayan a entrar por su cuenta a
> consultar su información.
