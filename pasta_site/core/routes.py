from . import core_bp
from flask import render_template,request
from ..utils import ler_csv, dicionario_img
from flask_login import current_user
from ..models import Usuario

@core_bp.route('/')
def homepage_cachorro():

 #filtro
    raca_form = request.args.get("raca")
    sexo_form = request.args.get("sexo")
    idade_form = request.args.get("idade")
    nome_form = request.args.get("nome")

    dados_animais = ler_csv("data/pets.csv")
    dados_animais = [animal for animal in dados_animais if animal["tipo"] == "cachorro" and animal["ativo"] == '1']
     # Percorre a lista de animais e verifica o tipo  de cada um, adicionando à nova lista apenas os cachorros.
   

    # Flow: A lista de animais é refinada a cada filtro válido,retirando DESSA LISTA os animais que não atendem ao critério atual.
    if raca_form:
            #retorna um bool, se der True executa o código abaixo
        dados_animais = [animal for animal in dados_animais
                        if animal["tipo"] == "cachorro"
                        and animal["ativo"] == '1'
                        and animal["raca"] == raca_form]
    
    if sexo_form:
            dados_animais = [animal for animal in dados_animais
                            if animal["tipo"] == "cachorro"
                            and animal["ativo"] == '1'
                            and animal["sexo"] == sexo_form]
    
    if idade_form == "filhote":
            dados_animais = [animal for animal in dados_animais
                            if animal["tipo"] == "cachorro"
                            and animal["ativo"] == '1'
                            and (int(animal["idade"]) <= 1)] 
    elif idade_form == "adulto":
            dados_animais = [animal for animal in dados_animais
                            if animal["tipo"] == "cachorro"
                            and animal["ativo"] == '1'
                            and (int(animal["idade"]) > 1)and (int(animal["idade"]) <= 7)]
    elif idade_form == "idoso":
            dados_animais = [animal for animal in dados_animais
                            if animal["tipo"] == "cachorro"
                            and animal["ativo"] == '1'
                            and (int(animal["idade"]) > 7)]          
    
    if nome_form:
            dados_animais = [animal for animal in dados_animais
                            if animal["tipo"] == "cachorro"
                            and animal["ativo"] == '1'
                            if nome_form.lower() in animal["nome"].lower()]
                            #Esse in vê se tem alguma parte da string no nome do animal
                            # EX: rex ele acharia se digitar r ou re ou rex 


    pet_imagens = dicionario_img(dados_animais)
    #imagens vão ser geradas após o filtro, pra n mandar imagem a mais         
   

    return render_template('core/homepage_cachorro.html',dados_animais = dados_animais, pet_imagens = pet_imagens) 
    #Agora so adicionar o for no html 

@core_bp.route('/gato')
def homepage_gato():
    #filtro
    raca_form = request.args.get("raca")
    sexo_form = request.args.get("sexo")
    idade_form = request.args.get("idade")
    nome_form = request.args.get("nome")

    dados_animais = ler_csv("data/pets.csv")
    dados_animais = [animal for animal in dados_animais if animal["tipo"] == "gato" and animal["ativo"] == '1']
    pet_imagens = dicionario_img(dados_animais)
    # Percorre a lista de animais e verifica o tipo
    # de cada um, adicionando à nova lista apenas os gatos.

    if raca_form:
        dados_animais = [animal for animal in dados_animais
                         if animal["tipo"] == "gato"
                         and animal["ativo"] == '1'
                         and animal["raca"] == raca_form]
        
    if sexo_form:
        dados_animais = [animal for animal in dados_animais
        if animal["tipo"] == "gato"
        and animal["ativo"] == '1'
        and animal["sexo"] == sexo_form]
        
    if idade_form == "filhote":
        dados_animais = [animal for animal in dados_animais
                        if animal["tipo"] == "gato"
                        and animal["ativo"] == '1'
                        and (int(animal["idade"]) <= 1)] 
    elif idade_form == "adulto":
                dados_animais = [animal for animal in dados_animais
                                if animal["tipo"] == "gato"
                                and animal["ativo"] == '1'
                                and (int(animal["idade"]) > 1)and (int(animal["idade"]) <= 7)]
    elif idade_form == "idoso":
                dados_animais = [animal for animal in dados_animais
                                if animal["tipo"] == "gato"
                                and animal["ativo"] == '1'
                                and (int(animal["idade"]) > 7)]          
        
    if nome_form:
                dados_animais = [animal for animal in dados_animais
                                if animal["tipo"] == "gato"
                                and animal["ativo"] == '1'
                                if nome_form.lower() in animal["nome"].lower()]
                                #Esse in vê se tem alguma parte da string no nome do animal
                                # EX: rex ele acharia se digitar r ou re ou rex 
    
         
    return render_template('core/homepage_gato.html',dados_animais = dados_animais, pet_imagens = pet_imagens) 
    #Agora so adicionar o for no html

@core_bp.route('/outros')
def homepage_outros():
    #filtro
    especie_form = request.args.get("especie")
    sexo_form = request.args.get("sexo")
    idade_form = request.args.get("idade")
    nome_form = request.args.get("nome")

    dados_animais = ler_csv("data/pets.csv")
    dados_animais = [animal for animal in dados_animais if animal["tipo"] == "outros" and animal["ativo"] == '1'] 
    if especie_form:
        dados_animais = [animal for animal in dados_animais
                            if animal["tipo"] == "outros"
                            and animal["ativo"] == '1'
                            and animal["raca"] == especie_form]
    if sexo_form:
                dados_animais = [animal for animal in dados_animais
                                if animal["tipo"] == "outros"
                                and animal["ativo"] == '1'
                                and animal["sexo"] == sexo_form]
        
    if idade_form == "filhote":
                dados_animais = [animal for animal in dados_animais
                                if animal["tipo"] == "outros"
                                and animal["ativo"] == '1'
                                and (int(animal["idade"]) <= 1)] 
    elif idade_form == "adulto":
                dados_animais = [animal for animal in dados_animais
                                if animal["tipo"] == "outros"
                                and animal["ativo"] == '1'
                                and (int(animal["idade"]) > 1)and (int(animal["idade"]) <= 7)]
    elif idade_form == "idoso":
                dados_animais = [animal for animal in dados_animais
                                if animal["tipo"] == "outros"
                                and animal["ativo"] == '1'
                                and (int(animal["idade"]) > 7)]          
        
    if nome_form:
                dados_animais = [animal for animal in dados_animais
                                if animal["tipo"] == "outros"
                                and animal["ativo"] == '1'
                                if nome_form.lower() in animal["nome"].lower()]    

    pet_imagens = dicionario_img(dados_animais)
    
             
    return render_template('core/homepage_outros.html',dados_animais = dados_animais, pet_imagens = pet_imagens) 
  
@core_bp.route('/detalhes/<id_pet>')
def detalhes(id_pet):
    dados_animais = ler_csv("data/pets.csv")
    dados_animal = [animal for animal in dados_animais if animal["id_pet"] == id_pet]
    #percorre o csv e cria uma lista com os dados do pet recebido após achar
    if not dados_animal:
        return "Animal não encontrado", 404
    #se não tiver esse animal cadastrado da esse erro

    contato = Usuario.query.filter_by(id = dados_animal[0]["user_id"]).first()
    pet_imagens = dicionario_img(dados_animal)
    return render_template('core/detalhes.html', dados_animal = dados_animal, pet_imagens = pet_imagens, contato = contato.email)

@core_bp.route('/sobre')
def sobre():
    return render_template('core/sobre.html')