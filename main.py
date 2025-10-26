from cliente import Cliente
from item import Item
from pagamento.pagamento_factory import PagamentoFactory
from pedido.pedido_delivery import PedidoDelivery
from notificacao.notificacao_facade import NotificacaoFacade
from observador.observador_status import ObservadorStatus

cliente = Cliente("Laís", "Alura")
item_um = Item("Pizza", 30.0)
item_dois = Item("Refrigerante", 5.0)
itens = [item_um, item_dois]

taxa_entrega = 10.0
pedido = PedidoDelivery(cliente, itens, taxa_entrega)

valor_pedido = pedido.calcular_total()
tipo_pagamento = 'cartao'
pagamento = PagamentoFactory.criar_pagamento(tipo_pagamento).processar(valor_pedido)

pedido.status = 'Pedido confirmado!'
notificacoes = NotificacaoFacade().enviar_notificacoes(cliente, pedido.status)

MENSAGEM_PAGO = 'O pagamento foi confirmado!'
MENSAGEM_PREPARANDO = 'O pedido está sendo preparado!'
MENSAGEM_ENVIADO = 'O pedido saiu para entrega!'

notificacoes = NotificacaoFacade()
observador = ObservadorStatus(notificacoes)
pedido.adicionar_observadores(observador)

pedido.status = MENSAGEM_PAGO
pedido.status = MENSAGEM_PREPARANDO
pedido.status = MENSAGEM_ENVIADO

