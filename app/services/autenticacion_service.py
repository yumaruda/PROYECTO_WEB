from sqlalchemy.orm import Session
from app.models.usuario import Usuario, TelefonoUsuario
from app.models.domicilio import Domicilio
import bcrypt
import os
import shutil

def crear_usuario(db: Session, **kwargs):
    """
    Función simplificada para crear usuario
    """
    
    # 1. Hashear la contraseña con bcrypt (simple y directo)
    contrasena = kwargs.get('contrasena', '')
    # Convertir a bytes y asegurar que no pase de 72 caracteres
    password_bytes = contrasena.encode('utf-8')
    if len(password_bytes) > 72:
        password_bytes = password_bytes[:72]
    
    hashed_password = bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode('utf-8')
    
    # 2. Crear domicilio primero
    domicilio = Domicilio(
        calle=kwargs.get('calle'),
        num_exterior=kwargs.get('ne'),
        num_interior=kwargs.get('ni', ""),
        colonia=kwargs.get('colonia'),
        alcaldia=kwargs.get('alcaldia'),
        estado=kwargs.get('estado'),
        cp=kwargs.get('cp'),
        referencia=kwargs.get('referencia')
    )
    db.add(domicilio)
    db.commit()
    db.refresh(domicilio)
    
    # 3. Crear usuario
    usuario = Usuario(
        nombre=kwargs.get('nombre'),
        primerapellido=kwargs.get('apellido1'),
        segundoapellido=kwargs.get('apellido2', ''),
        fecha_nacimiento=kwargs.get('fecha_nacimiento'),
        sexo=kwargs.get('sexo'),
        correo=kwargs.get('correo'),
        contrasena=hashed_password,
        id_domicilio=domicilio.id_domicilio
    )
    db.add(usuario)
    db.commit()
    db.refresh(usuario)
    
    # 4. Guardar teléfonos (todos los que vengan en la lista)
    telefonos_tipo = kwargs.get('telefono_tipo', [])
    telefonos_numero = kwargs.get('telefono_numero', [])
    
    for tipo, numero in zip(telefonos_tipo, telefonos_numero):
        if numero and numero.strip():  # Solo si hay número
            telefono = TelefonoUsuario(
                id_usuario=usuario.id_usuario,
                numero=numero,
                tipo=tipo
            )
            db.add(telefono)
    
    db.commit()
    
    # 5. Guardar foto si existe
    foto = kwargs.get('foto')
    if foto and hasattr(foto, 'filename') and foto.filename:
        try:
            # Crear carpeta si no existe
            carpeta = "imagenes/usuarios"
            os.makedirs(carpeta, exist_ok=True)
            
            # Guardar archivo
            ruta = f"{carpeta}/{usuario.id_usuario}.jpg"
            with open(ruta, "wb") as buffer:
                shutil.copyfileobj(foto.file, buffer)
                
        except Exception as e:
            # Si hay error con la foto, continuamos igual
            print(f"Nota: No se pudo guardar la foto - {e}")
    
    return {
        "mensaje": "Usuario registrado correctamente", 
        "usuario_id": usuario.id_usuario
    }