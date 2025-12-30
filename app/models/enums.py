import enum

class TurnoEnum(enum.Enum):
    matutino = "matutino"
    vespertino = "vespertino"

class EstadoEnum(enum.Enum):
    Pendiente = "Pendiente"
    Confirmada = "Confirmada"
    Realizada = "Realizada"
    Cancelada = "Cancelada"

class ServicioEnum(enum.Enum):
    atencion_clinica = "Atención veterinaria en clínica"
    vacunacion = "Vacunacion"
    desparasitacion = "Desparasitación"
    esterilizacion = "Esterilización"
    eutanasia = "Eutanasia"

class PedidoEnum(enum.Enum):
    consulta_domicilio = "Consulta a domicilio"
    pedido_medicamento = "Pedido de medicamento"
