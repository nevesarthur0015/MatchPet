from . import user_account_bp
from .services import salvar_alteracao
from ..utils import ler_csv, dicionario_img, upload_img, registrar_log
from .services import deletar_arquivos
from ..forms import FormAnimal
from flask import render_template, redirect, url_for, flash, session

#A rota funciona tanto passando o usuário na URL como sem passar
@user_account_bp.route('/perfil')
@user_account_bp.route('/perfil/<usuario>')
def perfil(usuario = None):
    
    if not session.get('usuario_id'):
        flash("Por favor, faça login para acessar seu perfil.", 'erro')
        return redirect(url_for("core.homepage_cachorro"))
    
    usuario = session['usuario_nome'] # O usuário será sempre aquele autenticado na requisição atual.
    pets_doados = ler_csv("data/pets.csv")
    pets_doados = [animal for animal in pets_doados if animal['user_id'] == str(session['usuario_id']) and animal['ativo'] == '1'] # Não reconhece se o id for INT!!
    
    pet_imagens = dicionario_img(pets_doados)

    return  render_template("perfil.html", username=usuario, user_email = session['usuario_email'], pets_doados=pets_doados, pet_imagens=pet_imagens)

@user_account_bp.route('/editar/<id_pet>', methods=["GET", "POST"])
def editar(id_pet):
    if not session.get('usuario_id'):
            flash("Login necessário.", 'erro')
            return redirect(url_for("core.homepage_cachorro"))
        
    pets = ler_csv("data/pets.csv")
    pet = next((pet for pet in pets if pet['id_pet'] == id_pet), None)
    if pet == None:
        return "Animal não encontrado!"
    form_animal = FormAnimal()
        
    
    if form_animal.validate_on_submit():
        encontrado = False
        pet['nome'] = form_animal.nome.data
        pet['idade'] = form_animal.idade.data
        pet['sexo'] = form_animal.sexo.data
        pet['raca'] = form_animal.raca.data
        pet['mensagem'] = form_animal.mensagem.data
        
        deletar_arquivos(id_pet) # Deleta >>>TODOS<<< os arquivos atuais na pasta do pet.
        
        pet['imagens'] = upload_img(id_pet) # Coloca os novos arquivos na mesma pasta
        encontrado = True
    
        if not encontrado:
            return "Animal não encontrado!"
        
        salvar_alteracao(pets)
        flash('Alteração realizada com sucesso!')
        registrar_log(f"Edição realizada: usuário={session['usuario_nome']} | Pet={pet['id_pet']}")
        return redirect(url_for('user_account.perfil'))
    
    return render_template("editar.html", pet=pet, form=form_animal)


@user_account_bp.route('/inativar/<id_pet>', methods=['GET', 'POST'])
def inativar(id_pet):
    
    if not session.get('usuario_id'):
            flash("Login necessário.", 'erro')
            return redirect(url_for("core.homepage_cachorro"))
        
    pets = ler_csv("data/pets.csv")
    pet = [pet for pet in pets if pet['id_pet'] == id_pet]
    if pet == []:
        return "Animal não encontrado!"
    
    pet[0]['ativo'] = 0
    salvar_alteracao(pets)
    flash('Inativação realizada com sucesso!')
    registrar_log(f"Inativação realizada: usuário={session['usuario_nome']} | Pet={pet[0]['id_pet']}")
    return redirect(url_for('user_account.perfil'))
    
