classDiagram
    class Cliente {
        -id : int
        -nome : string
        -email : string
        -fone : string
        -senha : string
    }

    class Entregador {
        -id : int
        -nome : string
        -email : string
        -fone : string
        -senha : string
    }

    class Categoria {
        -id : int
        -descricao : string
    }

    class Produto {
        -id : int
        -descricao : string
        -preco : float
        -estoque : int
        -id_categoria : int
        -imagem : string
    }

    class Venda {
        -id : int
        -data : datetime
        -carrinho : bool
        -total : float
        -id_cliente : int
        -id_entregador : int
        -situacao : string
    }

    class VendaItem {
        -id : int
        -qtd : int
        -preco : float
        -id_venda : int
        -id_produto : int
    }

    class Avaliacao {
        -id : int
        -id_produto : int
        -id_cliente : int
        -nota : int
        -comentario : string
    }

    Cliente "1" -- "*" Venda
    Entregador "0..1" -- "*" Venda
    Venda "1" *-- "*" VendaItem
    Produto "1" -- "*" VendaItem
    Categoria "1" -- "*" Produto
    Cliente "1" -- "*" Avaliacao
    Produto "1" -- "*" Avaliacao
