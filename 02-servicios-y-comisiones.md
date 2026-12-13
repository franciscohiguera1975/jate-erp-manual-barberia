# Servicios y comisiones

Antes de poder registrar citas u órdenes, conviene tener configurado el
catálogo de servicios del negocio y, si se desea, las comisiones específicas
de cada barbero.

## Categorías de servicio

En la pantalla **Categorías de Servicio** se agrupan los servicios (por
ejemplo: Cortes, Barba, Tintes, Tratamientos). Para crear una:

1. Pulsa **Nueva Categoría**.
2. Completa:
   - **Nombre**
   - **Descripción** (opcional)
3. Pulsa **Guardar**.

Cada categoría se puede editar o eliminar desde la misma lista, con los
botones de lápiz (editar) y papelera (eliminar).

![Pantalla de categorías de servicio](images/06-categorias-servicio.png)

## Catálogo de servicios

En la pantalla **Servicios de Barbería** se registra cada servicio concreto
que se ofrece (por ejemplo: "Corte clásico", "Afeitado con toalla caliente").
Para crear uno:

1. Pulsa **Nuevo Servicio**.
2. Completa:
   - **Nombre**
   - **Categoría** (opcional — puedes dejarlo en "— Sin categoría —")
   - **Descripción** (opcional)
   - **Precio Base**: el precio que se cobra al cliente por defecto.
   - El interruptor **Activo** determina si el servicio aparece disponible
     para agendar citas o crear órdenes.
3. Pulsa **Guardar**.

Puedes buscar servicios por nombre con el buscador de la parte superior, y
editarlos o eliminarlos con los mismos botones de lápiz y papelera.

![Catálogo de servicios de barbería](images/07-servicios.png)

> Nota: esta pantalla **no** incluye la comisión del barbero — ese valor se
> configura aparte, en **Comisiones por Barbero y Servicio** o en el
> porcentaje general de cada barbero (ver más abajo).

## Cómo se calcula la comisión de un barbero

Cada barbero tiene, en su propia ficha (pantalla **Barberos**, ver
[Registrar barberos](01-registrar-barberos.md)), una **comisión general**:
un **Tipo de comisión** (Porcentaje % o Valor fijo) y su valor. Esta comisión
general se aplica a **todo** servicio o producto que el barbero realice,
salvo que exista una regla más específica para ese servicio en particular.

### Comisiones específicas por barbero y servicio

En la pantalla **Comisiones por Barbero y Servicio** se pueden definir reglas
que **tienen prioridad sobre la comisión general** del barbero, pero solo
para la combinación exacta de barbero + servicio que se configure. Por
ejemplo: un barbero puede tener una comisión general del 40%, pero ganar 50%
específicamente por el servicio "Tinte" si así se configura aquí.

Para crear una regla:

1. Pulsa **Nueva Configuración**.
2. Selecciona el **Barbero**.
3. Selecciona el **Servicio**.
4. Elige el **Tipo de comisión** (Porcentaje % o Valor fijo) y su **valor**.
5. Pulsa **Guardar**.

![Comisiones específicas por barbero y servicio](images/08-comisiones.png)

La pantalla lo explica así:

> Estas reglas sobreescriben, solo para el barbero y el servicio elegidos, el
> porcentaje general configurado en el perfil de cada barbero.

Si se intenta crear una segunda regla para el mismo barbero y el mismo
servicio, el sistema mostrará un error, ya que no puede haber dos reglas
distintas para la misma combinación.

Para eliminar una regla específica, usa el botón de papelera en su fila — el
barbero simplemente volverá a usar su porcentaje general para ese servicio
(el sistema lo advierte antes de eliminar: "El barbero volverá a usar su
porcentaje general para este servicio").

Si no se configura ninguna regla específica, todos los barberos usan
simplemente su comisión general para todos los servicios — así lo indica la
pantalla cuando la lista está vacía.
