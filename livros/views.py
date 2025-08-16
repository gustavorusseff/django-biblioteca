from django.shortcuts import render, redirect, get_object_or_404
from .models import Livro
from .forms import LivroForm

# Read (Ler) - Lista todos os livros
def lista_livros(request):
    livros = Livro.objects.all() # Consulta ao BD [cite: 96]
    return render(request, 'livros/lista.html', {'livros': livros})

# Create (Criar) - Cadastra um novo livro
def novo_livro(request):
    if request.method == 'POST':
        form = LivroForm(request.POST)
        if form.is_valid():
            form.save() # Salva no BD [cite: 102]
            return redirect('lista_livros')
    else:
        form = LivroForm()
    return render(request, 'livros/form.html', {'form': form})

# Update (Atualizar) - Edita um livro existente
def editar_livro(request, id):
    livro = get_object_or_404(Livro, pk=id)
    if request.method == 'POST':
        form = LivroForm(request.POST, instance=livro)
        if form.is_valid():
            form.save()
            return redirect('lista_livros')
    else:
        form = LivroForm(instance=livro)
    return render(request, 'livros/form.html', {'form': form})

# Delete (Deletar) - Exclui um livro
def deletar_livro(request, id):
    livro = get_object_or_404(Livro, pk=id)
    if request.method == 'POST':
        livro.delete() # Deleta do BD [cite: 121]
        return redirect('lista_livros')
    return render(request, 'livros/deletar.html', {'livro': livro})