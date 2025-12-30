CREATE TYPE turno AS ENUM ('matutino','vespertino');
CREATE TYPE estado AS ENUM ('Pendiente','Confirmada','Realizada','Cancelada');
CREATE TYPE servicio AS ENUM (
    'Atención veterinaria en clínica',
    'Vacunacion',
    'Desparasitación',
    'Esterilización',
    'Eutanasia'
);
CREATE TYPE pedido AS ENUM (
    'Consulta a domicilio',
    'Pedido de medicamento'
);

CREATE TABLE Domicilio(
    id_domicilio SERIAL PRIMARY KEY,
    calle VARCHAR(30) NOT NULL,
    num_exterior VARCHAR(10) NOT NULL,
    num_interior VARCHAR(10),
    colonia VARCHAR(20) NOT NULL,
    alcaldia VARCHAR(20) NOT NULL,
    estado VARCHAR(20) NOT NULL,
    cp VARCHAR(10) NOT NULL,
    referencia VARCHAR(100)
);

CREATE TABLE Usuario(
    id_usuario SERIAL PRIMARY KEY,
    id_domicilio INTEGER NOT NULL,
    nombre VARCHAR(50) NOT NULL,
    primerapellido VARCHAR(50) NOT NULL,
    segundoapellido VARCHAR(50),
    fecha_nacimiento DATE NOT NULL,
    sexo VARCHAR(25),
    foto BYTEA,
    correo VARCHAR(100) UNIQUE NOT NULL,
    contrasena VARCHAR(200) NOT NULL,
    FOREIGN KEY (id_domicilio)
        REFERENCES Domicilio(id_domicilio)
        ON DELETE CASCADE
);

CREATE TABLE Telefono_usuario(
    id_telefono SERIAL PRIMARY KEY,
    id_usuario INTEGER NOT NULL,
    numero VARCHAR(15) NOT NULL,
    tipo VARCHAR(20),
    FOREIGN KEY (id_usuario)
        REFERENCES Usuario(id_usuario)
        ON DELETE CASCADE
);

CREATE TABLE Empleado(
    id_empleado SERIAL PRIMARY KEY,
    id_domicilio INTEGER NOT NULL,
    nombre VARCHAR(50) NOT NULL,
    fecha_nacimiento DATE NOT NULL,
    primerapellido VARCHAR(50) NOT NULL,
    segundoapellido VARCHAR(50),
    correo VARCHAR(100) UNIQUE NOT NULL,
    fecha_contratacion DATE,
    FOREIGN KEY (id_domicilio)
        REFERENCES Domicilio(id_domicilio)
        ON DELETE CASCADE
);

CREATE TABLE Telefono_empleado(
    id_tel SERIAL PRIMARY KEY,
    id_empleado INTEGER NOT NULL,
    numero VARCHAR(15) NOT NULL,
    tipo VARCHAR(20),
    FOREIGN KEY (id_empleado)
        REFERENCES Empleado(id_empleado)
        ON DELETE CASCADE
);

CREATE TABLE Medico(
    id_empleado INTEGER PRIMARY KEY,
    especialidad VARCHAR(50) NOT NULL,
    turno turno,
    FOREIGN KEY (id_empleado)
        REFERENCES Empleado(id_empleado)
        ON DELETE CASCADE
);

CREATE TABLE Administrador(
    id_empleado INTEGER PRIMARY KEY,
    cargo VARCHAR(30) NOT NULL,
    FOREIGN KEY (id_empleado)
        REFERENCES Empleado(id_empleado)
        ON DELETE CASCADE
);

CREATE TABLE Expediente(
    id_expediente SERIAL PRIMARY KEY,
    fecha DATE DEFAULT CURRENT_DATE,
    descripcion TEXT NOT NULL,
    diagnostico TEXT NOT NULL,
    tratamiento TEXT NOT NULL
);

CREATE TABLE Mascota(
    id_mascota SERIAL PRIMARY KEY,
    id_usuario INTEGER NOT NULL,
    id_expediente INTEGER UNIQUE,
    nombre VARCHAR(50) NOT NULL,
    especie VARCHAR(30) NOT NULL,
    raza VARCHAR(30) NOT NULL,
    ruac VARCHAR(25) NOT NULL,
    chip BOOLEAN NOT NULL,
    color VARCHAR(30) NOT NULL,
    colo_secundario VARCHAR(25),
    foto BYTEA,
    fecha_nacimiento DATE,
    peso DECIMAL(5,2) NOT NULL,
    tamanio VARCHAR(15),
    esterilizado BOOLEAN,
    senias_particulares VARCHAR(100),
    fecha_registro DATE DEFAULT CURRENT_DATE,
    FOREIGN KEY (id_usuario)
        REFERENCES Usuario(id_usuario)
        ON DELETE CASCADE,
    FOREIGN KEY (id_expediente)
        REFERENCES Expediente(id_expediente)
        ON DELETE CASCADE
);

CREATE TABLE Vacunas(
    id_vacuna SERIAL PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    fabricante VARCHAR(20) NOT NULL,
    lote INTEGER NOT NULL,
    fecha_expiracion DATE
);

CREATE TABLE vacuna_mascota(
    id_mascota INTEGER NOT NULL,
    id_vacuna INTEGER NOT NULL,
    fecha_aplicacion DATE DEFAULT CURRENT_DATE,
    PRIMARY KEY (id_mascota, id_vacuna, fecha_aplicacion),
    FOREIGN KEY (id_mascota)
        REFERENCES Mascota(id_mascota)
        ON DELETE CASCADE,
    FOREIGN KEY (id_vacuna)
        REFERENCES Vacunas(id_vacuna)
        ON DELETE CASCADE
);

CREATE TABLE Citas(
    id_cita SERIAL PRIMARY KEY,
    id_mascota INTEGER NOT NULL,
    id_usuario INTEGER NOT NULL,
    id_medico INTEGER NOT NULL,
    fecha DATE DEFAULT CURRENT_DATE,
    tipo_servicio servicio,
    estado_cita estado,
    hora_inicio TIME NOT NULL,
    hora_fin TIME,
    observaciones TEXT,
    FOREIGN KEY (id_mascota)
        REFERENCES Mascota(id_mascota)
        ON DELETE CASCADE,
    FOREIGN KEY (id_usuario)
        REFERENCES Usuario(id_usuario)
        ON DELETE CASCADE,
    FOREIGN KEY (id_medico)
        REFERENCES Medico(id_empleado)
        ON DELETE CASCADE
);

CREATE TABLE Inventario(
    id_inventario SERIAL PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    cantidad INTEGER NOT NULL,
    categoria VARCHAR(25) NOT NULL,
    marca VARCHAR(20) NOT NULL,
    presentacion VARCHAR(20) NOT NULL,
    lote INTEGER NOT NULL,
    precio_compra INTEGER NOT NULL,
    precio_venta INTEGER NOT NULL,
    stock INTEGER NOT NULL,
    descripcion TEXT,
    id_admin INTEGER NOT NULL,
    FOREIGN KEY (id_admin)
        REFERENCES Administrador(id_empleado)
        ON DELETE CASCADE
);

CREATE TABLE Caja(
    id_transaccion SERIAL PRIMARY KEY,
    monto DECIMAL(10,2) NOT NULL,
    fecha DATE DEFAULT CURRENT_DATE,
    hora TIME NOT NULL,
    concepto TEXT,
    id_admin INTEGER NOT NULL,
    id_cliente INTEGER NOT NULL,
    FOREIGN KEY (id_admin)
        REFERENCES Administrador(id_empleado),
    FOREIGN KEY (id_cliente)
        REFERENCES Usuario(id_usuario)
);

CREATE TABLE Reporte(
    id_reporte SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    tipo VARCHAR(50) NOT NULL,
    archivo BYTEA NOT NULL,
    id_usuario INTEGER NOT NULL,
    FOREIGN KEY (id_usuario)
        REFERENCES Usuario(id_usuario)
        ON DELETE CASCADE
);

CREATE TABLE Estudios(
    id_estudio SERIAL PRIMARY KEY,
    tipo_estudio VARCHAR(20) NOT NULL,
    fecha DATE DEFAULT CURRENT_DATE,
    archivo BYTEA,
    id_expediente INTEGER NOT NULL,
    FOREIGN KEY (id_expediente)
        REFERENCES Expediente(id_expediente)
        ON DELETE CASCADE
);

CREATE TABLE Pedidos(
    id_pedido SERIAL PRIMARY KEY,
    tipo_pedido pedido,
    fecha DATE NOT NULL,
    hora TIME NOT NULL,
    observaciones TEXT,
    id_usuario INTEGER NOT NULL,
    FOREIGN KEY (id_usuario)
        REFERENCES Usuario(id_usuario)
        ON DELETE CASCADE
);

SELECT * FROM Usuario;
