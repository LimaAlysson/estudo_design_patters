from cliente import Cliente
from item import Item
from pagamento.pagamento_cartao import PagamentoCartao
from pagamento.pagamento_pix import PagamentoPix
from pagamento.pagamento_factory import PagamentoFactory
from pedido.pedido_retirada import PedidoRetirada
from pedido.pedido_delivery import PedidoDelivery
from notificacao.notificacao_sms import NotificacaoSms
from notificacao.notificacao_email import NotificacaoEmail
from notificacao.notificacao_facade import NotificacaoFacade

cliente = Cliente("Laís", "Alura")
item_um = Item("Pizza", 30.0)
item_dois = Item("Refrigerante", 5.0)
itens = [item_um, item_dois]

taxa_entrega = 10.0
pedido_retirada = PedidoRetirada(cliente, itens)
pedido_delivery = PedidoDelivery(cliente, itens, taxa_entrega)
# print(f'Preço do pedido retirada: {pedido_retirada.calcular_total():.2f}')
# print(f'Preço do pedido delivery: {pedido_delivery.calcular_total():.2f}')

valor_pedido = pedido_delivery.calcular_total()
# pagamento_cartao = PagamentoCartao().processar(valor_pedido)
# pagamento_pix = PagamentoPix().processar(valor_pedido)

tipo_pagamento = 'cartao'
pagamento = PagamentoFactory.criar_pagamento(tipo_pagamento)
pagamento.processar(valor_pedido)

MENSAGEM = 'Seu pedido saiu para entrega!'

# notificacao_email = NotificacaoEmail().enviar_notificacao(cliente, MENSAGEM)
# notificacao_sms = NotificacaoSms().enviar_notificacao(cliente, MENSAGEM)


pedido_delivery.status = 'Pedido confirmado!'
notificacoes = NotificacaoFacade().enviar_notificacoes(cliente, pedido_delivery.status)

