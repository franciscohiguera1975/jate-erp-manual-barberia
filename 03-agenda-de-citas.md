# Agenda de citas

La pantalla **Agenda** es el calendario de citas de la barbería, con una
presentación similar a Google Calendar: una columna por cada barbero
seleccionado, de forma que se puede ver de un vistazo a quién tiene ocupado
cada uno a lo largo del día.

![Agenda con columnas por barbero](images/09-agenda.png)

## Moverse por el calendario

En la parte superior se puede:

- Cambiar de día con las flechas (día anterior / día siguiente) o el botón
  **Hoy**, que lleva directamente a la fecha actual.
- Elegir qué barberos mostrar en el selector **"Barberos a mostrar"**: se
  puede seleccionar uno solo, varios, o todos a la vez (si no se elige
  ninguno, la agenda pedirá seleccionar al menos uno para poder mostrarla).
  Cada barbero aparece con el color que se le asignó en su ficha (ver
  [Registrar barberos](01-registrar-barberos.md)), para distinguirlo
  fácilmente en el calendario.

## Crear una cita

1. Con el barbero deseado visible en su columna, haz clic directamente sobre
   el horario en el que quieres agendar la cita (el sistema ajusta la hora a
   bloques de 15 minutos). También puedes usar el botón **Nueva Cita**, que
   abre el mismo formulario para el primer barbero seleccionado.
2. En el formulario que se abre, completa:
   - **Barbero** (ya viene preseleccionado si hiciste clic en su columna).
   - **Fecha y hora** (ya viene preseleccionada si hiciste clic en un
     horario, pero se puede ajustar).
   - **Cliente**: se busca por nombre entre las personas registradas como
     clientes.
   - **Servicio** (opcional): si no se especifica, queda como "Servicio
     libre".
   - **Duración (min)**: duración estimada de la cita, en minutos.
   - **Notas** (opcional).
3. Pulsa **Guardar**.

La cita aparece como un bloque de color en la columna del barbero
correspondiente, con la hora y el nombre del cliente.

## Editar, cancelar o convertir una cita

Al hacer clic sobre una cita ya creada se abre el mismo formulario, con los
datos existentes, y aparecen opciones adicionales según su estado:

- **Guardar**: actualiza los datos de la cita (barbero, hora, cliente,
  servicio, duración, notas).
- **Cerrar**: cierra el formulario sin guardar cambios.
- **Cancelar cita**: disponible mientras la cita no esté ya cancelada ni
  convertida en orden. Marca la cita como cancelada (se muestra tachada y
  atenuada en el calendario).
- **Convertir en orden**: disponible en las mismas condiciones. Registra que
  el cliente efectivamente llegó a su cita y genera, a partir de ella, una
  orden de servicio en borrador (con el barbero y el servicio de la cita ya
  cargados), que luego se completa y confirma en la pantalla de
  **Órdenes de Servicio** — ver
  [Órdenes y servicios realizados](04-ordenes-y-servicios-realizados.md). Una
  cita ya convertida no se puede volver a convertir, y el formulario lo
  indica con la etiqueta **"Convertida en orden"**.

## Estados de una cita

Una cita puede estar en uno de los siguientes estados:

| Estado | Significado |
|---|---|
| **Programada** | Estado inicial al crear la cita. |
| **Confirmada** | La cita fue confirmada (por ejemplo, tras contactar al cliente). |
| **En curso** | El cliente está siendo atendido en ese momento. |
| **Completada** | La cita se concretó. Este es el estado que queda automáticamente al usar **Convertir en orden**. |
| **Cancelada** | La cita fue cancelada y no se realizará. |
| **No asistió** | El cliente no se presentó a la cita. |

El estado actual de la cita se muestra como una etiqueta dentro del
formulario al editarla.

> Nota: en la pantalla de Agenda, las únicas acciones disponibles para
> cambiar el estado de una cita son **Cancelar cita** y **Convertir en
> orden** (que la marca como Completada). Los estados Confirmada, En curso y
> No asistió existen en el sistema, pero esta pantalla no incluye todavía un
> botón para pasarlas manualmente a esos estados específicos.
