# base/views.py
from django.shortcuts import render, get_object_or_404
from django.db.models import Sum
from .models import Compra

def orcamento(request, id):
    compra = get_object_or_404(Compra, id=id)
    produtos = compra.produto_set.all()
    total = produtos.aggregate(total=Sum('subtotal'))['total'] or 0
    
    return render(request, 'base/orcamento.html', {
        'compra': compra,
        'produtos': produtos,
        'total': total,
    })