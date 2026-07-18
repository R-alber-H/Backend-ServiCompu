VALID_TRANSITIONS = {
    "Recibido":  ["Enviado", "Entregado", "Cancelado"],
    "Enviado":   ["Entregado", "Cancelado"],
    "Entregado": [],
    "Cancelado": [],
}