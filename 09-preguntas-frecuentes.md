# Preguntas frecuentes

## ¿Tengo que crear usuario a todos los barberos?

No. Crear un acceso de usuario para un barbero es **siempre opcional**. Un
barbero puede estar perfectamente registrado y operativo en el sistema
(con sus citas, órdenes, comisiones y estado de cuenta) sin tener nunca un
usuario propio — en ese caso, simplemente es el dueño o administrador quien
gestiona todo por él. Ver [Registrar barberos](01-registrar-barberos.md).

## ¿Qué pasa si el barbero pierde su contraseña?

Hoy en día, revisando el sistema, **no existe un flujo de "olvidé mi
contraseña"** para que el propio barbero (ni ningún otro usuario) la
recupere por sí mismo. Si un barbero olvida su contraseña, el dueño del
negocio debe contactar a quien administra el sistema para que le ayude a
resolverlo. No se debe asumir ni prometer al barbero un proceso de
autorecuperación de contraseña, porque actualmente no existe esa opción en
pantalla.

> **Nota sobre la pantalla de inicio de sesión**: el enlace **"¿Olvidaste tu
> contraseña?"** sí aparece visualmente en esa pantalla (ver la captura en
> [Introducción](00-introduccion.md)), pero hoy no está conectado a
> ningún proceso real — no hace nada al pulsarlo. Lo mismo ocurre con
> **"¿No tienes cuenta? Regístrate"**. No ofrezcas esa opción a un barbero
> ni al dueño del negocio como si funcionara.

## ¿Puedo quitarle el acceso a un barbero después de dárselo?

Todavía no. Una vez que se le crea el acceso de usuario a un barbero, la
ficha del barbero solo permite **ver** el correo con el que entra — no hay,
por ahora, un botón para revocar o quitar ese acceso desde esta pantalla. Es
una función pendiente para una versión futura.

## ¿Qué pasa si un barbero no tiene correo registrado?

No se le podrá crear el acceso de usuario hasta que tenga un correo
electrónico guardado en sus datos de persona. El sistema lo exige como
requisito antes de generar el acceso — primero hay que completar el correo
en su ficha de persona.

## ¿Por qué la "persona" y el "acceso de usuario" están separados?

Este diseño viene de una idea muy usada en sistemas de gestión como Odoo:
cualquier contacto (una persona o empresa registrada) puede existir en el
sistema sin necesidad de tener una cuenta con la que iniciar sesión. Solo se
crea esa cuenta cuando ese contacto realmente necesita entrar al sistema por
su cuenta — por ejemplo, un empleado. De la misma forma, aquí todo barbero
se registra primero como persona, y solo si va a consultar sus propias citas
y su producción se le crea, además, el acceso de usuario. No todo barbero
necesita entrar al sistema, igual que no todo contacto en Odoo necesita una
cuenta de usuario.

## ¿Un barbero con acceso puede registrar sus propios adelantos o pagos?

No. Un barbero con acceso de usuario solo puede **consultar** su propia
información (su agenda, su producción, su estado de cuenta). Registrar o
anular adelantos, pagos y liquidaciones sigue siendo una tarea exclusiva del
dueño o administrador del negocio. Ver [Vista del barbero](06-vista-del-barbero.md).

## ¿El saldo del estado de cuenta se puede editar directamente?

No. El saldo siempre es el resultado automático de sumar y restar los
movimientos registrados (producción, adelantos, pagos) — nunca un número que
se escriba a mano. Si algo está mal, se anula el movimiento incorrecto en
vez de editar el saldo. Ver
[Adelantos, pagos y liquidaciones](05-adelantos-pagos-liquidaciones.md).
