from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Fornecedor, Material, Compra, Produto

class ProdutoAdmin(admin.TabularInline):
    model = Produto
    extra = 1

class MaterialAdmin(admin.ModelAdmin):
    list_display = ['id', 'nome']
    search_fields = ['nome']

class FornecedorAdmin(admin.ModelAdmin):
    list_display = ['id', 'nome']
    search_fields = ['nome']

class CompraAdmin(admin.ModelAdmin):
    date_hierarchy = 'data'
    list_filter = ['data', 'Fornecedor']
    inlines = [ProdutoAdmin]
    list_display = ['id', 'data', 'nota_fiscal', 'Fornecedor', 'valor_compra', 'acao_orcamento']
    
    def acao_orcamento(self, obj):
        """Botão para visualizar orçamento"""
        if obj.id:  # Verifica se a compra existe
            return mark_safe(f'''
                <a href="/orcamento/{obj.id}/" 
                   target="_blank" 
                   style="background-color: #17a2b8; 
                          color: white; 
                          padding: 5px 10px; 
                          text-decoration: none; 
                          border-radius: 3px;
                          display: inline-block;">
                    📄 Ver Orçamento
                </a>
            ''')
        return '-'
    acao_orcamento.short_description = 'Orçamento'
    acao_orcamento.allow_tags = True

admin.site.register(Fornecedor, FornecedorAdmin)
admin.site.register(Compra, CompraAdmin)
admin.site.register(Material, MaterialAdmin)