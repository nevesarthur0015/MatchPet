from . import auth_bp
from ..models import Usuario
from .forms import FormCriarConta, FormLogin
from flask import redirect, url_for, render_template, flash, session
from flask_login import login_required, logout_user
from ..extensions import bcrypt, database
from ..utils import registrar_log



@auth_bp.route('/telalogin', methods=['GET','POST'])
def telalogin():
    formlogin = FormLogin()
    
    # Esse formlogin.validate_on_submit() verifica se o formulário foi enviado via post e se atende às regras
    if formlogin.validate_on_submit():
        # Nesse query, busca no banco de dados o primeiro usuario com o e-mail digitado
        usuario= Usuario.query.filter_by(email=formlogin.email.data).first()
        
        # Se não achar um usuário, dispara um flash com a mensagem "usuário não cadastrado" e a categoria é "erro"
        if not usuario:
            flash("Usuário não cadastrado", 'erro')
            
        # Se achar o usuário mas senha digitada no 'formlogin.senha.data' não for igual a senha do usuario 'usuario.senha', 
        # dispara um flash com a mensagem 'Senha incorreta. Tente novamente' e a categoria é 'erro'
        elif not bcrypt.check_password_hash(usuario.senha, formlogin.senha.data):
            flash("Senha incorreta. Tente novamente", 'erro')
            
        #Esse "if usuario" é se tiver achado e esse outro que tem bcrypt compara a senha do usuario "usuario.senha" 
        # com o senha digitada "formlogin.senha.data"
        if usuario and bcrypt.check_password_hash(usuario.senha,formlogin.senha.data):  # inicia a sessao com session
            session['usuario_id'] = usuario.id
            session['usuario_nome'] = usuario.username
            session['usuario_email'] = usuario.email
            flash('Login realizado com sucesso.', 'sucesso')
            
            registrar_log(f"Login realizado: usuário={session['usuario_nome']}")
            return redirect (url_for('core.homepage_cachorro', id_usuario= usuario.id, usuario=usuario))
        
    return render_template('login.html', form = formlogin)

@auth_bp.route('/criarconta', methods=['GET','POST'])
def criarconta():
    formcriarconta= FormCriarConta()
    # A variável usuário busca no banco de dados algum usuario com o email digitado no formulário
    usuario= Usuario.query.filter_by(email=formcriarconta.email.data).first()
    # Se já tiver um usuário com esse email, dispara um flash
    if usuario:
        flash("Email já cadastrado. Tente fazer login",'erro')
    else:
        # Esse "formcriarconta.validate_on_submit()" é uma condição de que o formulário criar conta cumpre todas 
        # as exigências no forms.py para esse formulário específico
        if formcriarconta.validate_on_submit():
            logout_user()
            session.clear()
            usuario = Usuario(username=formcriarconta.username.data , email=formcriarconta.email.data , senha=senha )
            session['usuario_id'] = usuario.id
            session['usuario_nome'] = usuario.username
            session['usuario_email'] = usuario.email
            session.permanent = False
            # Essa variavel senha recebe um hash seguro. Garante que a senha não fique exposta
            senha = bcrypt.generate_password_hash(formcriarconta.senha.data)
            # Se cumprir as exigências, cria uma variável usuário que armazena o objeto 'Usuario' que recebe username, 
            # email e senha de acordo com o formulário "formcriarconta"
            #Esse add e o commit salva a variavel usuario em um banco de dados
            database.session.add(usuario)
            database.session.commit()
            
            #Esse return redirect redireciona a página para a função 'perfil', com a variavel 'usuario' de tal 
            #função recebendo o dado username da classe Usuario
            registrar_log(f"Cadastro realizado: usuário={session['usuario_nome']}")
            return redirect(url_for('core.homepage_cachorro'))
    return render_template('criarconta.html', form = formcriarconta)

@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.telalogin'))